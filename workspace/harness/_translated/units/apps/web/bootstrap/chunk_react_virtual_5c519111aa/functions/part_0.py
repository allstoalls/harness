# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e = False
def fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e, unit_aeda36f2ade4, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l74_dfd2936577_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l78_74f2c69a00_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l75_8904cfc5f1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l76_7abea40ec6_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l78_74f2c69a00_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l78_74f2c69a00_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_fn_1121____f549f87007(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b = False
def fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b(state, local_t2p_l594_2eb9e74e20_0, local_t2p_l595_702cd2a90c_1, local_t2p_l596_a29b823e1a_2):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b = True
    with state._heap.frame(state, (local_t2p_l594_2eb9e74e20_0, local_t2p_l595_702cd2a90c_1, local_t2p_l596_a29b823e1a_2,)) as _roots:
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
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell("scrollY")
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_19 = value_25
                else:
                    value_26 = 0.0
                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                    _stmt_stack[-1].append(value_27)
                    value_19 = value_27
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3 = False
def fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3(state, local_t2p_l1149_9821e3a5c3_0, local_t2p_l1150_5c304d2740_1, local_t2p_l1151_df4acaaa09_2, local_t2p_l1152_98e9b8f484_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3, unit_c5fed1039dd5, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3 = True
    with state._heap.frame(state, (local_t2p_l1149_9821e3a5c3_0, local_t2p_l1150_5c304d2740_1, local_t2p_l1151_df4acaaa09_2, local_t2p_l1152_98e9b8f484_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1152_98e9b8f484_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1149_9821e3a5c3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1150_5c304d2740_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1152_98e9b8f484_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1152_98e9b8f484_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1152_98e9b8f484_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_5017____eeaa52cef6(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48 = False
def fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48(state, local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2, local_t2p_l1239_e2d518f83b_3, local_t2p_l1240_56958605a0_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48 = True
    with state._heap.frame(state, (local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2, local_t2p_l1239_e2d518f83b_3, local_t2p_l1240_56958605a0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l1237_51684aa8a9_1.get()
                        local_t2p_l1241_07ee27cf61_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1241_07ee27cf61_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "rafId"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l1242_d079ed5c2a_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1242_d079ed5c2a_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l1243_5b54c06045_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l1243_5b54c06045_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1241_07ee27cf61_6
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l1242_d079ed5c2a_9
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1243_5b54c06045_11
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(True)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_14, value_16, value_18, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_21 = local_t2p_l1243_5b54c06045_11
                        value_22 = value_21
                    value_23 = _roots.keep(value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = local_t2p_l1237_51684aa8a9_1.get()
                        local_t2p_l1244_e0127f2446_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1244_e0127f2446_24)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l1244_e0127f2446_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "reconcileScroll"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l1245_da2743213b_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l1245_da2743213b_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l1244_e0127f2446_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l1245_da2743213b_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l1246_5287da8115_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l1246_5287da8115_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l1246_5287da8115_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l1244_e0127f2446_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l1245_da2743213b_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        try:
                            value_45 = _Vector([], 0)
                            local_t2p_l1247_0bd84eebd7_45 = _roots.bind(_Cell(value_45))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l1247_0bd84eebd7_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a = False
def fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a(state, local_t2p_l1793_b2f3ee854f_0, local_t2p_l1794_f965f68674_1, local_t2p_l1795_d9fa071600_2, local_t2p_l1796_098da13589_3, local_t2p_l1797_583abe6cce_4, local_t2p_l1798_f92d3c0738_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a = True
    with state._heap.frame(state, (local_t2p_l1793_b2f3ee854f_0, local_t2p_l1794_f965f68674_1, local_t2p_l1795_d9fa071600_2, local_t2p_l1796_098da13589_3, local_t2p_l1797_583abe6cce_4, local_t2p_l1798_f92d3c0738_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1794_f965f68674_1.get()
                        local_t2p_l1799_9a9d270da1_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1799_9a9d270da1_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1799_9a9d270da1_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "notify"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1800_9f6d11f8b0_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1800_9f6d11f8b0_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1799_9a9d270da1_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1800_9f6d11f8b0_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1801_9eb8df6596_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1801_9eb8df6596_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1801_9eb8df6596_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1799_9a9d270da1_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1800_9f6d11f8b0_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l1798_f92d3c0738_5.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l1802_17c11b5b6a_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l1802_17c11b5b6a_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_37)
                return value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e = False
def fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e(state, local_t2p_l1820_ade621eb4f_0, local_t2p_l1821_0790a6e4dc_1, local_t2p_l1822_f71eb15f2a_2, local_t2p_l1823_5641d3b67c_3, local_t2p_l1824_952d32cf88_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e = True
    with state._heap.frame(state, (local_t2p_l1820_ade621eb4f_0, local_t2p_l1821_0790a6e4dc_1, local_t2p_l1822_f71eb15f2a_2, local_t2p_l1823_5641d3b67c_3, local_t2p_l1824_952d32cf88_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1824_952d32cf88_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l1825_e924b29b3d_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1825_e924b29b3d_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("d")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_7, value_9, value_14, value_15, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea = False
def fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea(state, local_t2p_l1890_ed09ee3299_0, local_t2p_l1891_a5f4bf42ff_1, local_t2p_l1892_7e834fefd5_2, local_t2p_l1893_8b144a1ce0_3, local_t2p_l1894_2c10ac8920_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea = True
    with state._heap.frame(state, (local_t2p_l1890_ed09ee3299_0, local_t2p_l1891_a5f4bf42ff_1, local_t2p_l1892_7e834fefd5_2, local_t2p_l1893_8b144a1ce0_3, local_t2p_l1894_2c10ac8920_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l1891_a5f4bf42ff_1.get()
                        local_t2p_l1895_7046e2934f_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1895_7046e2934f_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1895_7046e2934f_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "cleanup"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1896_d8e19aa529_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1896_d8e19aa529_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1895_7046e2934f_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1896_d8e19aa529_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1897_b3d2fb176d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1897_b3d2fb176d_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l1897_b3d2fb176d_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l1895_7046e2934f_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1896_d8e19aa529_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l1898_567562dcd4_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l1898_567562dcd4_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a = False
def fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a(state, local_t2p_l1910_b534dde5ce_0, local_t2p_l1911_b649cd1f4c_1, local_t2p_l1912_3acad03da0_2, local_t2p_l1913_c6d270a1f2_3, local_t2p_l1914_35bf4bfbae_4, local_t2p_l1915_3f4f0d543f_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a = True
    with state._heap.frame(state, (local_t2p_l1910_b534dde5ce_0, local_t2p_l1911_b649cd1f4c_1, local_t2p_l1912_3acad03da0_2, local_t2p_l1913_c6d270a1f2_3, local_t2p_l1914_35bf4bfbae_4, local_t2p_l1915_3f4f0d543f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1910_b534dde5ce_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1911_b649cd1f4c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1915_3f4f0d543f_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1912_3acad03da0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1913_c6d270a1f2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_11205____80c379d011(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236 = False
def fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236(state, local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1, local_t2p_l2051_e7ca4a2013_2, local_t2p_l2052_3fc2f58468_3, local_t2p_l2053_417bc2a860_4, local_t2p_l2054_6957ba8b43_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236, unit_232313f05355, unit_4029e073410b, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236 = True
    with state._heap.frame(state, (local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1, local_t2p_l2051_e7ca4a2013_2, local_t2p_l2052_3fc2f58468_3, local_t2p_l2053_417bc2a860_4, local_t2p_l2054_6957ba8b43_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l2050_4153e5699b_1.get()
                        local_t2p_l2055_903339b70d_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2055_903339b70d_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "_iosTouching"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        local_t2p_l2056_5152425bb9_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2056_5152425bb9_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_12 = False
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                            local_t2p_l2057_144e9cf091_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l2057_144e9cf091_13)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l2055_903339b70d_7
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l2056_5152425bb9_10
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l2057_144e9cf091_13
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(True)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_16, value_18, value_20, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_23 = local_t2p_l2057_144e9cf091_13
                        value_24 = value_23
                    value_25 = _roots.keep(value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_26 = local_t2p_l2051_e7ca4a2013_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        with _roots.heap.scope_context:
                            try:
                                value_32 = _Vector([], 0)
                                local_t2p_l2058_19d22b17ee_32 = _roots.bind(_Cell(value_32))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l2058_19d22b17ee_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("isIOSWebKit")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_29, value_31, value_36, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                        value_42 = not (value_41)
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2059_8a28fed5bd_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2059_8a28fed5bd_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l2059_8a28fed5bd_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                    if value_48:
                        value_50 = local_t2p_l2059_8a28fed5bd_44
                        value_49 = value_50
                    else:
                        value_51 = local_t2p_l2050_4153e5699b_1.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("targetWindow")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_55, value_57)
                        value_59 = value_58
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_49 = value_60
                    value_61 = _roots.keep(value_49)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                if value_63:
                    try:
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_64)
                        return value_64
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_65 = local_t2p_l2050_4153e5699b_1.get()
                        local_t2p_l2060_27627d0809_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l2060_27627d0809_65)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_67 = "_iosJustTouchEnded"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        local_t2p_l2061_8bd6a5e5f5_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l2061_8bd6a5e5f5_68)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_70 = True
                            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
                            local_t2p_l2062_97c7cb64ef_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l2062_97c7cb64ef_71)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l2060_27627d0809_65
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l2061_8bd6a5e5f5_68
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l2062_97c7cb64ef_71
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_74, value_76, value_78, value_79)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_81 = local_t2p_l2062_97c7cb64ef_71
                        value_82 = value_81
                    value_83 = _roots.keep(value_82)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_84 = local_t2p_l2050_4153e5699b_1.get()
                        local_t2p_l2063_eb7db15486_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l2063_eb7db15486_84)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_86 = "_iosTouchEndTimerId"
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                        local_t2p_l2064_4787004fb5_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l2064_4787004fb5_87)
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
                                    value_89 = local_t2p_l2050_4153e5699b_1.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("targetWindow")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l2065_f818bd569b_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l2065_f818bd569b_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l2065_f818bd569b_92
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = "setTimeout"
                                    value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_95, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    local_t2p_l2066_d5a66c5a64_99 = value_99
                                    _roots.scopes[-1].append(local_t2p_l2066_d5a66c5a64_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l2065_f818bd569b_92
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = local_t2p_l2066_d5a66c5a64_99
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_102, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    local_t2p_l2067_d8eca857ac_105 = value_105
                                    _roots.scopes[-1].append(local_t2p_l2067_d8eca857ac_105)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_107 = local_t2p_l2067_d8eca857ac_105
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = local_t2p_l2065_f818bd569b_92
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l2066_d5a66c5a64_99
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_113 = _Cell("")
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _Cell("()=>{this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._flushIosDeferredIfReady()}")
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _Cell(False)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(True)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = local_t2p_l2049_64bdd6372b_0.get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = local_t2p_l2050_4153e5699b_1.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        def value_122(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_123 = capture0.get()
                                                value_124 = _Cell(value_123)
                                                value_125 = capture1.get()
                                                value_126 = _storage._copy_e18b50ad06c684(value_125, True)
                                                value_127 = _Cell(value_126)
                                                return value_122(value_124, value_127)
                                            return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c), (state, capture0, capture1,))
                                        value_128 = _roots.keep(value_122(value_119, value_121))
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_113, value_114, value_115, value_116, value_117, value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = 150.0
                                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_132,))
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _roots.keep(_Vector([value_131, value_134], 2))
                                        local_t2p_l2068_5377bab668_135 = _roots.bind(_Cell(value_135))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_137 = _roots.keep(local_t2p_l2068_5377bab668_135)
                                    value_138 = value_137
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_108, value_110, value_112, value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = value_140
                            local_t2p_l2069_8a3b829e20_141 = value_141
                            _roots.scopes[-1].append(local_t2p_l2069_8a3b829e20_141)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_143 = local_t2p_l2063_eb7db15486_84
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l2064_4787004fb5_87
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l2069_8a3b829e20_141
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(True)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_144, value_146, value_148, value_149)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_151 = local_t2p_l2069_8a3b829e20_141
                        value_152 = value_151
                    value_153 = _roots.keep(value_152)
            except (_Return, _Thrown) as _stmt_error:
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
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_154)
                return value_154
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a = False
def fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a(state, local_t2p_l2243_4c84cda429_0, local_t2p_l2244_fba5a58686_1, local_t2p_l2245_ae922251fc_2, local_t2p_l2246_14a87b5388_3, local_t2p_l2247_5465214602_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a = True
    with state._heap.frame(state, (local_t2p_l2243_4c84cda429_0, local_t2p_l2244_fba5a58686_1, local_t2p_l2245_ae922251fc_2, local_t2p_l2246_14a87b5388_3, local_t2p_l2247_5465214602_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("cur")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2248_74cce6a289_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2248_74cce6a289_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("max")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2249_a7ee77522f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2249_a7ee77522f_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("delta")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2250_bc78649bad_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2244_fba5a58686_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_iosDeferredAdjustment")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = 0.0
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_22, value_25)
                value_27 = value_26
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                if value_30:
                    try:
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_31)
                        return value_31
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
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l2244_fba5a58686_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("isScrolling")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                if value_37:
                    try:
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_38)
                        return value_38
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
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l2244_fba5a58686_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("_iosTouching")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                if value_44:
                    try:
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_45)
                        return value_45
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
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l2244_fba5a58686_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("_iosJustTouchEnded")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                if value_51:
                    try:
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_52)
                        return value_52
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
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l2248_74cce6a289_8
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    try:
                        value_55 = local_t2p_l2244_fba5a58686_1.get()
                        local_t2p_l2251_949fac3eb5_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l2251_949fac3eb5_55)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l2251_949fac3eb5_55
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = "getScrollOffset"
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_58, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l2252_a76c7c5586_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l2252_a76c7c5586_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l2251_949fac3eb5_55
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l2252_a76c7c5586_62
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_65, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l2253_3096a5c0b8_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l2253_3096a5c0b8_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l2253_3096a5c0b8_68
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l2251_949fac3eb5_55
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l2252_a76c7c5586_62
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    with _roots.heap.scope_context:
                        try:
                            value_76 = _Vector([], 0)
                            local_t2p_l2254_daef655804_76 = _roots.bind(_Cell(value_76))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l2254_daef655804_76)
                        value_79 = value_78
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_71, value_73, value_75, value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = value_81
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l2249_a7ee77522f_12
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                with _roots.heap.scope_context:
                    try:
                        value_87 = local_t2p_l2244_fba5a58686_1.get()
                        local_t2p_l2255_f5ea7e0899_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l2255_f5ea7e0899_87)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l2255_f5ea7e0899_87
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = "getMaxScrollOffset"
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_90, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l2256_ff1c995bc5_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l2256_ff1c995bc5_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l2255_f5ea7e0899_87
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l2256_ff1c995bc5_94
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_97, value_99)
                        _stmt_stack[-1].append(value_100)
                        local_t2p_l2257_6d9a03741a_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l2257_6d9a03741a_100)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = local_t2p_l2257_6d9a03741a_100
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l2255_f5ea7e0899_87
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = local_t2p_l2256_ff1c995bc5_94
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    with _roots.heap.scope_context:
                        try:
                            value_108 = _Vector([], 0)
                            local_t2p_l2258_4d645b49bd_108 = _roots.bind(_Cell(value_108))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_110 = _roots.keep(local_t2p_l2258_4d645b49bd_108)
                        value_111 = value_110
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_103, value_105, value_107, value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = value_113
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_117 = local_t2p_l2248_74cce6a289_8
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = 0.0
                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_121,))
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("Lt")
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_120, value_123, value_124)
                        value_126 = value_125
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
                        _stmt_stack[-1].append(value_127)
                        local_t2p_l2259_01420724b8_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l2259_01420724b8_127)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_129 = local_t2p_l2259_01420724b8_127
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_130)
                    if value_131:
                        value_133 = local_t2p_l2259_01420724b8_127
                        value_132 = value_133
                    else:
                        value_134 = local_t2p_l2248_74cce6a289_8
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l2249_a7ee77522f_12
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell("Gt")
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_137, value_141, value_142)
                        value_144 = value_143
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
                        _stmt_stack[-1].append(value_145)
                        value_132 = value_145
                    value_146 = _roots.keep(value_132)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                if value_148:
                    try:
                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_149)
                        return value_149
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l2244_fba5a58686_1.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("_iosDeferredAdjustment")
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_151, value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = 0.0
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell("Lt")
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_154, value_157, value_158)
                        value_160 = value_159
                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_160,))
                        _stmt_stack[-1].append(value_161)
                        local_t2p_l2260_0b6b92a911_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l2260_0b6b92a911_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_163 = local_t2p_l2260_0b6b92a911_161
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_164)
                    if value_165:
                        value_167 = local_t2p_l2248_74cce6a289_8
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = local_t2p_l2249_a7ee77522f_12
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = 1.0
                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_175,))
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_174, value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell("Ge")
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_170, value_179, value_180)
                        value_182 = value_181
                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
                        _stmt_stack[-1].append(value_183)
                        value_166 = value_183
                    else:
                        value_184 = local_t2p_l2260_0b6b92a911_161
                        value_166 = value_184
                    value_185 = _roots.keep(value_166)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_186)
                if value_187:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_188 = local_t2p_l2244_fba5a58686_1.get()
                                local_t2p_l2261_060daab1a6_188 = value_188
                                _roots.scopes[-1].append(local_t2p_l2261_060daab1a6_188)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_190 = "_iosDeferredAdjustment"
                                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                                local_t2p_l2262_1bffba8a5f_191 = value_191
                                _roots.scopes[-1].append(local_t2p_l2262_1bffba8a5f_191)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_193 = 0.0
                                    value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_193,))
                                    local_t2p_l2263_2b24e2487d_194 = value_194
                                    _roots.scopes[-1].append(local_t2p_l2263_2b24e2487d_194)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_196 = local_t2p_l2261_060daab1a6_188
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = local_t2p_l2262_1bffba8a5f_191
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = local_t2p_l2263_2b24e2487d_194
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(True)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_197, value_199, value_201, value_202)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_204 = local_t2p_l2263_2b24e2487d_194
                                value_205 = value_204
                            value_206 = _roots.keep(value_205)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l2250_bc78649bad_16.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l2244_fba5a58686_1.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("_iosDeferredAdjustment")
                _stmt_stack[-1].append(value_212)
                value_213 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_211, value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_214)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_216 = local_t2p_l2244_fba5a58686_1.get()
                        local_t2p_l2264_adfcef743e_216 = value_216
                        _roots.scopes[-1].append(local_t2p_l2264_adfcef743e_216)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_218 = "_iosDeferredAdjustment"
                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                        local_t2p_l2265_6a80d3f0f1_219 = value_219
                        _roots.scopes[-1].append(local_t2p_l2265_6a80d3f0f1_219)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_221 = 0.0
                            value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_221,))
                            local_t2p_l2266_ea174b0837_222 = value_222
                            _roots.scopes[-1].append(local_t2p_l2266_ea174b0837_222)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_224 = local_t2p_l2264_adfcef743e_216
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l2265_6a80d3f0f1_219
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = local_t2p_l2266_ea174b0837_222
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(True)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_225, value_227, value_229, value_230)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_232 = local_t2p_l2266_ea174b0837_222
                        value_233 = value_232
                    value_234 = _roots.keep(value_233)
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_235 = local_t2p_l2244_fba5a58686_1.get()
                        local_t2p_l2267_4ea27f0f15_235 = value_235
                        _roots.scopes[-1].append(local_t2p_l2267_4ea27f0f15_235)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_237 = local_t2p_l2267_4ea27f0f15_235
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = "_scrollToOffset"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_238, value_241)
                        _stmt_stack[-1].append(value_242)
                        local_t2p_l2268_b089d2ef09_242 = value_242
                        _roots.scopes[-1].append(local_t2p_l2268_b089d2ef09_242)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_244 = local_t2p_l2267_4ea27f0f15_235
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l2268_b089d2ef09_242
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_245, value_247)
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l2269_a01c996eda_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l2269_a01c996eda_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_250 = local_t2p_l2269_a01c996eda_248
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = local_t2p_l2267_4ea27f0f15_235
                    value_253 = _Cell(value_252)
                    _stmt_stack[-1].append(value_253)
                    value_254 = local_t2p_l2268_b089d2ef09_242
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_256 = local_t2p_l2248_74cce6a289_8
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_260 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_260)
                                    local_t2p_l2270_5d98dda04f_260 = value_260
                                    _roots.scopes[-1].append(local_t2p_l2270_5d98dda04f_260)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_262 = local_t2p_l2270_5d98dda04f_260
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell("adjustments")
                                    _stmt_stack[-1].append(value_264)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_265 = local_t2p_l2244_fba5a58686_1.get()
                                            local_t2p_l2271_6e7c434a92_265 = _roots.bind(_Cell(value_265))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_267 = "scrollAdjustments"
                                            value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                                            local_t2p_l2272_3a3034b26b_268 = _roots.bind(_Cell(value_268))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_270():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_271 = local_t2p_l2271_6e7c434a92_265.get()
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = _Cell(value_271)
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = local_t2p_l2272_3a3034b26b_268.get()
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = _Cell(value_273)
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_272, value_274)
                                                    _stmt_stack[-1].append(value_275)
                                                    local_t2p_l2273_27c24d3fb4_275 = value_275
                                                    _roots.scopes[-1].append(local_t2p_l2273_27c24d3fb4_275)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    with _roots.heap.statement_context:
                                                        value_277 = local_t2p_l2273_27c24d3fb4_275
                                                        value_278 = _Cell(value_277)
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = local_t2p_l2250_bc78649bad_16.get()
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_278, value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        local_t2p_l2274_fd9289a24d_283 = value_283
                                                        _roots.scopes[-1].append(local_t2p_l2274_fd9289a24d_283)
                                                    with _roots.heap.statement_context:
                                                        value_285 = local_t2p_l2271_6e7c434a92_265.get()
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = _Cell(value_285)
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = local_t2p_l2272_3a3034b26b_268.get()
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = _Cell(value_287)
                                                        _stmt_stack[-1].append(value_288)
                                                        value_289 = local_t2p_l2274_fd9289a24d_283
                                                        value_290 = _Cell(value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = _Cell(True)
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_286, value_288, value_290, value_291)
                                                    value_293 = local_t2p_l2274_fd9289a24d_283
                                                    value_294 = value_293
                                                value_295 = _roots.keep(value_294)
                                            return value_295
                                        value_296 = _roots.keep(value_270())
                                        value_297 = value_296
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_263, value_264, value_298)
                                _stmt_stack.append([])
                                try:
                                    value_300 = local_t2p_l2270_5d98dda04f_260
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_302)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_303 = 0.0
                                            value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_303,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = value_305
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_301, value_302, value_307)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_309 = local_t2p_l2270_5d98dda04f_260
                                value_310 = value_309
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = _roots.keep(_Vector([value_259, value_311], 2))
                            local_t2p_l2275_b868aa19b7_312 = _roots.bind(_Cell(value_312))
                        value_314 = _roots.keep(local_t2p_l2275_b868aa19b7_312)
                        value_315 = value_314
                    value_316 = _Cell(value_315)
                    _stmt_stack[-1].append(value_316)
                    value_317 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_251, value_253, value_255, value_316)
                    _stmt_stack[-1].append(value_317)
                    value_318 = value_317
            try:
                value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_319)
                return value_319
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803 = False
def fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803(state, local_t2p_l2682_caff49f910_0, local_t2p_l2683_2c4d508d0a_1, local_t2p_l2684_a256f8fb03_2, local_t2p_l2685_0a225134e0_3, local_t2p_l2686_8b4b91ee4f_4, local_t2p_l2687_833913b5b0_5, local_t2p_l2688_9dd6769180_6, local_t2p_l2689_4888c41ba6_7, local_t2p_l2690_7126d51fa9_8, local_t2p_l2691_ee8c6adba1_9):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803 = True
    with state._heap.frame(state, (local_t2p_l2682_caff49f910_0, local_t2p_l2683_2c4d508d0a_1, local_t2p_l2684_a256f8fb03_2, local_t2p_l2685_0a225134e0_3, local_t2p_l2686_8b4b91ee4f_4, local_t2p_l2687_833913b5b0_5, local_t2p_l2688_9dd6769180_6, local_t2p_l2689_4888c41ba6_7, local_t2p_l2690_7126d51fa9_8, local_t2p_l2691_ee8c6adba1_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2688_9dd6769180_6.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("length")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = 0.0
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_15, value_18)
                        value_20 = value_19
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l2692_e1e290e3f5_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l2692_e1e290e3f5_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l2692_e1e290e3f5_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                    if value_25:
                        value_27 = local_t2p_l2692_e1e290e3f5_21
                        value_26 = value_27
                    else:
                        value_28 = local_t2p_l2689_4888c41ba6_7.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = 0.0
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_29, value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_26 = value_35
                    value_36 = _roots.keep(value_26)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                if value_38:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_39 = local_t2p_l2683_2c4d508d0a_1.get()
                                local_t2p_l2693_d067ca8720_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l2693_d067ca8720_39)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_41 = "range"
                                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                local_t2p_l2694_94d6806fe5_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l2694_94d6806fe5_42)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l2695_12184df097_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l2695_12184df097_44)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l2693_d067ca8720_39
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l2694_94d6806fe5_42
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l2695_12184df097_44
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(True)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_47, value_49, value_51, value_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = local_t2p_l2695_12184df097_44
                                value_55 = value_54
                            value_56 = _roots.keep(value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_57)
                        return value_57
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_58 = local_t2p_l2683_2c4d508d0a_1.get()
                        local_t2p_l2696_da3bdc5dc8_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l2696_da3bdc5dc8_58)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_60 = "range"
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                        local_t2p_l2697_70b55e7beb_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l2697_70b55e7beb_61)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_63 = local_t2p_l2684_a256f8fb03_2.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l2688_9dd6769180_6.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l2689_4888c41ba6_7.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l2690_7126d51fa9_8.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l2691_ee8c6adba1_9.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_77 = local_t2p_l2691_ee8c6adba1_9.get()
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = 1.0
                                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_79,))
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_78, value_81)
                                            value_83 = value_82
                                            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
                                            _stmt_stack[-1].append(value_84)
                                            local_t2p_l2698_3ee82b5c41_84 = value_84
                                            _roots.scopes[-1].append(local_t2p_l2698_3ee82b5c41_84)
                                        value_86 = local_t2p_l2698_3ee82b5c41_84
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_87)
                                        if value_88:
                                            value_90 = local_t2p_l2683_2c4d508d0a_1.get()
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell("_flatMeasurements")
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = _Cell(value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_94, value_96)
                                            value_98 = not (value_97)
                                            value_99 = value_98
                                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
                                            _stmt_stack[-1].append(value_100)
                                            value_89 = value_100
                                        else:
                                            value_101 = local_t2p_l2698_3ee82b5c41_84
                                            value_89 = value_101
                                        value_102 = _roots.keep(value_89)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                                    if value_104:
                                        value_106 = local_t2p_l2683_2c4d508d0a_1.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell("_flatMeasurements")
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_105 = value_109
                                    else:
                                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        _stmt_stack[-1].append(value_110)
                                        value_105 = value_110
                                    value_111 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _roots.keep(_Vector([value_70, value_72, value_74, value_76, value_111], 5))
                                    local_t2p_l2699_dcd247604c_112 = _roots.bind(_Cell(value_112))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_114 = _roots.keep(local_t2p_l2699_dcd247604c_112)
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell("calculateRangeImpl")
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(True)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_66, value_68, value_116, value_117, value_118)
                            _stmt_stack[-1].append(value_119)
                            local_t2p_l2700_963f2ce52c_119 = value_119
                            _roots.scopes[-1].append(local_t2p_l2700_963f2ce52c_119)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_121 = local_t2p_l2696_da3bdc5dc8_58
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = local_t2p_l2697_70b55e7beb_61
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = local_t2p_l2700_963f2ce52c_119
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(True)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_122, value_124, value_126, value_127)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_129 = local_t2p_l2700_963f2ce52c_119
                        value_130 = value_129
                    value_131 = _roots.keep(value_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_132 = local_t2p_l2683_2c4d508d0a_1.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("range")
                _stmt_stack[-1].append(value_134)
                value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                _stmt_stack[-1].append(value_135)
                _roots.operands[0].append(value_135)
                return value_135
            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3(state, local_t2p_l2921_da523468e0_0, local_t2p_l2922_03dfb49f2b_1, local_t2p_l2923_ad271c2979_2, local_t2p_l2924_edf74d251e_3, local_t2p_l2925_dc1e7ef6a5_4, local_t2p_l2926_6ab9830b34_5, local_t2p_l2927_e8a0277a4c_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3 = True
    with state._heap.frame(state, (local_t2p_l2921_da523468e0_0, local_t2p_l2922_03dfb49f2b_1, local_t2p_l2923_ad271c2979_2, local_t2p_l2924_edf74d251e_3, local_t2p_l2925_dc1e7ef6a5_4, local_t2p_l2926_6ab9830b34_5, local_t2p_l2927_e8a0277a4c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("_a")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2928_99ec78c52f_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2928_99ec78c52f_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("_b")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2929_f30514be7d_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2929_f30514be7d_19.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = _Cell("cachedSize")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l2930_23167ebdff_28 = _roots.bind(_Cell(value_28))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = _Cell("itemStart")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l2931_cfb537b207_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = _Cell("key")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l2932_cf62b6983c_36 = _roots.bind(_Cell(value_36))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("flat")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l2933_9b1cc9eca3_40 = value_40
                _roots.scopes[-1].append(local_t2p_l2933_9b1cc9eca3_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = _Cell("itemSize")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(False)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l2934_7e0236214c_44 = value_44
                _roots.scopes[-1].append(local_t2p_l2934_7e0236214c_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = _Cell("delta")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l2935_618f3a027c_48 = _roots.bind(_Cell(value_48))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_50 = local_t2p_l2922_03dfb49f2b_1.get()
                        local_t2p_l2936_ce54a83376_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l2936_ce54a83376_50)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l2936_ce54a83376_50
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = "isIndexInRange"
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_53, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l2937_830ad60c4b_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l2937_830ad60c4b_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l2936_ce54a83376_50
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l2937_830ad60c4b_57
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_60, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l2938_2c4543433e_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l2938_2c4543433e_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = local_t2p_l2938_2c4543433e_63
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l2936_ce54a83376_50
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l2937_830ad60c4b_57
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        try:
                            value_71 = local_t2p_l2926_6ab9830b34_5.get()
                            value_72 = _Cell(value_71)
                            value_73 = _Vector([value_72], 1)
                            local_t2p_l2939_cce6236fbd_73 = _roots.bind(_Cell(value_73))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l2939_cce6236fbd_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_66, value_68, value_70, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_80)
                value_82 = not (value_81)
                value_83 = value_82
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                if value_86:
                    try:
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_87)
                        return value_87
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
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l2930_23167ebdff_28.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l2931_cfb537b207_32.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_94, value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l2932_cf62b6983c_36.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l2933_9b1cc9eca3_40
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l2922_03dfb49f2b_1.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("_flatMeasurements")
                _stmt_stack[-1].append(value_107)
                value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_111 = local_t2p_l2922_03dfb49f2b_1.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell("options")
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_112, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("lanes")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = 1.0
                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_119,))
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_118, value_121)
                        value_123 = value_122
                        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                        _stmt_stack[-1].append(value_124)
                        local_t2p_l2940_0287974719_124 = value_124
                        _roots.scopes[-1].append(local_t2p_l2940_0287974719_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = local_t2p_l2940_0287974719_124
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_127)
                    if value_128:
                        value_130 = local_t2p_l2933_9b1cc9eca3_40
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_133, value_135)
                        value_137 = not (value_136)
                        value_138 = value_137
                        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
                        _stmt_stack[-1].append(value_139)
                        value_129 = value_139
                    else:
                        value_140 = local_t2p_l2940_0287974719_124
                        value_129 = value_140
                    value_141 = _roots.keep(value_129)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_142)
                if value_143:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_144 = local_t2p_l2922_03dfb49f2b_1.get()
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = _Cell(value_144)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell("options")
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                                            _stmt_stack[-1].append(value_147)
                                            local_t2p_l2941_324546b1cc_147 = value_147
                                            _roots.scopes[-1].append(local_t2p_l2941_324546b1cc_147)
                                        with _roots.heap.statement_context:
                                            value_149 = local_t2p_l2941_324546b1cc_147
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = "getItemKey"
                                            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = _Cell(value_152)
                                            _stmt_stack[-1].append(value_153)
                                            value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_150, value_153)
                                            _stmt_stack[-1].append(value_154)
                                            local_t2p_l2942_6945542912_154 = value_154
                                            _roots.scopes[-1].append(local_t2p_l2942_6945542912_154)
                                        with _roots.heap.statement_context:
                                            value_156 = local_t2p_l2941_324546b1cc_147
                                            value_157 = _Cell(value_156)
                                            _stmt_stack[-1].append(value_157)
                                            value_158 = local_t2p_l2942_6945542912_154
                                            value_159 = _Cell(value_158)
                                            _stmt_stack[-1].append(value_159)
                                            value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_157, value_159)
                                            _stmt_stack[-1].append(value_160)
                                            local_t2p_l2943_946d118f9d_160 = value_160
                                            _roots.scopes[-1].append(local_t2p_l2943_946d118f9d_160)
                                        value_162 = local_t2p_l2943_946d118f9d_160
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = local_t2p_l2941_324546b1cc_147
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = local_t2p_l2942_6945542912_154
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        def value_168():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_169 = local_t2p_l2926_6ab9830b34_5.get()
                                                    value_170 = _Cell(value_169)
                                                    value_171 = _Vector([value_170], 1)
                                                    local_t2p_l2944_180957de17_171 = _roots.bind(_Cell(value_171))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_173 = _roots.keep(local_t2p_l2944_180957de17_171)
                                                value_174 = value_173
                                            return value_174
                                        value_175 = _roots.keep(value_168())
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_163, value_165, value_167, value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = value_177
                                    local_t2p_l2945_7700bec1cd_178 = value_178
                                    _roots.scopes[-1].append(local_t2p_l2945_7700bec1cd_178)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_180 = local_t2p_l2932_cf62b6983c_36.get()
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = local_t2p_l2945_7700bec1cd_178
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_181, value_183)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_185 = local_t2p_l2945_7700bec1cd_178
                                value_186 = value_185
                            value_187 = _roots.keep(value_186)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_188 = local_t2p_l2933_9b1cc9eca3_40
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(value_190)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = local_t2p_l2926_6ab9830b34_5.get()
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = 2.0
                                    value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_194,))
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_193, value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_191, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    local_t2p_l2946_4b03be0aed_199 = value_199
                                    _roots.scopes[-1].append(local_t2p_l2946_4b03be0aed_199)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_201 = local_t2p_l2931_cfb537b207_32.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = local_t2p_l2946_4b03be0aed_199
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_202, value_204)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_206 = local_t2p_l2946_4b03be0aed_199
                                value_207 = value_206
                            value_208 = _roots.keep(value_207)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_209 = local_t2p_l2933_9b1cc9eca3_40
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = local_t2p_l2926_6ab9830b34_5.get()
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = 2.0
                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_215,))
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_214, value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = 1.0
                                    value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_220,))
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_219, value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_212, value_224)
                                    _stmt_stack[-1].append(value_225)
                                    local_t2p_l2947_2304b6e4e7_225 = value_225
                                    _roots.scopes[-1].append(local_t2p_l2947_2304b6e4e7_225)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_227 = local_t2p_l2930_23167ebdff_28.get()
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = local_t2p_l2947_2304b6e4e7_225
                                    value_230 = _Cell(value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_228, value_230)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_232 = local_t2p_l2947_2304b6e4e7_225
                                value_233 = value_232
                            value_234 = _roots.keep(value_233)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_235 = _Cell("item")
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(False)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_235, value_236)
                            _stmt_stack[-1].append(value_237)
                            local_t2p_l2948_3345584bce_237 = value_237
                            _roots.scopes[-1].append(local_t2p_l2948_3345584bce_237)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_239 = local_t2p_l2948_3345584bce_237
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = local_t2p_l2922_03dfb49f2b_1.get()
                            _stmt_stack[-1].append(value_241)
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = _Cell("measurementsCache")
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_242, value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = local_t2p_l2926_6ab9830b34_5.get()
                            _stmt_stack[-1].append(value_246)
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_245, value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_240, value_249)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_251 = local_t2p_l2948_3345584bce_237
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_254)
                            value_256 = not (value_255)
                            value_257 = value_256
                            value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_257,))
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_259)
                            if value_260:
                                try:
                                    value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _roots.operands[0].append(value_261)
                                    return value_261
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
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_262 = local_t2p_l2948_3345584bce_237
                                        value_263 = _Cell(value_262)
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = _Cell(value_264)
                                        _stmt_stack[-1].append(value_265)
                                        value_266 = _Cell("key")
                                        _stmt_stack[-1].append(value_266)
                                        value_267 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_265, value_266)
                                        _stmt_stack[-1].append(value_267)
                                        local_t2p_l2949_a4d4249d01_267 = value_267
                                        _roots.scopes[-1].append(local_t2p_l2949_a4d4249d01_267)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_269 = local_t2p_l2932_cf62b6983c_36.get()
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _Cell(value_269)
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = local_t2p_l2949_a4d4249d01_267
                                        value_272 = _Cell(value_271)
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_270, value_272)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_274 = local_t2p_l2949_a4d4249d01_267
                                    value_275 = value_274
                                value_276 = _roots.keep(value_275)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_277 = local_t2p_l2948_3345584bce_237
                                        value_278 = _Cell(value_277)
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _Cell(value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = _Cell("start")
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_280, value_281)
                                        _stmt_stack[-1].append(value_282)
                                        local_t2p_l2950_36737c0ead_282 = value_282
                                        _roots.scopes[-1].append(local_t2p_l2950_36737c0ead_282)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_284 = local_t2p_l2931_cfb537b207_32.get()
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = _Cell(value_284)
                                        _stmt_stack[-1].append(value_285)
                                        value_286 = local_t2p_l2950_36737c0ead_282
                                        value_287 = _Cell(value_286)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_285, value_287)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_289 = local_t2p_l2950_36737c0ead_282
                                    value_290 = value_289
                                value_291 = _roots.keep(value_290)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_292 = local_t2p_l2948_3345584bce_237
                                        value_293 = _Cell(value_292)
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_293)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = _Cell(value_294)
                                        _stmt_stack[-1].append(value_295)
                                        value_296 = _Cell("size")
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_295, value_296)
                                        _stmt_stack[-1].append(value_297)
                                        local_t2p_l2951_7890f05d04_297 = value_297
                                        _roots.scopes[-1].append(local_t2p_l2951_7890f05d04_297)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_299 = local_t2p_l2930_23167ebdff_28.get()
                                        _stmt_stack[-1].append(value_299)
                                        value_300 = _Cell(value_299)
                                        _stmt_stack[-1].append(value_300)
                                        value_301 = local_t2p_l2951_7890f05d04_297
                                        value_302 = _Cell(value_301)
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_300, value_302)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_304 = local_t2p_l2951_7890f05d04_297
                                    value_305 = value_304
                                value_306 = _roots.keep(value_305)
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_307 = local_t2p_l2934_7e0236214c_44
                value_308 = _Cell(value_307)
                _stmt_stack[-1].append(value_308)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_309 = local_t2p_l2922_03dfb49f2b_1.get()
                                _stmt_stack[-1].append(value_309)
                                value_310 = _Cell(value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = _Cell("itemSizeCache")
                                _stmt_stack[-1].append(value_311)
                                value_312 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_310, value_311)
                                _stmt_stack[-1].append(value_312)
                                local_t2p_l2952_3311061a24_312 = value_312
                                _roots.scopes[-1].append(local_t2p_l2952_3311061a24_312)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_314 = local_t2p_l2952_3311061a24_312
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = "get"
                                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_315, value_318)
                                _stmt_stack[-1].append(value_319)
                                local_t2p_l2953_c7bbb82020_319 = value_319
                                _roots.scopes[-1].append(local_t2p_l2953_c7bbb82020_319)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_321 = local_t2p_l2952_3311061a24_312
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = local_t2p_l2953_c7bbb82020_319
                                value_324 = _Cell(value_323)
                                _stmt_stack[-1].append(value_324)
                                value_325 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_322, value_324)
                                _stmt_stack[-1].append(value_325)
                                local_t2p_l2954_cbe89587fa_325 = value_325
                                _roots.scopes[-1].append(local_t2p_l2954_cbe89587fa_325)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_327 = local_t2p_l2954_cbe89587fa_325
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = local_t2p_l2952_3311061a24_312
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = local_t2p_l2953_c7bbb82020_319
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_333 = local_t2p_l2932_cf62b6983c_36.get()
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _roots.keep(_Vector([value_336], 1))
                                    local_t2p_l2955_f5a85080ff_337 = _roots.bind(_Cell(value_337))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_339 = _roots.keep(local_t2p_l2955_f5a85080ff_337)
                                value_340 = value_339
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_328, value_330, value_332, value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = value_342
                        local_t2p_l2956_fec476a979_343 = value_343
                        _roots.scopes[-1].append(local_t2p_l2956_fec476a979_343)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_345 = local_t2p_l2956_fec476a979_343
                    value_346 = value_345.tag
                    value_347 = value_346 == 0
                    value_348 = value_347
                    if not value_347:
                        value_349 = local_t2p_l2956_fec476a979_343
                        value_350 = value_349.tag
                        value_351 = value_350 == 1
                        value_348 = value_351
                    if value_348:
                        value_353 = local_t2p_l2930_23167ebdff_28.get()
                        _stmt_stack[-1].append(value_353)
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_354)
                        _stmt_stack[-1].append(value_355)
                        value_352 = value_355
                    else:
                        value_356 = local_t2p_l2956_fec476a979_343
                        value_352 = value_356
                    value_357 = _roots.keep(value_352)
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_308, value_358)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_360 = local_t2p_l2935_618f3a027c_48.get()
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = local_t2p_l2927_e8a0277a4c_6.get()
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = local_t2p_l2934_7e0236214c_44
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_363, value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_361, value_369)
            except (_Return, _Thrown) as _stmt_error:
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
                value_371 = local_t2p_l2935_618f3a027c_48.get()
                _stmt_stack[-1].append(value_371)
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_372)
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell(value_373)
                _stmt_stack[-1].append(value_374)
                value_375 = 0.0
                value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_375,))
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell(value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_374, value_377)
                value_379 = not (value_378)
                value_380 = value_379
                value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_380,))
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_382)
                if value_383:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_384 = _Cell("wasAtEnd")
                            _stmt_stack[-1].append(value_384)
                            value_385 = _Cell(False)
                            _stmt_stack[-1].append(value_385)
                            value_386 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_384, value_385)
                            _stmt_stack[-1].append(value_386)
                            local_t2p_l2957_432cc1fd51_386 = value_386
                            _roots.scopes[-1].append(local_t2p_l2957_432cc1fd51_386)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_388 = _Cell("prevTotalSize")
                            _stmt_stack[-1].append(value_388)
                            value_389 = _Cell(False)
                            _stmt_stack[-1].append(value_389)
                            value_390 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_388, value_389)
                            _stmt_stack[-1].append(value_390)
                            local_t2p_l2958_1aef39de95_390 = _roots.bind(_Cell(value_390))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_392 = _Cell("scrollOffsetWithAdj")
                            _stmt_stack[-1].append(value_392)
                            value_393 = _Cell(False)
                            _stmt_stack[-1].append(value_393)
                            value_394 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_392, value_393)
                            _stmt_stack[-1].append(value_394)
                            local_t2p_l2959_8b3942af24_394 = value_394
                            _roots.scopes[-1].append(local_t2p_l2959_8b3942af24_394)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_396 = _Cell("defaultShouldAdjust")
                            _stmt_stack[-1].append(value_396)
                            value_397 = _Cell(False)
                            _stmt_stack[-1].append(value_397)
                            value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_396, value_397)
                            _stmt_stack[-1].append(value_398)
                            local_t2p_l2960_92b5eae8dd_398 = value_398
                            _roots.scopes[-1].append(local_t2p_l2960_92b5eae8dd_398)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_400 = _Cell("shouldAdjustScroll")
                            _stmt_stack[-1].append(value_400)
                            value_401 = _Cell(False)
                            _stmt_stack[-1].append(value_401)
                            value_402 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_400, value_401)
                            _stmt_stack[-1].append(value_402)
                            local_t2p_l2961_d12fe6e4bb_402 = value_402
                            _roots.scopes[-1].append(local_t2p_l2961_d12fe6e4bb_402)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_404 = _Cell("adjustedSync")
                            _stmt_stack[-1].append(value_404)
                            value_405 = _Cell(True)
                            _stmt_stack[-1].append(value_405)
                            value_406 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_404, value_405)
                            _stmt_stack[-1].append(value_406)
                            local_t2p_l2962_c6d30f3e06_406 = _roots.bind(_Cell(value_406))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_408 = local_t2p_l2957_432cc1fd51_386
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_410 = local_t2p_l2922_03dfb49f2b_1.get()
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = _Cell(value_410)
                                    _stmt_stack[-1].append(value_411)
                                    value_412 = _Cell("options")
                                    _stmt_stack[-1].append(value_412)
                                    value_413 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_411, value_412)
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = _Cell(value_413)
                                    _stmt_stack[-1].append(value_414)
                                    value_415 = _Cell("anchorTo")
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_414, value_415)
                                    _stmt_stack[-1].append(value_416)
                                    value_417 = _Cell(value_416)
                                    _stmt_stack[-1].append(value_417)
                                    value_418 = "end"
                                    value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_418,))
                                    _stmt_stack[-1].append(value_419)
                                    value_420 = _Cell(value_419)
                                    _stmt_stack[-1].append(value_420)
                                    value_421 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_417, value_420)
                                    value_422 = value_421
                                    value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_422,))
                                    _stmt_stack[-1].append(value_423)
                                    local_t2p_l2963_2048be8036_423 = _roots.bind(_Cell(value_423))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_425 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_425:
                                            break
                                        try:
                                            def value_426():
                                                with _roots.heap.statement_context:
                                                    value_427 = local_t2p_l2963_2048be8036_423.get()
                                                    _stmt_stack[-1].append(value_427)
                                                    value_428 = _Cell(value_427)
                                                    _stmt_stack[-1].append(value_428)
                                                    value_429 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_428)
                                                    if value_429:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_430 = local_t2p_l2922_03dfb49f2b_1.get()
                                                                        _stmt_stack[-1].append(value_430)
                                                                        value_431 = _Cell(value_430)
                                                                        _stmt_stack[-1].append(value_431)
                                                                        value_432 = _Cell("scrollState")
                                                                        _stmt_stack[-1].append(value_432)
                                                                        value_433 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_431, value_432)
                                                                        _stmt_stack[-1].append(value_433)
                                                                        local_t2p_l2964_14861fe307_433 = value_433
                                                                        _roots.scopes[-1].append(local_t2p_l2964_14861fe307_433)
                                                                    with _roots.heap.statement_context:
                                                                        value_435 = local_t2p_l2928_99ec78c52f_10.get()
                                                                        _stmt_stack[-1].append(value_435)
                                                                        value_436 = _Cell(value_435)
                                                                        _stmt_stack[-1].append(value_436)
                                                                        value_437 = local_t2p_l2964_14861fe307_433
                                                                        value_438 = _Cell(value_437)
                                                                        _stmt_stack[-1].append(value_438)
                                                                        value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_436, value_438)
                                                                    value_440 = local_t2p_l2964_14861fe307_433
                                                                    value_441 = value_440
                                                                value_442 = _roots.keep(value_441)
                                                            value_443 = _Cell(value_442)
                                                            _stmt_stack[-1].append(value_443)
                                                            value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                            _stmt_stack[-1].append(value_444)
                                                            value_445 = _Cell(value_444)
                                                            _stmt_stack[-1].append(value_445)
                                                            value_446 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_443, value_445)
                                                            value_447 = value_446
                                                            value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_447,))
                                                            _stmt_stack[-1].append(value_448)
                                                            value_449 = _Cell(value_448)
                                                            _stmt_stack[-1].append(value_449)
                                                            value_450 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_449)
                                                            if value_450:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_452 = 0.0
                                                                        value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_452,))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = value_454
                                                                value_451 = value_455
                                                            else:
                                                                value_456 = local_t2p_l2928_99ec78c52f_10.get()
                                                                _stmt_stack[-1].append(value_456)
                                                                value_457 = _Cell(value_456)
                                                                _stmt_stack[-1].append(value_457)
                                                                value_458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_459 = _Cell(value_458)
                                                                _stmt_stack[-1].append(value_459)
                                                                value_460 = _Cell("behavior")
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_459, value_460)
                                                                _stmt_stack[-1].append(value_461)
                                                                value_451 = value_461
                                                            value_462 = _Cell(value_451)
                                                            _stmt_stack[-1].append(value_462)
                                                            value_463 = "smooth"
                                                            value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
                                                            _stmt_stack[-1].append(value_464)
                                                            value_465 = _Cell(value_464)
                                                            _stmt_stack[-1].append(value_465)
                                                            value_466 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_462, value_465)
                                                            value_467 = not (value_466)
                                                            value_468 = value_467
                                                            value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_468,))
                                                            _stmt_stack[-1].append(value_469)
                                                            local_t2p_l2963_2048be8036_423.value = value_469
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_470 = local_t2p_l2963_2048be8036_423.get()
                                                    _stmt_stack[-1].append(value_470)
                                                    value_471 = _Cell(value_470)
                                                    _stmt_stack[-1].append(value_471)
                                                    value_472 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_471)
                                                    if value_472:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_473 = local_t2p_l2922_03dfb49f2b_1.get()
                                                                    local_t2p_l2965_732eec0d1f_473 = value_473
                                                                    _roots.scopes[-1].append(local_t2p_l2965_732eec0d1f_473)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_475 = local_t2p_l2965_732eec0d1f_473
                                                                    value_476 = _Cell(value_475)
                                                                    _stmt_stack[-1].append(value_476)
                                                                    value_477 = "getVirtualDistanceFromEnd"
                                                                    value_478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_477,))
                                                                    _stmt_stack[-1].append(value_478)
                                                                    value_479 = _Cell(value_478)
                                                                    _stmt_stack[-1].append(value_479)
                                                                    value_480 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_476, value_479)
                                                                    _stmt_stack[-1].append(value_480)
                                                                    local_t2p_l2966_87a1a1fcc1_480 = value_480
                                                                    _roots.scopes[-1].append(local_t2p_l2966_87a1a1fcc1_480)
                                                                with _roots.heap.statement_context:
                                                                    value_482 = local_t2p_l2965_732eec0d1f_473
                                                                    value_483 = _Cell(value_482)
                                                                    _stmt_stack[-1].append(value_483)
                                                                    value_484 = local_t2p_l2966_87a1a1fcc1_480
                                                                    value_485 = _Cell(value_484)
                                                                    _stmt_stack[-1].append(value_485)
                                                                    value_486 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_483, value_485)
                                                                    _stmt_stack[-1].append(value_486)
                                                                    local_t2p_l2967_7e3f89cce7_486 = value_486
                                                                    _roots.scopes[-1].append(local_t2p_l2967_7e3f89cce7_486)
                                                                value_488 = local_t2p_l2967_7e3f89cce7_486
                                                                value_489 = _Cell(value_488)
                                                                _stmt_stack[-1].append(value_489)
                                                                value_490 = local_t2p_l2965_732eec0d1f_473
                                                                value_491 = _Cell(value_490)
                                                                _stmt_stack[-1].append(value_491)
                                                                value_492 = local_t2p_l2966_87a1a1fcc1_480
                                                                value_493 = _Cell(value_492)
                                                                _stmt_stack[-1].append(value_493)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_494 = _Vector([], 0)
                                                                        local_t2p_l2968_14d9bf9c0d_494 = _roots.bind(_Cell(value_494))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_496 = _roots.keep(local_t2p_l2968_14d9bf9c0d_494)
                                                                    value_497 = value_496
                                                                value_498 = _Cell(value_497)
                                                                _stmt_stack[-1].append(value_498)
                                                                value_499 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_489, value_491, value_493, value_498)
                                                                _stmt_stack[-1].append(value_499)
                                                                value_500 = value_499
                                                            value_501 = _Cell(value_500)
                                                            _stmt_stack[-1].append(value_501)
                                                            value_502 = local_t2p_l2922_03dfb49f2b_1.get()
                                                            _stmt_stack[-1].append(value_502)
                                                            value_503 = _Cell(value_502)
                                                            _stmt_stack[-1].append(value_503)
                                                            value_504 = _Cell("options")
                                                            _stmt_stack[-1].append(value_504)
                                                            value_505 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_503, value_504)
                                                            _stmt_stack[-1].append(value_505)
                                                            value_506 = _Cell(value_505)
                                                            _stmt_stack[-1].append(value_506)
                                                            value_507 = _Cell("scrollEndThreshold")
                                                            _stmt_stack[-1].append(value_507)
                                                            value_508 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_506, value_507)
                                                            _stmt_stack[-1].append(value_508)
                                                            value_509 = _Cell(value_508)
                                                            _stmt_stack[-1].append(value_509)
                                                            value_510 = _Cell("Le")
                                                            _stmt_stack[-1].append(value_510)
                                                            value_511 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_501, value_509, value_510)
                                                            value_512 = value_511
                                                            value_513 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_512,))
                                                            _stmt_stack[-1].append(value_513)
                                                            local_t2p_l2963_2048be8036_423.value = value_513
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
                                            value_426()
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
                                value_514 = local_t2p_l2963_2048be8036_423.get()
                                _stmt_stack[-1].append(value_514)
                                value_515 = value_514
                            value_516 = _Cell(value_515)
                            _stmt_stack[-1].append(value_516)
                            value_517 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_409, value_516)
                        _stmt_stack.append([])
                        try:
                            value_518 = local_t2p_l2958_1aef39de95_390.get()
                            _stmt_stack[-1].append(value_518)
                            value_519 = _Cell(value_518)
                            _stmt_stack[-1].append(value_519)
                            value_520 = local_t2p_l2957_432cc1fd51_386
                            value_521 = _Cell(value_520)
                            _stmt_stack[-1].append(value_521)
                            value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521)
                            _stmt_stack[-1].append(value_522)
                            value_523 = _Cell(value_522)
                            _stmt_stack[-1].append(value_523)
                            value_524 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_523)
                            if value_524:
                                with _roots.heap.scope_context:
                                    try:
                                        value_526 = local_t2p_l2922_03dfb49f2b_1.get()
                                        local_t2p_l2969_b7268b6272_526 = value_526
                                        _roots.scopes[-1].append(local_t2p_l2969_b7268b6272_526)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_528 = local_t2p_l2969_b7268b6272_526
                                        value_529 = _Cell(value_528)
                                        _stmt_stack[-1].append(value_529)
                                        value_530 = "getTotalSize"
                                        value_531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_530,))
                                        _stmt_stack[-1].append(value_531)
                                        value_532 = _Cell(value_531)
                                        _stmt_stack[-1].append(value_532)
                                        value_533 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_529, value_532)
                                        _stmt_stack[-1].append(value_533)
                                        local_t2p_l2970_da61af7284_533 = value_533
                                        _roots.scopes[-1].append(local_t2p_l2970_da61af7284_533)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_535 = local_t2p_l2969_b7268b6272_526
                                        value_536 = _Cell(value_535)
                                        _stmt_stack[-1].append(value_536)
                                        value_537 = local_t2p_l2970_da61af7284_533
                                        value_538 = _Cell(value_537)
                                        _stmt_stack[-1].append(value_538)
                                        value_539 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_536, value_538)
                                        _stmt_stack[-1].append(value_539)
                                        local_t2p_l2971_c8a9e9d2c3_539 = value_539
                                        _roots.scopes[-1].append(local_t2p_l2971_c8a9e9d2c3_539)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_541 = local_t2p_l2971_c8a9e9d2c3_539
                                    value_542 = _Cell(value_541)
                                    _stmt_stack[-1].append(value_542)
                                    value_543 = local_t2p_l2969_b7268b6272_526
                                    value_544 = _Cell(value_543)
                                    _stmt_stack[-1].append(value_544)
                                    value_545 = local_t2p_l2970_da61af7284_533
                                    value_546 = _Cell(value_545)
                                    _stmt_stack[-1].append(value_546)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_547 = _Vector([], 0)
                                            local_t2p_l2972_0f3ca9c1b4_547 = _roots.bind(_Cell(value_547))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_549 = _roots.keep(local_t2p_l2972_0f3ca9c1b4_547)
                                        value_550 = value_549
                                    value_551 = _Cell(value_550)
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_542, value_544, value_546, value_551)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = value_552
                                value_525 = value_553
                            else:
                                value_554 = 0.0
                                value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_554,))
                                _stmt_stack[-1].append(value_555)
                                value_525 = value_555
                            value_556 = _Cell(value_525)
                            _stmt_stack[-1].append(value_556)
                            value_557 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_519, value_556)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_558 = local_t2p_l2959_8b3942af24_394
                            value_559 = _Cell(value_558)
                            _stmt_stack[-1].append(value_559)
                            with _roots.heap.scope_context:
                                try:
                                    value_560 = local_t2p_l2922_03dfb49f2b_1.get()
                                    local_t2p_l2973_800e7dcfd4_560 = value_560
                                    _roots.scopes[-1].append(local_t2p_l2973_800e7dcfd4_560)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_562 = local_t2p_l2973_800e7dcfd4_560
                                    value_563 = _Cell(value_562)
                                    _stmt_stack[-1].append(value_563)
                                    value_564 = "getScrollOffset"
                                    value_565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_564,))
                                    _stmt_stack[-1].append(value_565)
                                    value_566 = _Cell(value_565)
                                    _stmt_stack[-1].append(value_566)
                                    value_567 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_563, value_566)
                                    _stmt_stack[-1].append(value_567)
                                    local_t2p_l2974_b2c5e57c59_567 = value_567
                                    _roots.scopes[-1].append(local_t2p_l2974_b2c5e57c59_567)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_569 = local_t2p_l2973_800e7dcfd4_560
                                    value_570 = _Cell(value_569)
                                    _stmt_stack[-1].append(value_570)
                                    value_571 = local_t2p_l2974_b2c5e57c59_567
                                    value_572 = _Cell(value_571)
                                    _stmt_stack[-1].append(value_572)
                                    value_573 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_570, value_572)
                                    _stmt_stack[-1].append(value_573)
                                    local_t2p_l2975_9375acc5e4_573 = value_573
                                    _roots.scopes[-1].append(local_t2p_l2975_9375acc5e4_573)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_575 = local_t2p_l2975_9375acc5e4_573
                                value_576 = _Cell(value_575)
                                _stmt_stack[-1].append(value_576)
                                value_577 = local_t2p_l2973_800e7dcfd4_560
                                value_578 = _Cell(value_577)
                                _stmt_stack[-1].append(value_578)
                                value_579 = local_t2p_l2974_b2c5e57c59_567
                                value_580 = _Cell(value_579)
                                _stmt_stack[-1].append(value_580)
                                with _roots.heap.scope_context:
                                    try:
                                        value_581 = _Vector([], 0)
                                        local_t2p_l2976_bea3835ac1_581 = _roots.bind(_Cell(value_581))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_583 = _roots.keep(local_t2p_l2976_bea3835ac1_581)
                                    value_584 = value_583
                                value_585 = _Cell(value_584)
                                _stmt_stack[-1].append(value_585)
                                value_586 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_576, value_578, value_580, value_585)
                                _stmt_stack[-1].append(value_586)
                                value_587 = value_586
                            value_588 = _Cell(value_587)
                            _stmt_stack[-1].append(value_588)
                            value_589 = local_t2p_l2922_03dfb49f2b_1.get()
                            _stmt_stack[-1].append(value_589)
                            value_590 = _Cell(value_589)
                            _stmt_stack[-1].append(value_590)
                            value_591 = _Cell("scrollAdjustments")
                            _stmt_stack[-1].append(value_591)
                            value_592 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_590, value_591)
                            _stmt_stack[-1].append(value_592)
                            value_593 = _Cell(value_592)
                            _stmt_stack[-1].append(value_593)
                            value_594 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_588, value_593)
                            _stmt_stack[-1].append(value_594)
                            value_595 = _Cell(value_594)
                            _stmt_stack[-1].append(value_595)
                            value_596 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_559, value_595)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_597 = local_t2p_l2960_92b5eae8dd_398
                            value_598 = _Cell(value_597)
                            _stmt_stack[-1].append(value_598)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_599 = local_t2p_l2922_03dfb49f2b_1.get()
                                    _stmt_stack[-1].append(value_599)
                                    value_600 = _Cell(value_599)
                                    _stmt_stack[-1].append(value_600)
                                    value_601 = _Cell("itemSizeCache")
                                    _stmt_stack[-1].append(value_601)
                                    value_602 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_600, value_601)
                                    _stmt_stack[-1].append(value_602)
                                    local_t2p_l2977_4caf908b11_602 = value_602
                                    _roots.scopes[-1].append(local_t2p_l2977_4caf908b11_602)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_604 = local_t2p_l2977_4caf908b11_602
                                    value_605 = _Cell(value_604)
                                    _stmt_stack[-1].append(value_605)
                                    value_606 = "has"
                                    value_607 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_606,))
                                    _stmt_stack[-1].append(value_607)
                                    value_608 = _Cell(value_607)
                                    _stmt_stack[-1].append(value_608)
                                    value_609 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_605, value_608)
                                    _stmt_stack[-1].append(value_609)
                                    local_t2p_l2978_0c2ec2ebfe_609 = value_609
                                    _roots.scopes[-1].append(local_t2p_l2978_0c2ec2ebfe_609)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_611 = local_t2p_l2977_4caf908b11_602
                                    value_612 = _Cell(value_611)
                                    _stmt_stack[-1].append(value_612)
                                    value_613 = local_t2p_l2978_0c2ec2ebfe_609
                                    value_614 = _Cell(value_613)
                                    _stmt_stack[-1].append(value_614)
                                    value_615 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_612, value_614)
                                    _stmt_stack[-1].append(value_615)
                                    local_t2p_l2979_e598ed5474_615 = value_615
                                    _roots.scopes[-1].append(local_t2p_l2979_e598ed5474_615)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_617 = local_t2p_l2979_e598ed5474_615
                                value_618 = _Cell(value_617)
                                _stmt_stack[-1].append(value_618)
                                value_619 = local_t2p_l2977_4caf908b11_602
                                value_620 = _Cell(value_619)
                                _stmt_stack[-1].append(value_620)
                                value_621 = local_t2p_l2978_0c2ec2ebfe_609
                                value_622 = _Cell(value_621)
                                _stmt_stack[-1].append(value_622)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_623 = local_t2p_l2932_cf62b6983c_36.get()
                                        _stmt_stack[-1].append(value_623)
                                        value_624 = _Cell(value_623)
                                        _stmt_stack[-1].append(value_624)
                                        value_625 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_624)
                                        _stmt_stack[-1].append(value_625)
                                        value_626 = _Cell(value_625)
                                        _stmt_stack[-1].append(value_626)
                                        value_627 = _roots.keep(_Vector([value_626], 1))
                                        local_t2p_l2980_0caf4e797e_627 = _roots.bind(_Cell(value_627))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_629 = _roots.keep(local_t2p_l2980_0caf4e797e_627)
                                    value_630 = value_629
                                value_631 = _Cell(value_630)
                                _stmt_stack[-1].append(value_631)
                                value_632 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_618, value_620, value_622, value_631)
                                _stmt_stack[-1].append(value_632)
                                value_633 = value_632
                            value_634 = _Cell(value_633)
                            _stmt_stack[-1].append(value_634)
                            value_635 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_634)
                            value_636 = not (value_635)
                            value_637 = value_636
                            value_638 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_637,))
                            _stmt_stack[-1].append(value_638)
                            value_639 = _Cell(value_638)
                            _stmt_stack[-1].append(value_639)
                            value_640 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_639)
                            if value_640:
                                value_642 = local_t2p_l2931_cfb537b207_32.get()
                                _stmt_stack[-1].append(value_642)
                                value_643 = _Cell(value_642)
                                _stmt_stack[-1].append(value_643)
                                value_644 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_643)
                                _stmt_stack[-1].append(value_644)
                                value_645 = _Cell(value_644)
                                _stmt_stack[-1].append(value_645)
                                value_646 = local_t2p_l2959_8b3942af24_394
                                value_647 = _Cell(value_646)
                                _stmt_stack[-1].append(value_647)
                                value_648 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_647)
                                _stmt_stack[-1].append(value_648)
                                value_649 = _Cell(value_648)
                                _stmt_stack[-1].append(value_649)
                                value_650 = _Cell("Lt")
                                _stmt_stack[-1].append(value_650)
                                value_651 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_645, value_649, value_650)
                                value_652 = value_651
                                value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_652,))
                                _stmt_stack[-1].append(value_653)
                                value_641 = value_653
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_654 = local_t2p_l2931_cfb537b207_32.get()
                                        _stmt_stack[-1].append(value_654)
                                        value_655 = _Cell(value_654)
                                        _stmt_stack[-1].append(value_655)
                                        value_656 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_655)
                                        _stmt_stack[-1].append(value_656)
                                        value_657 = _Cell(value_656)
                                        _stmt_stack[-1].append(value_657)
                                        value_658 = local_t2p_l2934_7e0236214c_44
                                        value_659 = _Cell(value_658)
                                        _stmt_stack[-1].append(value_659)
                                        value_660 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_659)
                                        _stmt_stack[-1].append(value_660)
                                        value_661 = _Cell(value_660)
                                        _stmt_stack[-1].append(value_661)
                                        value_662 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_657, value_661)
                                        _stmt_stack[-1].append(value_662)
                                        value_663 = _Cell(value_662)
                                        _stmt_stack[-1].append(value_663)
                                        value_664 = local_t2p_l2959_8b3942af24_394
                                        value_665 = _Cell(value_664)
                                        _stmt_stack[-1].append(value_665)
                                        value_666 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_665)
                                        _stmt_stack[-1].append(value_666)
                                        value_667 = _Cell(value_666)
                                        _stmt_stack[-1].append(value_667)
                                        value_668 = _Cell("Le")
                                        _stmt_stack[-1].append(value_668)
                                        value_669 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_663, value_667, value_668)
                                        value_670 = value_669
                                        value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_670,))
                                        _stmt_stack[-1].append(value_671)
                                        local_t2p_l2981_b24843ea65_671 = value_671
                                        _roots.scopes[-1].append(local_t2p_l2981_b24843ea65_671)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_673 = local_t2p_l2981_b24843ea65_671
                                    value_674 = _Cell(value_673)
                                    _stmt_stack[-1].append(value_674)
                                    value_675 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_674)
                                    if value_675:
                                        value_677 = local_t2p_l2922_03dfb49f2b_1.get()
                                        _stmt_stack[-1].append(value_677)
                                        value_678 = _Cell(value_677)
                                        _stmt_stack[-1].append(value_678)
                                        value_679 = _Cell("scrollDirection")
                                        _stmt_stack[-1].append(value_679)
                                        value_680 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_678, value_679)
                                        _stmt_stack[-1].append(value_680)
                                        value_681 = _Cell(value_680)
                                        _stmt_stack[-1].append(value_681)
                                        value_682 = "backward"
                                        value_683 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_682,))
                                        _stmt_stack[-1].append(value_683)
                                        value_684 = _Cell(value_683)
                                        _stmt_stack[-1].append(value_684)
                                        value_685 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_681, value_684)
                                        value_686 = not (value_685)
                                        value_687 = value_686
                                        value_688 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_687,))
                                        _stmt_stack[-1].append(value_688)
                                        value_676 = value_688
                                    else:
                                        value_689 = local_t2p_l2981_b24843ea65_671
                                        value_676 = value_689
                                    value_690 = _roots.keep(value_676)
                                value_641 = value_690
                            value_691 = _Cell(value_641)
                            _stmt_stack[-1].append(value_691)
                            value_692 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_598, value_691)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_693 = local_t2p_l2961_d12fe6e4bb_402
                            value_694 = _Cell(value_693)
                            _stmt_stack[-1].append(value_694)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_695():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_696 = local_t2p_l2922_03dfb49f2b_1.get()
                                                    _stmt_stack[-1].append(value_696)
                                                    value_697 = _Cell(value_696)
                                                    _stmt_stack[-1].append(value_697)
                                                    value_698 = _Cell("scrollState")
                                                    _stmt_stack[-1].append(value_698)
                                                    value_699 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_697, value_698)
                                                    _stmt_stack[-1].append(value_699)
                                                    local_t2p_l2982_bd5ce9c8b0_699 = value_699
                                                    _roots.scopes[-1].append(local_t2p_l2982_bd5ce9c8b0_699)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_701 = local_t2p_l2929_f30514be7d_19.get()
                                                    _stmt_stack[-1].append(value_701)
                                                    value_702 = _Cell(value_701)
                                                    _stmt_stack[-1].append(value_702)
                                                    value_703 = local_t2p_l2982_bd5ce9c8b0_699
                                                    value_704 = _Cell(value_703)
                                                    _stmt_stack[-1].append(value_704)
                                                    value_705 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_702, value_704)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_706 = local_t2p_l2982_bd5ce9c8b0_699
                                                value_707 = value_706
                                            return value_707
                                        value_708 = _roots.keep(value_695())
                                        value_709 = value_708
                                    value_710 = _Cell(value_709)
                                    _stmt_stack[-1].append(value_710)
                                    value_711 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_711)
                                    value_712 = _Cell(value_711)
                                    _stmt_stack[-1].append(value_712)
                                    value_713 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_710, value_712)
                                    value_714 = value_713
                                    value_715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_714,))
                                    _stmt_stack[-1].append(value_715)
                                    value_716 = _Cell(value_715)
                                    _stmt_stack[-1].append(value_716)
                                    value_717 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_716)
                                    if value_717:
                                        def value_719():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_720 = 0.0
                                                    value_721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_720,))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_722 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_722)
                                                value_723 = value_722
                                            return value_723
                                        value_724 = _roots.keep(value_719())
                                        value_718 = value_724
                                    else:
                                        value_725 = local_t2p_l2929_f30514be7d_19.get()
                                        _stmt_stack[-1].append(value_725)
                                        value_726 = _Cell(value_725)
                                        _stmt_stack[-1].append(value_726)
                                        value_727 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_726)
                                        _stmt_stack[-1].append(value_727)
                                        value_728 = _Cell(value_727)
                                        _stmt_stack[-1].append(value_728)
                                        value_729 = _Cell("behavior")
                                        _stmt_stack[-1].append(value_729)
                                        value_730 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_728, value_729)
                                        _stmt_stack[-1].append(value_730)
                                        value_718 = value_730
                                    value_731 = _Cell(value_718)
                                    _stmt_stack[-1].append(value_731)
                                    value_732 = "smooth"
                                    value_733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_732,))
                                    _stmt_stack[-1].append(value_733)
                                    value_734 = _Cell(value_733)
                                    _stmt_stack[-1].append(value_734)
                                    value_735 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_731, value_734)
                                    value_736 = not (value_735)
                                    value_737 = value_736
                                    value_738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_737,))
                                    _stmt_stack[-1].append(value_738)
                                    local_t2p_l2983_3faeab1e86_738 = value_738
                                    _roots.scopes[-1].append(local_t2p_l2983_3faeab1e86_738)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_740 = local_t2p_l2983_3faeab1e86_738
                                value_741 = _Cell(value_740)
                                _stmt_stack[-1].append(value_741)
                                value_742 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_741)
                                if value_742:
                                    value_744 = local_t2p_l2922_03dfb49f2b_1.get()
                                    _stmt_stack[-1].append(value_744)
                                    value_745 = _Cell(value_744)
                                    _stmt_stack[-1].append(value_745)
                                    value_746 = _Cell("shouldAdjustScrollPositionOnItemSizeChange")
                                    _stmt_stack[-1].append(value_746)
                                    value_747 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_745, value_746)
                                    _stmt_stack[-1].append(value_747)
                                    value_748 = _Cell(value_747)
                                    _stmt_stack[-1].append(value_748)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_749 = 0.0
                                            value_750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_749,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_751 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_751)
                                        value_752 = value_751
                                    value_753 = _Cell(value_752)
                                    _stmt_stack[-1].append(value_753)
                                    value_754 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_748, value_753)
                                    value_755 = not (value_754)
                                    value_756 = value_755
                                    value_757 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_756,))
                                    _stmt_stack[-1].append(value_757)
                                    value_758 = _Cell(value_757)
                                    _stmt_stack[-1].append(value_758)
                                    value_759 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_758)
                                    if value_759:
                                        def value_761():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_762 = local_t2p_l2922_03dfb49f2b_1.get()
                                                    local_t2p_l2984_cbe4bb373e_762 = value_762
                                                    _roots.scopes[-1].append(local_t2p_l2984_cbe4bb373e_762)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_764 = local_t2p_l2984_cbe4bb373e_762
                                                    value_765 = _Cell(value_764)
                                                    _stmt_stack[-1].append(value_765)
                                                    value_766 = "shouldAdjustScrollPositionOnItemSizeChange"
                                                    value_767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_766,))
                                                    _stmt_stack[-1].append(value_767)
                                                    value_768 = _Cell(value_767)
                                                    _stmt_stack[-1].append(value_768)
                                                    value_769 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_765, value_768)
                                                    _stmt_stack[-1].append(value_769)
                                                    local_t2p_l2985_684f23c99a_769 = value_769
                                                    _roots.scopes[-1].append(local_t2p_l2985_684f23c99a_769)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_771 = local_t2p_l2984_cbe4bb373e_762
                                                    value_772 = _Cell(value_771)
                                                    _stmt_stack[-1].append(value_772)
                                                    value_773 = local_t2p_l2985_684f23c99a_769
                                                    value_774 = _Cell(value_773)
                                                    _stmt_stack[-1].append(value_774)
                                                    value_775 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_772, value_774)
                                                    _stmt_stack[-1].append(value_775)
                                                    local_t2p_l2986_928f54bfa2_775 = value_775
                                                    _roots.scopes[-1].append(local_t2p_l2986_928f54bfa2_775)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_777 = local_t2p_l2986_928f54bfa2_775
                                                value_778 = _Cell(value_777)
                                                _stmt_stack[-1].append(value_778)
                                                value_779 = local_t2p_l2984_cbe4bb373e_762
                                                value_780 = _Cell(value_779)
                                                _stmt_stack[-1].append(value_780)
                                                value_781 = local_t2p_l2985_684f23c99a_769
                                                value_782 = _Cell(value_781)
                                                _stmt_stack[-1].append(value_782)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_783 = local_t2p_l2922_03dfb49f2b_1.get()
                                                                _stmt_stack[-1].append(value_783)
                                                                value_784 = _Cell(value_783)
                                                                _stmt_stack[-1].append(value_784)
                                                                value_785 = _Cell("measurementsCache")
                                                                _stmt_stack[-1].append(value_785)
                                                                value_786 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_784, value_785)
                                                                _stmt_stack[-1].append(value_786)
                                                                value_787 = _Cell(value_786)
                                                                _stmt_stack[-1].append(value_787)
                                                                value_788 = local_t2p_l2926_6ab9830b34_5.get()
                                                                _stmt_stack[-1].append(value_788)
                                                                value_789 = _Cell(value_788)
                                                                _stmt_stack[-1].append(value_789)
                                                                value_790 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_787, value_789)
                                                                _stmt_stack[-1].append(value_790)
                                                                local_t2p_l2987_500d4e8520_790 = value_790
                                                                _roots.scopes[-1].append(local_t2p_l2987_500d4e8520_790)
                                                            value_792 = local_t2p_l2987_500d4e8520_790
                                                            value_793 = value_792.tag
                                                            value_794 = value_793 == 0
                                                            value_795 = value_794
                                                            if not value_794:
                                                                value_796 = local_t2p_l2987_500d4e8520_790
                                                                value_797 = value_796.tag
                                                                value_798 = value_797 == 1
                                                                value_795 = value_798
                                                            if value_795:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_800 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                        _stmt_stack[-1].append(value_800)
                                                                        local_t2p_l2988_e06f566516_800 = value_800
                                                                        _roots.scopes[-1].append(local_t2p_l2988_e06f566516_800)
                                                                    with _roots.heap.statement_context:
                                                                        value_802 = local_t2p_l2988_e06f566516_800
                                                                        value_803 = _Cell(value_802)
                                                                        _stmt_stack[-1].append(value_803)
                                                                        value_804 = _Cell("index")
                                                                        _stmt_stack[-1].append(value_804)
                                                                        value_805 = local_t2p_l2926_6ab9830b34_5.get()
                                                                        _stmt_stack[-1].append(value_805)
                                                                        value_806 = _Cell(value_805)
                                                                        _stmt_stack[-1].append(value_806)
                                                                        value_807 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_803, value_804, value_806)
                                                                    with _roots.heap.statement_context:
                                                                        value_808 = local_t2p_l2988_e06f566516_800
                                                                        value_809 = _Cell(value_808)
                                                                        _stmt_stack[-1].append(value_809)
                                                                        value_810 = _Cell("key")
                                                                        _stmt_stack[-1].append(value_810)
                                                                        value_811 = local_t2p_l2932_cf62b6983c_36.get()
                                                                        _stmt_stack[-1].append(value_811)
                                                                        value_812 = _Cell(value_811)
                                                                        _stmt_stack[-1].append(value_812)
                                                                        value_813 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_812)
                                                                        _stmt_stack[-1].append(value_813)
                                                                        value_814 = _Cell(value_813)
                                                                        _stmt_stack[-1].append(value_814)
                                                                        value_815 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_809, value_810, value_814)
                                                                    with _roots.heap.statement_context:
                                                                        value_816 = local_t2p_l2988_e06f566516_800
                                                                        value_817 = _Cell(value_816)
                                                                        _stmt_stack[-1].append(value_817)
                                                                        value_818 = _Cell("start")
                                                                        _stmt_stack[-1].append(value_818)
                                                                        value_819 = local_t2p_l2931_cfb537b207_32.get()
                                                                        _stmt_stack[-1].append(value_819)
                                                                        value_820 = _Cell(value_819)
                                                                        _stmt_stack[-1].append(value_820)
                                                                        value_821 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_820)
                                                                        _stmt_stack[-1].append(value_821)
                                                                        value_822 = _Cell(value_821)
                                                                        _stmt_stack[-1].append(value_822)
                                                                        value_823 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_817, value_818, value_822)
                                                                    with _roots.heap.statement_context:
                                                                        value_824 = local_t2p_l2988_e06f566516_800
                                                                        value_825 = _Cell(value_824)
                                                                        _stmt_stack[-1].append(value_825)
                                                                        value_826 = _Cell("size")
                                                                        _stmt_stack[-1].append(value_826)
                                                                        value_827 = local_t2p_l2930_23167ebdff_28.get()
                                                                        _stmt_stack[-1].append(value_827)
                                                                        value_828 = _Cell(value_827)
                                                                        _stmt_stack[-1].append(value_828)
                                                                        value_829 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_828)
                                                                        _stmt_stack[-1].append(value_829)
                                                                        value_830 = _Cell(value_829)
                                                                        _stmt_stack[-1].append(value_830)
                                                                        value_831 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_825, value_826, value_830)
                                                                    with _roots.heap.statement_context:
                                                                        value_832 = local_t2p_l2988_e06f566516_800
                                                                        value_833 = _Cell(value_832)
                                                                        _stmt_stack[-1].append(value_833)
                                                                        value_834 = _Cell("end")
                                                                        _stmt_stack[-1].append(value_834)
                                                                        value_835 = local_t2p_l2931_cfb537b207_32.get()
                                                                        _stmt_stack[-1].append(value_835)
                                                                        value_836 = _Cell(value_835)
                                                                        _stmt_stack[-1].append(value_836)
                                                                        value_837 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_836)
                                                                        _stmt_stack[-1].append(value_837)
                                                                        value_838 = _Cell(value_837)
                                                                        _stmt_stack[-1].append(value_838)
                                                                        value_839 = local_t2p_l2930_23167ebdff_28.get()
                                                                        _stmt_stack[-1].append(value_839)
                                                                        value_840 = _Cell(value_839)
                                                                        _stmt_stack[-1].append(value_840)
                                                                        value_841 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_840)
                                                                        _stmt_stack[-1].append(value_841)
                                                                        value_842 = _Cell(value_841)
                                                                        _stmt_stack[-1].append(value_842)
                                                                        value_843 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_838, value_842)
                                                                        _stmt_stack[-1].append(value_843)
                                                                        value_844 = _Cell(value_843)
                                                                        _stmt_stack[-1].append(value_844)
                                                                        value_845 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_833, value_834, value_844)
                                                                    with _roots.heap.statement_context:
                                                                        value_846 = local_t2p_l2988_e06f566516_800
                                                                        value_847 = _Cell(value_846)
                                                                        _stmt_stack[-1].append(value_847)
                                                                        value_848 = _Cell("lane")
                                                                        _stmt_stack[-1].append(value_848)
                                                                        value_849 = 0.0
                                                                        value_850 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_849,))
                                                                        _stmt_stack[-1].append(value_850)
                                                                        value_851 = _Cell(value_850)
                                                                        _stmt_stack[-1].append(value_851)
                                                                        value_852 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_847, value_848, value_851)
                                                                    value_853 = local_t2p_l2988_e06f566516_800
                                                                    value_854 = value_853
                                                                value_799 = value_854
                                                            else:
                                                                value_855 = local_t2p_l2987_500d4e8520_790
                                                                value_799 = value_855
                                                            value_856 = _roots.keep(value_799)
                                                        value_857 = _Cell(value_856)
                                                        _stmt_stack[-1].append(value_857)
                                                        value_858 = local_t2p_l2935_618f3a027c_48.get()
                                                        _stmt_stack[-1].append(value_858)
                                                        value_859 = _Cell(value_858)
                                                        _stmt_stack[-1].append(value_859)
                                                        value_860 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_859)
                                                        _stmt_stack[-1].append(value_860)
                                                        value_861 = _Cell(value_860)
                                                        _stmt_stack[-1].append(value_861)
                                                        value_862 = local_t2p_l2922_03dfb49f2b_1.get()
                                                        _stmt_stack[-1].append(value_862)
                                                        value_863 = _Cell(value_862)
                                                        _stmt_stack[-1].append(value_863)
                                                        value_864 = _roots.keep(_Vector([value_857, value_861, value_863], 3))
                                                        local_t2p_l2989_ac45644fe9_864 = _roots.bind(_Cell(value_864))
                                                    value_866 = _roots.keep(local_t2p_l2989_ac45644fe9_864)
                                                    value_867 = value_866
                                                value_868 = _Cell(value_867)
                                                _stmt_stack[-1].append(value_868)
                                                value_869 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_778, value_780, value_782, value_868)
                                                _stmt_stack[-1].append(value_869)
                                                value_870 = value_869
                                            return value_870
                                        value_871 = _roots.keep(value_761())
                                        value_760 = value_871
                                    else:
                                        value_872 = local_t2p_l2960_92b5eae8dd_398
                                        value_873 = _Cell(value_872)
                                        _stmt_stack[-1].append(value_873)
                                        value_874 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_873)
                                        _stmt_stack[-1].append(value_874)
                                        value_760 = value_874
                                    value_743 = value_760
                                else:
                                    value_875 = local_t2p_l2983_3faeab1e86_738
                                    value_743 = value_875
                                value_876 = _roots.keep(value_743)
                            value_877 = _Cell(value_876)
                            _stmt_stack[-1].append(value_877)
                            value_878 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_694, value_877)
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_879 = local_t2p_l2922_03dfb49f2b_1.get()
                                    _stmt_stack[-1].append(value_879)
                                    value_880 = _Cell(value_879)
                                    _stmt_stack[-1].append(value_880)
                                    value_881 = _Cell("pendingMin")
                                    _stmt_stack[-1].append(value_881)
                                    value_882 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_880, value_881)
                                    _stmt_stack[-1].append(value_882)
                                    value_883 = _Cell(value_882)
                                    _stmt_stack[-1].append(value_883)
                                    value_884 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_884)
                                    value_885 = _Cell(value_884)
                                    _stmt_stack[-1].append(value_885)
                                    value_886 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_883, value_885)
                                    value_887 = value_886
                                    value_888 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_887,))
                                    _stmt_stack[-1].append(value_888)
                                    local_t2p_l2990_f665050296_888 = value_888
                                    _roots.scopes[-1].append(local_t2p_l2990_f665050296_888)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_890 = local_t2p_l2990_f665050296_888
                                value_891 = _Cell(value_890)
                                _stmt_stack[-1].append(value_891)
                                value_892 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_891)
                                if value_892:
                                    value_894 = local_t2p_l2990_f665050296_888
                                    value_893 = value_894
                                else:
                                    value_895 = local_t2p_l2926_6ab9830b34_5.get()
                                    _stmt_stack[-1].append(value_895)
                                    value_896 = _Cell(value_895)
                                    _stmt_stack[-1].append(value_896)
                                    value_897 = local_t2p_l2922_03dfb49f2b_1.get()
                                    _stmt_stack[-1].append(value_897)
                                    value_898 = _Cell(value_897)
                                    _stmt_stack[-1].append(value_898)
                                    value_899 = _Cell("pendingMin")
                                    _stmt_stack[-1].append(value_899)
                                    value_900 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_898, value_899)
                                    _stmt_stack[-1].append(value_900)
                                    value_901 = _Cell(value_900)
                                    _stmt_stack[-1].append(value_901)
                                    value_902 = _Cell("Lt")
                                    _stmt_stack[-1].append(value_902)
                                    value_903 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_896, value_901, value_902)
                                    value_904 = value_903
                                    value_905 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_904,))
                                    _stmt_stack[-1].append(value_905)
                                    value_893 = value_905
                                value_906 = _roots.keep(value_893)
                            value_907 = _Cell(value_906)
                            _stmt_stack[-1].append(value_907)
                            value_908 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_907)
                            if value_908:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_909 = local_t2p_l2922_03dfb49f2b_1.get()
                                            local_t2p_l2991_8388de3926_909 = _roots.bind(_Cell(value_909))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_911 = "pendingMin"
                                            value_912 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_911,))
                                            local_t2p_l2992_3109e5909f_912 = _roots.bind(_Cell(value_912))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_914():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_915 = local_t2p_l2926_6ab9830b34_5.get()
                                                    local_t2p_l2993_e5cea47005_915 = value_915
                                                    _roots.scopes[-1].append(local_t2p_l2993_e5cea47005_915)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_917 = local_t2p_l2991_8388de3926_909.get()
                                                    _stmt_stack[-1].append(value_917)
                                                    value_918 = _Cell(value_917)
                                                    _stmt_stack[-1].append(value_918)
                                                    value_919 = local_t2p_l2992_3109e5909f_912.get()
                                                    _stmt_stack[-1].append(value_919)
                                                    value_920 = _Cell(value_919)
                                                    _stmt_stack[-1].append(value_920)
                                                    value_921 = local_t2p_l2993_e5cea47005_915
                                                    value_922 = _Cell(value_921)
                                                    _stmt_stack[-1].append(value_922)
                                                    value_923 = _Cell(True)
                                                    _stmt_stack[-1].append(value_923)
                                                    value_924 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_918, value_920, value_922, value_923)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_925 = local_t2p_l2993_e5cea47005_915
                                                value_926 = value_925
                                            return value_926
                                        value_927 = _roots.keep(value_914())
                                        value_928 = value_927
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_929 = local_t2p_l2922_03dfb49f2b_1.get()
                                    _stmt_stack[-1].append(value_929)
                                    value_930 = _Cell(value_929)
                                    _stmt_stack[-1].append(value_930)
                                    value_931 = _Cell("itemSizeCache")
                                    _stmt_stack[-1].append(value_931)
                                    value_932 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_930, value_931)
                                    _stmt_stack[-1].append(value_932)
                                    local_t2p_l2994_cd3209d387_932 = value_932
                                    _roots.scopes[-1].append(local_t2p_l2994_cd3209d387_932)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_934 = local_t2p_l2994_cd3209d387_932
                                    value_935 = _Cell(value_934)
                                    _stmt_stack[-1].append(value_935)
                                    value_936 = "set"
                                    value_937 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_936,))
                                    _stmt_stack[-1].append(value_937)
                                    value_938 = _Cell(value_937)
                                    _stmt_stack[-1].append(value_938)
                                    value_939 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_935, value_938)
                                    _stmt_stack[-1].append(value_939)
                                    local_t2p_l2995_862335a8ef_939 = value_939
                                    _roots.scopes[-1].append(local_t2p_l2995_862335a8ef_939)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_941 = local_t2p_l2994_cd3209d387_932
                                    value_942 = _Cell(value_941)
                                    _stmt_stack[-1].append(value_942)
                                    value_943 = local_t2p_l2995_862335a8ef_939
                                    value_944 = _Cell(value_943)
                                    _stmt_stack[-1].append(value_944)
                                    value_945 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_942, value_944)
                                    _stmt_stack[-1].append(value_945)
                                    local_t2p_l2996_476de69057_945 = value_945
                                    _roots.scopes[-1].append(local_t2p_l2996_476de69057_945)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_947 = local_t2p_l2996_476de69057_945
                                value_948 = _Cell(value_947)
                                _stmt_stack[-1].append(value_948)
                                value_949 = local_t2p_l2994_cd3209d387_932
                                value_950 = _Cell(value_949)
                                _stmt_stack[-1].append(value_950)
                                value_951 = local_t2p_l2995_862335a8ef_939
                                value_952 = _Cell(value_951)
                                _stmt_stack[-1].append(value_952)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_953 = local_t2p_l2932_cf62b6983c_36.get()
                                        _stmt_stack[-1].append(value_953)
                                        value_954 = _Cell(value_953)
                                        _stmt_stack[-1].append(value_954)
                                        value_955 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_954)
                                        _stmt_stack[-1].append(value_955)
                                        value_956 = _Cell(value_955)
                                        _stmt_stack[-1].append(value_956)
                                        value_957 = local_t2p_l2927_e8a0277a4c_6.get()
                                        _stmt_stack[-1].append(value_957)
                                        value_958 = _Cell(value_957)
                                        _stmt_stack[-1].append(value_958)
                                        value_959 = _roots.keep(_Vector([value_956, value_958], 2))
                                        local_t2p_l2997_9edd02748a_959 = _roots.bind(_Cell(value_959))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_961 = _roots.keep(local_t2p_l2997_9edd02748a_959)
                                    value_962 = value_961
                                value_963 = _Cell(value_962)
                                _stmt_stack[-1].append(value_963)
                                value_964 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_948, value_950, value_952, value_963)
                                _stmt_stack[-1].append(value_964)
                                value_965 = value_964
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_966 = local_t2p_l2922_03dfb49f2b_1.get()
                                    local_t2p_l2998_84fcc5a97f_966 = value_966
                                    _roots.scopes[-1].append(local_t2p_l2998_84fcc5a97f_966)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_968 = "itemSizeCacheVersion"
                                    value_969 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_968,))
                                    local_t2p_l2999_1add79faf1_969 = value_969
                                    _roots.scopes[-1].append(local_t2p_l2999_1add79faf1_969)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_971 = local_t2p_l2998_84fcc5a97f_966
                                    value_972 = _Cell(value_971)
                                    _stmt_stack[-1].append(value_972)
                                    value_973 = local_t2p_l2999_1add79faf1_969
                                    value_974 = _Cell(value_973)
                                    _stmt_stack[-1].append(value_974)
                                    value_975 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_972, value_974)
                                    _stmt_stack[-1].append(value_975)
                                    value_976 = _Cell(value_975)
                                    _stmt_stack[-1].append(value_976)
                                    value_977 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_976)
                                    _stmt_stack[-1].append(value_977)
                                    local_t2p_l3000_0369104f6f_977 = value_977
                                    _roots.scopes[-1].append(local_t2p_l3000_0369104f6f_977)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_979 = local_t2p_l3000_0369104f6f_977
                                    value_980 = _Cell(value_979)
                                    _stmt_stack[-1].append(value_980)
                                    value_981 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_981)
                                    value_982 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_980, value_981)
                                    _stmt_stack[-1].append(value_982)
                                    local_t2p_l3001_4271ffbde1_982 = value_982
                                    _roots.scopes[-1].append(local_t2p_l3001_4271ffbde1_982)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_984 = local_t2p_l2998_84fcc5a97f_966
                                    value_985 = _Cell(value_984)
                                    _stmt_stack[-1].append(value_985)
                                    value_986 = local_t2p_l2999_1add79faf1_969
                                    value_987 = _Cell(value_986)
                                    _stmt_stack[-1].append(value_987)
                                    value_988 = local_t2p_l3001_4271ffbde1_982
                                    value_989 = _Cell(value_988)
                                    _stmt_stack[-1].append(value_989)
                                    value_990 = _Cell(True)
                                    _stmt_stack[-1].append(value_990)
                                    value_991 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_985, value_987, value_989, value_990)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_992 = local_t2p_l3000_0369104f6f_977
                                value_993 = value_992
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_994 = local_t2p_l2962_c6d30f3e06_406.get()
                            _stmt_stack[-1].append(value_994)
                            value_995 = _Cell(value_994)
                            _stmt_stack[-1].append(value_995)
                            value_996 = False
                            value_997 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_996,))
                            _stmt_stack[-1].append(value_997)
                            value_998 = _Cell(value_997)
                            _stmt_stack[-1].append(value_998)
                            value_999 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_995, value_998)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1000 = local_t2p_l2957_432cc1fd51_386
                            value_1001 = _Cell(value_1000)
                            _stmt_stack[-1].append(value_1001)
                            value_1002 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1001)
                            _stmt_stack[-1].append(value_1002)
                            value_1003 = _Cell(value_1002)
                            _stmt_stack[-1].append(value_1003)
                            value_1004 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1003)
                            if value_1004:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_1005():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_1006 = local_t2p_l2922_03dfb49f2b_1.get()
                                                            local_t2p_l3002_91894a82a2_1006 = value_1006
                                                            _roots.scopes[-1].append(local_t2p_l3002_91894a82a2_1006)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_1008 = local_t2p_l3002_91894a82a2_1006
                                                            value_1009 = _Cell(value_1008)
                                                            _stmt_stack[-1].append(value_1009)
                                                            value_1010 = "applyScrollAdjustment"
                                                            value_1011 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1010,))
                                                            _stmt_stack[-1].append(value_1011)
                                                            value_1012 = _Cell(value_1011)
                                                            _stmt_stack[-1].append(value_1012)
                                                            value_1013 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1009, value_1012)
                                                            _stmt_stack[-1].append(value_1013)
                                                            local_t2p_l3003_bab5fb34ad_1013 = value_1013
                                                            _roots.scopes[-1].append(local_t2p_l3003_bab5fb34ad_1013)
                                                        with _roots.heap.statement_context:
                                                            value_1015 = local_t2p_l3002_91894a82a2_1006
                                                            value_1016 = _Cell(value_1015)
                                                            _stmt_stack[-1].append(value_1016)
                                                            value_1017 = local_t2p_l3003_bab5fb34ad_1013
                                                            value_1018 = _Cell(value_1017)
                                                            _stmt_stack[-1].append(value_1018)
                                                            value_1019 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1016, value_1018)
                                                            _stmt_stack[-1].append(value_1019)
                                                            local_t2p_l3004_fceeff3972_1019 = value_1019
                                                            _roots.scopes[-1].append(local_t2p_l3004_fceeff3972_1019)
                                                        value_1021 = local_t2p_l3004_fceeff3972_1019
                                                        value_1022 = _Cell(value_1021)
                                                        _stmt_stack[-1].append(value_1022)
                                                        value_1023 = local_t2p_l3002_91894a82a2_1006
                                                        value_1024 = _Cell(value_1023)
                                                        _stmt_stack[-1].append(value_1024)
                                                        value_1025 = local_t2p_l3003_bab5fb34ad_1013
                                                        value_1026 = _Cell(value_1025)
                                                        _stmt_stack[-1].append(value_1026)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1027 = local_t2p_l2922_03dfb49f2b_1.get()
                                                                        local_t2p_l3005_9c00d9758b_1027 = value_1027
                                                                        _roots.scopes[-1].append(local_t2p_l3005_9c00d9758b_1027)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_1029 = local_t2p_l3005_9c00d9758b_1027
                                                                        value_1030 = _Cell(value_1029)
                                                                        _stmt_stack[-1].append(value_1030)
                                                                        value_1031 = "getTotalSize"
                                                                        value_1032 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1031,))
                                                                        _stmt_stack[-1].append(value_1032)
                                                                        value_1033 = _Cell(value_1032)
                                                                        _stmt_stack[-1].append(value_1033)
                                                                        value_1034 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1030, value_1033)
                                                                        _stmt_stack[-1].append(value_1034)
                                                                        local_t2p_l3006_1fb9c51a75_1034 = value_1034
                                                                        _roots.scopes[-1].append(local_t2p_l3006_1fb9c51a75_1034)
                                                                    with _roots.heap.statement_context:
                                                                        value_1036 = local_t2p_l3005_9c00d9758b_1027
                                                                        value_1037 = _Cell(value_1036)
                                                                        _stmt_stack[-1].append(value_1037)
                                                                        value_1038 = local_t2p_l3006_1fb9c51a75_1034
                                                                        value_1039 = _Cell(value_1038)
                                                                        _stmt_stack[-1].append(value_1039)
                                                                        value_1040 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1037, value_1039)
                                                                        _stmt_stack[-1].append(value_1040)
                                                                        local_t2p_l3007_ea8d16d77c_1040 = value_1040
                                                                        _roots.scopes[-1].append(local_t2p_l3007_ea8d16d77c_1040)
                                                                    value_1042 = local_t2p_l3007_ea8d16d77c_1040
                                                                    value_1043 = _Cell(value_1042)
                                                                    _stmt_stack[-1].append(value_1043)
                                                                    value_1044 = local_t2p_l3005_9c00d9758b_1027
                                                                    value_1045 = _Cell(value_1044)
                                                                    _stmt_stack[-1].append(value_1045)
                                                                    value_1046 = local_t2p_l3006_1fb9c51a75_1034
                                                                    value_1047 = _Cell(value_1046)
                                                                    _stmt_stack[-1].append(value_1047)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_1048 = _Vector([], 0)
                                                                            local_t2p_l3008_50fe057c14_1048 = _roots.bind(_Cell(value_1048))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_1050 = _roots.keep(local_t2p_l3008_50fe057c14_1048)
                                                                        value_1051 = value_1050
                                                                    value_1052 = _Cell(value_1051)
                                                                    _stmt_stack[-1].append(value_1052)
                                                                    value_1053 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1043, value_1045, value_1047, value_1052)
                                                                    _stmt_stack[-1].append(value_1053)
                                                                    value_1054 = value_1053
                                                                value_1055 = _Cell(value_1054)
                                                                _stmt_stack[-1].append(value_1055)
                                                                value_1056 = local_t2p_l2958_1aef39de95_390.get()
                                                                _stmt_stack[-1].append(value_1056)
                                                                value_1057 = _Cell(value_1056)
                                                                _stmt_stack[-1].append(value_1057)
                                                                value_1058 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1057)
                                                                _stmt_stack[-1].append(value_1058)
                                                                value_1059 = _Cell(value_1058)
                                                                _stmt_stack[-1].append(value_1059)
                                                                value_1060 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_1055, value_1059)
                                                                _stmt_stack[-1].append(value_1060)
                                                                value_1061 = _Cell(value_1060)
                                                                _stmt_stack[-1].append(value_1061)
                                                                value_1062 = _roots.keep(_Vector([value_1061], 1))
                                                                local_t2p_l3009_cb549b8a5f_1062 = _roots.bind(_Cell(value_1062))
                                                            value_1064 = _roots.keep(local_t2p_l3009_cb549b8a5f_1062)
                                                            value_1065 = value_1064
                                                        value_1066 = _Cell(value_1065)
                                                        _stmt_stack[-1].append(value_1066)
                                                        value_1067 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1022, value_1024, value_1026, value_1066)
                                                        _stmt_stack[-1].append(value_1067)
                                                        value_1068 = value_1067
                                                    local_t2p_l3010_fc6055190d_1068 = value_1068
                                                    _roots.scopes[-1].append(local_t2p_l3010_fc6055190d_1068)
                                                _stmt_stack.append([])
                                                try:
                                                    value_1070 = local_t2p_l2962_c6d30f3e06_406.get()
                                                    _stmt_stack[-1].append(value_1070)
                                                    value_1071 = _Cell(value_1070)
                                                    _stmt_stack[-1].append(value_1071)
                                                    value_1072 = local_t2p_l3010_fc6055190d_1068
                                                    value_1073 = _Cell(value_1072)
                                                    _stmt_stack[-1].append(value_1073)
                                                    value_1074 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1071, value_1073)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1075 = local_t2p_l3010_fc6055190d_1068
                                                value_1076 = value_1075
                                            return value_1076
                                        value_1077 = _roots.keep(value_1005())
                                        value_1078 = value_1077
                            else:
                                with _roots.heap.statement_context:
                                    value_1079 = local_t2p_l2961_d12fe6e4bb_402
                                    value_1080 = _Cell(value_1079)
                                    _stmt_stack[-1].append(value_1080)
                                    value_1081 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1080)
                                    _stmt_stack[-1].append(value_1081)
                                    value_1082 = _Cell(value_1081)
                                    _stmt_stack[-1].append(value_1082)
                                    value_1083 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1082)
                                    if value_1083:
                                        def value_1084():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1085 = local_t2p_l2922_03dfb49f2b_1.get()
                                                                    local_t2p_l3011_99f9ac30b2_1085 = value_1085
                                                                    _roots.scopes[-1].append(local_t2p_l3011_99f9ac30b2_1085)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_1087 = local_t2p_l3011_99f9ac30b2_1085
                                                                    value_1088 = _Cell(value_1087)
                                                                    _stmt_stack[-1].append(value_1088)
                                                                    value_1089 = "applyScrollAdjustment"
                                                                    value_1090 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1089,))
                                                                    _stmt_stack[-1].append(value_1090)
                                                                    value_1091 = _Cell(value_1090)
                                                                    _stmt_stack[-1].append(value_1091)
                                                                    value_1092 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1088, value_1091)
                                                                    _stmt_stack[-1].append(value_1092)
                                                                    local_t2p_l3012_3c7a8a014d_1092 = value_1092
                                                                    _roots.scopes[-1].append(local_t2p_l3012_3c7a8a014d_1092)
                                                                with _roots.heap.statement_context:
                                                                    value_1094 = local_t2p_l3011_99f9ac30b2_1085
                                                                    value_1095 = _Cell(value_1094)
                                                                    _stmt_stack[-1].append(value_1095)
                                                                    value_1096 = local_t2p_l3012_3c7a8a014d_1092
                                                                    value_1097 = _Cell(value_1096)
                                                                    _stmt_stack[-1].append(value_1097)
                                                                    value_1098 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1095, value_1097)
                                                                    _stmt_stack[-1].append(value_1098)
                                                                    local_t2p_l3013_f9a436be0f_1098 = value_1098
                                                                    _roots.scopes[-1].append(local_t2p_l3013_f9a436be0f_1098)
                                                                value_1100 = local_t2p_l3013_f9a436be0f_1098
                                                                value_1101 = _Cell(value_1100)
                                                                _stmt_stack[-1].append(value_1101)
                                                                value_1102 = local_t2p_l3011_99f9ac30b2_1085
                                                                value_1103 = _Cell(value_1102)
                                                                _stmt_stack[-1].append(value_1103)
                                                                value_1104 = local_t2p_l3012_3c7a8a014d_1092
                                                                value_1105 = _Cell(value_1104)
                                                                _stmt_stack[-1].append(value_1105)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1106 = local_t2p_l2935_618f3a027c_48.get()
                                                                        _stmt_stack[-1].append(value_1106)
                                                                        value_1107 = _Cell(value_1106)
                                                                        _stmt_stack[-1].append(value_1107)
                                                                        value_1108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1107)
                                                                        _stmt_stack[-1].append(value_1108)
                                                                        value_1109 = _Cell(value_1108)
                                                                        _stmt_stack[-1].append(value_1109)
                                                                        value_1110 = _roots.keep(_Vector([value_1109], 1))
                                                                        local_t2p_l3014_68ab9c2383_1110 = _roots.bind(_Cell(value_1110))
                                                                    value_1112 = _roots.keep(local_t2p_l3014_68ab9c2383_1110)
                                                                    value_1113 = value_1112
                                                                value_1114 = _Cell(value_1113)
                                                                _stmt_stack[-1].append(value_1114)
                                                                value_1115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1101, value_1103, value_1105, value_1114)
                                                                _stmt_stack[-1].append(value_1115)
                                                                value_1116 = value_1115
                                                            local_t2p_l3015_81ef16eec8_1116 = value_1116
                                                            _roots.scopes[-1].append(local_t2p_l3015_81ef16eec8_1116)
                                                        with _roots.heap.statement_context:
                                                            value_1118 = local_t2p_l2962_c6d30f3e06_406.get()
                                                            _stmt_stack[-1].append(value_1118)
                                                            value_1119 = _Cell(value_1118)
                                                            _stmt_stack[-1].append(value_1119)
                                                            value_1120 = local_t2p_l3015_81ef16eec8_1116
                                                            value_1121 = _Cell(value_1120)
                                                            _stmt_stack[-1].append(value_1121)
                                                            value_1122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1119, value_1121)
                                                        value_1123 = local_t2p_l3015_81ef16eec8_1116
                                                        value_1124 = value_1123
                                                    value_1125 = _roots.keep(value_1124)
                                        value_1084()
                                    else:
                                        pass
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_1126 = local_t2p_l2922_03dfb49f2b_1.get()
                                    local_t2p_l3016_aaf11c3d60_1126 = value_1126
                                    _roots.scopes[-1].append(local_t2p_l3016_aaf11c3d60_1126)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1128 = local_t2p_l3016_aaf11c3d60_1126
                                    value_1129 = _Cell(value_1128)
                                    _stmt_stack[-1].append(value_1129)
                                    value_1130 = "notify"
                                    value_1131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1130,))
                                    _stmt_stack[-1].append(value_1131)
                                    value_1132 = _Cell(value_1131)
                                    _stmt_stack[-1].append(value_1132)
                                    value_1133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1129, value_1132)
                                    _stmt_stack[-1].append(value_1133)
                                    local_t2p_l3017_f952c3169c_1133 = value_1133
                                    _roots.scopes[-1].append(local_t2p_l3017_f952c3169c_1133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1135 = local_t2p_l3016_aaf11c3d60_1126
                                    value_1136 = _Cell(value_1135)
                                    _stmt_stack[-1].append(value_1136)
                                    value_1137 = local_t2p_l3017_f952c3169c_1133
                                    value_1138 = _Cell(value_1137)
                                    _stmt_stack[-1].append(value_1138)
                                    value_1139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1136, value_1138)
                                    _stmt_stack[-1].append(value_1139)
                                    local_t2p_l3018_a7e44a007d_1139 = value_1139
                                    _roots.scopes[-1].append(local_t2p_l3018_a7e44a007d_1139)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1141 = local_t2p_l3018_a7e44a007d_1139
                                value_1142 = _Cell(value_1141)
                                _stmt_stack[-1].append(value_1142)
                                value_1143 = local_t2p_l3016_aaf11c3d60_1126
                                value_1144 = _Cell(value_1143)
                                _stmt_stack[-1].append(value_1144)
                                value_1145 = local_t2p_l3017_f952c3169c_1133
                                value_1146 = _Cell(value_1145)
                                _stmt_stack[-1].append(value_1146)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1147 = local_t2p_l2962_c6d30f3e06_406.get()
                                        _stmt_stack[-1].append(value_1147)
                                        value_1148 = _Cell(value_1147)
                                        _stmt_stack[-1].append(value_1148)
                                        value_1149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1148)
                                        _stmt_stack[-1].append(value_1149)
                                        value_1150 = _Cell(value_1149)
                                        _stmt_stack[-1].append(value_1150)
                                        value_1151 = _roots.keep(_Vector([value_1150], 1))
                                        local_t2p_l3019_6d383f1730_1151 = _roots.bind(_Cell(value_1151))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1153 = _roots.keep(local_t2p_l3019_6d383f1730_1151)
                                    value_1154 = value_1153
                                value_1155 = _Cell(value_1154)
                                _stmt_stack[-1].append(value_1155)
                                value_1156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1142, value_1144, value_1146, value_1155)
                                _stmt_stack[-1].append(value_1156)
                                value_1157 = value_1156
                        except (_Return, _Thrown) as _stmt_error:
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
                value_1158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_1158)
                return value_1158
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff = False
def fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff(state, local_t2p_l3144_61af49c519_0, local_t2p_l3145_8fe8ab4370_1, local_t2p_l3146_dd96ffb509_2, local_t2p_l3147_4b245c88ca_3, local_t2p_l3148_6f6045b7e7_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff = True
    with state._heap.frame(state, (local_t2p_l3144_61af49c519_0, local_t2p_l3145_8fe8ab4370_1, local_t2p_l3146_dd96ffb509_2, local_t2p_l3147_4b245c88ca_3, local_t2p_l3148_6f6045b7e7_4,)) as _roots:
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
                        local_t2p_l3149_b822c2e052_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l3149_b822c2e052_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l3149_b822c2e052_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "max"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l3150_e6c8b2b259_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l3150_e6c8b2b259_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3149_b822c2e052_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l3150_e6c8b2b259_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l3151_dfbaa1d4ad_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l3151_dfbaa1d4ad_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l3151_dfbaa1d4ad_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l3149_b822c2e052_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l3150_e6c8b2b259_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l3145_8fe8ab4370_1.get()
                                    local_t2p_l3152_f7d00e373d_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l3152_f7d00e373d_29)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l3152_f7d00e373d_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "getTotalSize"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l3153_374439c096_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l3153_374439c096_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l3152_f7d00e373d_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l3153_374439c096_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l3154_7cdae9ef5a_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l3154_7cdae9ef5a_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l3154_7cdae9ef5a_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l3152_f7d00e373d_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l3153_374439c096_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = _Vector([], 0)
                                        local_t2p_l3155_6f830824e2_50 = _roots.bind(_Cell(value_50))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_52 = _roots.keep(local_t2p_l3155_6f830824e2_50)
                                    value_53 = value_52
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            with _roots.heap.scope_context:
                                try:
                                    value_58 = local_t2p_l3145_8fe8ab4370_1.get()
                                    local_t2p_l3156_e573643a58_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l3156_e573643a58_58)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l3156_e573643a58_58
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = "getSize"
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_61, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l3157_c341b06b76_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l3157_c341b06b76_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l3156_e573643a58_58
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l3157_c341b06b76_65
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_68, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l3158_8691571d4f_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l3158_8691571d4f_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = local_t2p_l3158_8691571d4f_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l3156_e573643a58_58
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l3157_c341b06b76_65
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    try:
                                        value_79 = _Vector([], 0)
                                        local_t2p_l3159_1899719eaf_79 = _roots.bind(_Cell(value_79))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_81 = _roots.keep(local_t2p_l3159_1899719eaf_79)
                                    value_82 = value_81
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_74, value_76, value_78, value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = value_84
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_57, value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = local_t2p_l3145_8fe8ab4370_1.get()
                                    local_t2p_l3160_2ef7bd4e38_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l3160_2ef7bd4e38_89)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l3160_2ef7bd4e38_89
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = "getScrollOffset"
                                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                                    _stmt_stack[-1].append(value_96)
                                    local_t2p_l3161_8ef69239fd_96 = value_96
                                    _roots.scopes[-1].append(local_t2p_l3161_8ef69239fd_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l3160_2ef7bd4e38_89
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l3161_8ef69239fd_96
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    local_t2p_l3162_cce26b36bb_102 = value_102
                                    _roots.scopes[-1].append(local_t2p_l3162_cce26b36bb_102)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_104 = local_t2p_l3162_cce26b36bb_102
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l3160_2ef7bd4e38_89
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l3161_8ef69239fd_96
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                with _roots.heap.scope_context:
                                    try:
                                        value_110 = _Vector([], 0)
                                        local_t2p_l3163_557b80c921_110 = _roots.bind(_Cell(value_110))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_112 = _roots.keep(local_t2p_l3163_557b80c921_110)
                                    value_113 = value_112
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = value_115
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_88, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = 0.0
                            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _roots.keep(_Vector([value_119, value_122], 2))
                            local_t2p_l3164_ac9d3cfd14_123 = _roots.bind(_Cell(value_123))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_125 = _roots.keep(local_t2p_l3164_ac9d3cfd14_123)
                        value_126 = value_125
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = value_128
                _roots.operands[0].append(value_129)
                return value_129
            except (_Return, _Thrown) as _stmt_error:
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
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_130)
                return value_130
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61(state, local_t2p_l3165_b1fa7984a6_0, local_t2p_l3166_51f7872747_1, local_t2p_l3167_bb8f56a009_2, local_t2p_l3168_2214c4ec3c_3, local_t2p_l3169_a3689205f2_4, local_t2p_l3170_ad4b4d301a_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61"
    with state._heap.frame(state, (local_t2p_l3165_b1fa7984a6_0, local_t2p_l3166_51f7872747_1, local_t2p_l3167_bb8f56a009_2, local_t2p_l3168_2214c4ec3c_3, local_t2p_l3169_a3689205f2_4, local_t2p_l3170_ad4b4d301a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3165_b1fa7984a6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3166_51f7872747_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3170_ad4b4d301a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3167_bb8f56a009_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3168_2214c4ec3c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5 = False
def fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5(state, local_t2p_l3352_6ac09cb387_0, local_t2p_l3353_2216a74225_1, local_t2p_l3354_ea9d3c9293_2, local_t2p_l3355_5d9054c667_3, local_t2p_l3356_34d34071fc_4, local_t2p_l3357_685f156751_5, local_t2p_l3358_55690b623f_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5 = True
    with state._heap.frame(state, (local_t2p_l3352_6ac09cb387_0, local_t2p_l3353_2216a74225_1, local_t2p_l3354_ea9d3c9293_2, local_t2p_l3355_5d9054c667_3, local_t2p_l3356_34d34071fc_4, local_t2p_l3357_685f156751_5, local_t2p_l3358_55690b623f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l3358_55690b623f_6.get()
                        local_t2p_l3359_d84bfcad38_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l3359_d84bfcad38_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l3359_d84bfcad38_8
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
                    if value_12:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l3360_c1c6c3d2ea_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l3360_c1c6c3d2ea_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = local_t2p_l3360_c1c6c3d2ea_14
                            value_17 = value_16
                        value_13 = value_17
                    else:
                        value_18 = local_t2p_l3359_d84bfcad38_8
                        value_13 = value_18
                    value_19 = _roots.keep(value_13)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l3361_8882c635ea_21 = value_21
                _roots.scopes[-1].append(local_t2p_l3361_8882c635ea_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_23 = local_t2p_l3361_8882c635ea_21
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("align")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l3362_08d795fbff_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l3362_08d795fbff_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l3362_08d795fbff_26
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_29)
                    value_30 = _storage._equal_e18b50ad06c684(value_28, value_29)
                    if value_30:
                        value_32 = "auto"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_31 = value_33
                    else:
                        value_34 = local_t2p_l3362_08d795fbff_26
                        value_31 = value_34
                    value_35 = _roots.keep(value_31)
                local_t2p_l3363_e13e180e3d_35 = value_35
                _roots.scopes[-1].append(local_t2p_l3363_e13e180e3d_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_37 = local_t2p_l3361_8882c635ea_21
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("behavior")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l3364_5f23bf9acb_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l3364_5f23bf9acb_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l3364_5f23bf9acb_40
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_43)
                    value_44 = _storage._equal_e18b50ad06c684(value_42, value_43)
                    if value_44:
                        value_46 = "auto"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        _stmt_stack[-1].append(value_47)
                        value_45 = value_47
                    else:
                        value_48 = local_t2p_l3364_5f23bf9acb_40
                        value_45 = value_48
                    value_49 = _roots.keep(value_45)
                local_t2p_l3365_7063b1b2c3_49 = value_49
                _roots.scopes[-1].append(local_t2p_l3365_7063b1b2c3_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = _Cell("offsetInfo")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l3366_581440afe5_53 = value_53
                _roots.scopes[-1].append(local_t2p_l3366_581440afe5_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = _Cell("offset")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(False)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l3367_be212fd8c5_57 = value_57
                _roots.scopes[-1].append(local_t2p_l3367_be212fd8c5_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = _Cell("align")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(False)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l3368_dc984f49db_61 = value_61
                _roots.scopes[-1].append(local_t2p_l3368_dc984f49db_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = _Cell("now")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(False)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                local_t2p_l3369_acfb73e2cc_65 = value_65
                _roots.scopes[-1].append(local_t2p_l3369_acfb73e2cc_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_67 = local_t2p_l3353_2216a74225_1.get()
                        local_t2p_l3370_96cb4c03b2_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l3370_96cb4c03b2_67)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_69 = "_iosDeferredAdjustment"
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                        local_t2p_l3371_166bbca1dc_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l3371_166bbca1dc_70)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_72 = 0.0
                            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_72,))
                            local_t2p_l3372_531656af22_73 = value_73
                            _roots.scopes[-1].append(local_t2p_l3372_531656af22_73)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_75 = local_t2p_l3370_96cb4c03b2_67
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l3371_166bbca1dc_70
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l3372_531656af22_73
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(True)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_76, value_78, value_80, value_81)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_83 = local_t2p_l3372_531656af22_73
                        value_84 = value_83
                    value_85 = _roots.keep(value_84)
            except (_Return, _Thrown) as _stmt_error:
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
                                    value_86 = _Cell("Math")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(True)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l3373_b24b03fb94_88 = value_88
                                    _roots.scopes[-1].append(local_t2p_l3373_b24b03fb94_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l3373_b24b03fb94_88
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = "max"
                                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_91, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    local_t2p_l3374_81d8bdd079_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l3374_81d8bdd079_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l3373_b24b03fb94_88
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l3374_81d8bdd079_95
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_98, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l3375_6890180c13_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l3375_6890180c13_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_103 = local_t2p_l3375_6890180c13_101
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = local_t2p_l3373_b24b03fb94_88
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l3374_81d8bdd079_95
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_109 = 0.0
                                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_109,))
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        def value_112():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_113 = _Cell("Math")
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell(True)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_113, value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    local_t2p_l3376_4739abbcce_115 = value_115
                                                    _roots.scopes[-1].append(local_t2p_l3376_4739abbcce_115)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_117 = local_t2p_l3376_4739abbcce_115
                                                    value_118 = _Cell(value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = "min"
                                                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_118, value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    local_t2p_l3377_341d354dee_122 = value_122
                                                    _roots.scopes[-1].append(local_t2p_l3377_341d354dee_122)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_124 = local_t2p_l3376_4739abbcce_115
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = local_t2p_l3377_341d354dee_122
                                                    value_127 = _Cell(value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_125, value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    local_t2p_l3378_58aed99cc7_128 = value_128
                                                    _roots.scopes[-1].append(local_t2p_l3378_58aed99cc7_128)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_130 = local_t2p_l3378_58aed99cc7_128
                                                value_131 = _Cell(value_130)
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = local_t2p_l3376_4739abbcce_115
                                                value_133 = _Cell(value_132)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = local_t2p_l3377_341d354dee_122
                                                value_135 = _Cell(value_134)
                                                _stmt_stack[-1].append(value_135)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_136 = local_t2p_l3357_685f156751_5.get()
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell(value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = local_t2p_l3353_2216a74225_1.get()
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = _Cell(value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell("options")
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell("count")
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_142, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = 1.0
                                                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_146,))
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_145, value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = _Cell(value_149)
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = _roots.keep(_Vector([value_137, value_150], 2))
                                                        local_t2p_l3379_48cb190f7e_151 = _roots.bind(_Cell(value_151))
                                                    value_153 = _roots.keep(local_t2p_l3379_48cb190f7e_151)
                                                    value_154 = value_153
                                                value_155 = _Cell(value_154)
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_131, value_133, value_135, value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = value_156
                                            return value_157
                                        value_158 = _roots.keep(value_112())
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _roots.keep(_Vector([value_111, value_159], 2))
                                        local_t2p_l3380_1cb33f4ac3_160 = _roots.bind(_Cell(value_160))
                                    value_162 = _roots.keep(local_t2p_l3380_1cb33f4ac3_160)
                                    value_163 = value_162
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_104, value_106, value_108, value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = value_165
                            local_t2p_l3381_f96a8287c5_166 = value_166
                            _roots.scopes[-1].append(local_t2p_l3381_f96a8287c5_166)
                        try:
                            value_168 = local_t2p_l3381_f96a8287c5_166
                            local_t2p_l3357_685f156751_5.value = value_168
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_169 = local_t2p_l3381_f96a8287c5_166
                        value_170 = value_169
                    value_171 = _roots.keep(value_170)
            _stmt_stack.append([])
            try:
                value_172 = local_t2p_l3366_581440afe5_53
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                with _roots.heap.scope_context:
                    try:
                        value_174 = local_t2p_l3353_2216a74225_1.get()
                        local_t2p_l3382_7dea389c6c_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l3382_7dea389c6c_174)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l3382_7dea389c6c_174
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = "getOffsetForIndex"
                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_177, value_180)
                        _stmt_stack[-1].append(value_181)
                        local_t2p_l3383_f5da89935e_181 = value_181
                        _roots.scopes[-1].append(local_t2p_l3383_f5da89935e_181)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l3382_7dea389c6c_174
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l3383_f5da89935e_181
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_184, value_186)
                        _stmt_stack[-1].append(value_187)
                        local_t2p_l3384_6e52bfec22_187 = value_187
                        _roots.scopes[-1].append(local_t2p_l3384_6e52bfec22_187)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = local_t2p_l3384_6e52bfec22_187
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = local_t2p_l3382_7dea389c6c_174
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = local_t2p_l3383_f5da89935e_181
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    with _roots.heap.scope_context:
                        try:
                            value_195 = local_t2p_l3357_685f156751_5.get()
                            value_196 = _Cell(value_195)
                            value_197 = local_t2p_l3363_e13e180e3d_35
                            value_198 = _Cell(value_197)
                            value_199 = _Vector([value_196, value_198], 2)
                            local_t2p_l3385_0b80a254b6_199 = _roots.bind(_Cell(value_199))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_201 = _roots.keep(local_t2p_l3385_0b80a254b6_199)
                        value_202 = value_201
                    value_203 = _Cell(value_202)
                    _stmt_stack[-1].append(value_203)
                    value_204 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_190, value_192, value_194, value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = value_204
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_173, value_206)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l3366_581440afe5_53
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_211)
                value_213 = not (value_212)
                value_214 = value_213
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_214,))
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_216)
                if value_217:
                    _stmt_stack.append([])
                    try:
                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_218)
                        raise _Return(value_218)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_219 = local_t2p_l3366_581440afe5_53
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_222)
                _stmt_stack[-1].append(value_223)
                local_t2p_l3386_3f66ed46ab_223 = _roots.bind(_Cell(value_223))
            except (_Return, _Thrown) as _stmt_error:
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
                value_225 = local_t2p_l3367_be212fd8c5_57
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l3387_ae16cd964f_226 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_228 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_230 = local_t2p_l3386_3f66ed46ab_223.get()
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_231, value_232)
                                    _stmt_stack[-1].append(value_233)
                                    local_t2p_l3387_ae16cd964f_226.value = value_233
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_229:
                                if value_229.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l3388_65cb7297a8_233 = _roots.bind(_Cell(value_229.value))
                                        with _roots.heap.statement_context:
                                            value_235 = None
                                            try:
                                                try:
                                                    def value_237():
                                                        with _roots.heap.statement_context:
                                                            value_238 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_240 = local_t2p_l3386_3f66ed46ab_223.get()
                                                                        _stmt_stack[-1].append(value_240)
                                                                        value_241 = _Cell(value_240)
                                                                        _stmt_stack[-1].append(value_241)
                                                                        value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_241)
                                                                except _Thrown as value_239:
                                                                    if value_239.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l3389_fb5bc52b41_242 = _roots.bind(_Cell(value_239.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_239:
                                                                value_238 = value_239
                                                            if not isinstance(value_238, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_238):
                                                                        pass
                                                                except BaseException as value_239:
                                                                    value_238 = value_239
                                                            if value_238 is not None:
                                                                raise value_238
                                                    value_237()
                                                except _Thrown as value_236:
                                                    if value_236.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l3390_22cc3b2b6c_243 = _roots.bind(_Cell(value_236.value))
                                                    else:
                                                        raise
                                            except BaseException as value_236:
                                                value_235 = value_236
                                            if not isinstance(value_235, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_235):
                                                        pass
                                                except BaseException as value_236:
                                                    value_235 = value_236
                                            if value_235 is not None:
                                                raise value_235
                                        _stmt_stack.append([])
                                        try:
                                            value_245 = local_t2p_l3388_65cb7297a8_233.get()
                                            _stmt_stack[-1].append(value_245)
                                            raise _Thrown("_exception_e18b50ad06c684", value_245, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_229:
                            value_228 = value_229
                        if not isinstance(value_228, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_228):
                                    pass
                            except BaseException as value_229:
                                value_228 = value_229
                        if value_228 is not None:
                            raise value_228
                    value_246 = local_t2p_l3387_ae16cd964f_226.get()
                    _stmt_stack[-1].append(value_246)
                    value_247 = value_246
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_248)
            with _roots.heap.statement_context:
                value_250 = local_t2p_l3368_dc984f49db_61
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l3391_4244a32e07_251 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_253 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_255 = local_t2p_l3386_3f66ed46ab_223.get()
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_256, value_257)
                                    _stmt_stack[-1].append(value_258)
                                    local_t2p_l3391_4244a32e07_251.value = value_258
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_254:
                                if value_254.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l3392_6f6c32a0a2_258 = _roots.bind(_Cell(value_254.value))
                                        with _roots.heap.statement_context:
                                            value_260 = None
                                            try:
                                                try:
                                                    def value_262():
                                                        with _roots.heap.statement_context:
                                                            value_263 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_265 = local_t2p_l3386_3f66ed46ab_223.get()
                                                                        _stmt_stack[-1].append(value_265)
                                                                        value_266 = _Cell(value_265)
                                                                        _stmt_stack[-1].append(value_266)
                                                                        value_267 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_266)
                                                                except _Thrown as value_264:
                                                                    if value_264.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l3393_5dce145151_267 = _roots.bind(_Cell(value_264.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_264:
                                                                value_263 = value_264
                                                            if not isinstance(value_263, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_263):
                                                                        pass
                                                                except BaseException as value_264:
                                                                    value_263 = value_264
                                                            if value_263 is not None:
                                                                raise value_263
                                                    value_262()
                                                except _Thrown as value_261:
                                                    if value_261.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l3394_baffc59724_268 = _roots.bind(_Cell(value_261.value))
                                                    else:
                                                        raise
                                            except BaseException as value_261:
                                                value_260 = value_261
                                            if not isinstance(value_260, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_260):
                                                        pass
                                                except BaseException as value_261:
                                                    value_260 = value_261
                                            if value_260 is not None:
                                                raise value_260
                                        _stmt_stack.append([])
                                        try:
                                            value_270 = local_t2p_l3392_6f6c32a0a2_258.get()
                                            _stmt_stack[-1].append(value_270)
                                            raise _Thrown("_exception_e18b50ad06c684", value_270, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_254:
                            value_253 = value_254
                        if not isinstance(value_253, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_253):
                                    pass
                            except BaseException as value_254:
                                value_253 = value_254
                        if value_253 is not None:
                            raise value_253
                    value_271 = local_t2p_l3391_4244a32e07_251.get()
                    _stmt_stack[-1].append(value_271)
                    value_272 = value_271
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_251, value_273)
            _stmt_stack.append([])
            try:
                value_275 = local_t2p_l3386_3f66ed46ab_223.get()
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(2.0)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_276, value_277)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_279 = local_t2p_l3369_acfb73e2cc_65
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                with _roots.heap.scope_context:
                    try:
                        value_281 = local_t2p_l3353_2216a74225_1.get()
                        local_t2p_l3395_8038c18e66_281 = value_281
                        _roots.scopes[-1].append(local_t2p_l3395_8038c18e66_281)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_283 = local_t2p_l3395_8038c18e66_281
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = "now"
                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_284, value_287)
                        _stmt_stack[-1].append(value_288)
                        local_t2p_l3396_14d7c2dad8_288 = value_288
                        _roots.scopes[-1].append(local_t2p_l3396_14d7c2dad8_288)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_290 = local_t2p_l3395_8038c18e66_281
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = local_t2p_l3396_14d7c2dad8_288
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_291, value_293)
                        _stmt_stack[-1].append(value_294)
                        local_t2p_l3397_1473bcac19_294 = value_294
                        _roots.scopes[-1].append(local_t2p_l3397_1473bcac19_294)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_296 = local_t2p_l3397_1473bcac19_294
                    value_297 = _Cell(value_296)
                    _stmt_stack[-1].append(value_297)
                    value_298 = local_t2p_l3395_8038c18e66_281
                    value_299 = _Cell(value_298)
                    _stmt_stack[-1].append(value_299)
                    value_300 = local_t2p_l3396_14d7c2dad8_288
                    value_301 = _Cell(value_300)
                    _stmt_stack[-1].append(value_301)
                    with _roots.heap.scope_context:
                        try:
                            value_302 = _Vector([], 0)
                            local_t2p_l3398_792d8bd1de_302 = _roots.bind(_Cell(value_302))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_304 = _roots.keep(local_t2p_l3398_792d8bd1de_302)
                        value_305 = value_304
                    value_306 = _Cell(value_305)
                    _stmt_stack[-1].append(value_306)
                    value_307 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_297, value_299, value_301, value_306)
                    _stmt_stack[-1].append(value_307)
                    value_308 = value_307
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_280, value_309)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_311 = local_t2p_l3353_2216a74225_1.get()
                        local_t2p_l3399_1233cb1172_311 = value_311
                        _roots.scopes[-1].append(local_t2p_l3399_1233cb1172_311)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_313 = "scrollState"
                        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                        local_t2p_l3400_32e76cf25c_314 = value_314
                        _roots.scopes[-1].append(local_t2p_l3400_32e76cf25c_314)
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
                                    value_316 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_316)
                                    local_t2p_l3401_8f31919b13_316 = value_316
                                    _roots.scopes[-1].append(local_t2p_l3401_8f31919b13_316)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_318 = local_t2p_l3401_8f31919b13_316
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = _Cell("index")
                                    _stmt_stack[-1].append(value_320)
                                    value_321 = local_t2p_l3357_685f156751_5.get()
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = _Cell(value_321)
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_319, value_320, value_322)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_324 = local_t2p_l3401_8f31919b13_316
                                    value_325 = _Cell(value_324)
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell("align")
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = local_t2p_l3368_dc984f49db_61
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_325, value_326, value_330)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_332 = local_t2p_l3401_8f31919b13_316
                                    value_333 = _Cell(value_332)
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = local_t2p_l3365_7063b1b2c3_49
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_333, value_334, value_336)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_338 = local_t2p_l3401_8f31919b13_316
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell("startedAt")
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = local_t2p_l3369_acfb73e2cc_65
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_339, value_340, value_344)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_346 = local_t2p_l3401_8f31919b13_316
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = _Cell("lastTargetOffset")
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = local_t2p_l3367_be212fd8c5_57
                                    value_350 = _Cell(value_349)
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = _Cell(value_351)
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_347, value_348, value_352)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_354 = local_t2p_l3401_8f31919b13_316
                                    value_355 = _Cell(value_354)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = _Cell("stableFrames")
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = 0.0
                                    value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_357,))
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = _Cell(value_358)
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_355, value_356, value_359)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_361 = local_t2p_l3401_8f31919b13_316
                                value_362 = value_361
                            local_t2p_l3402_2ace61ff1a_362 = value_362
                            _roots.scopes[-1].append(local_t2p_l3402_2ace61ff1a_362)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_364 = local_t2p_l3399_1233cb1172_311
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = local_t2p_l3400_32e76cf25c_314
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = local_t2p_l3402_2ace61ff1a_362
                            value_369 = _Cell(value_368)
                            _stmt_stack[-1].append(value_369)
                            value_370 = _Cell(True)
                            _stmt_stack[-1].append(value_370)
                            value_371 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_365, value_367, value_369, value_370)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_372 = local_t2p_l3402_2ace61ff1a_362
                        value_373 = value_372
                    value_374 = _roots.keep(value_373)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_375 = local_t2p_l3353_2216a74225_1.get()
                        local_t2p_l3403_788eb3bf76_375 = value_375
                        _roots.scopes[-1].append(local_t2p_l3403_788eb3bf76_375)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_377 = local_t2p_l3403_788eb3bf76_375
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = "_scrollToOffset"
                        value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_379,))
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell(value_380)
                        _stmt_stack[-1].append(value_381)
                        value_382 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_378, value_381)
                        _stmt_stack[-1].append(value_382)
                        local_t2p_l3404_2dad1aeb62_382 = value_382
                        _roots.scopes[-1].append(local_t2p_l3404_2dad1aeb62_382)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_384 = local_t2p_l3403_788eb3bf76_375
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = local_t2p_l3404_2dad1aeb62_382
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_385, value_387)
                        _stmt_stack[-1].append(value_388)
                        local_t2p_l3405_f997643c6c_388 = value_388
                        _roots.scopes[-1].append(local_t2p_l3405_f997643c6c_388)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_390 = local_t2p_l3405_f997643c6c_388
                    value_391 = _Cell(value_390)
                    _stmt_stack[-1].append(value_391)
                    value_392 = local_t2p_l3403_788eb3bf76_375
                    value_393 = _Cell(value_392)
                    _stmt_stack[-1].append(value_393)
                    value_394 = local_t2p_l3404_2dad1aeb62_382
                    value_395 = _Cell(value_394)
                    _stmt_stack[-1].append(value_395)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_396 = local_t2p_l3367_be212fd8c5_57
                            value_397 = _Cell(value_396)
                            _stmt_stack[-1].append(value_397)
                            value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_397)
                            _stmt_stack[-1].append(value_398)
                            value_399 = _Cell(value_398)
                            _stmt_stack[-1].append(value_399)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_400 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_400)
                                    local_t2p_l3406_c12c44ca88_400 = value_400
                                    _roots.scopes[-1].append(local_t2p_l3406_c12c44ca88_400)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_402 = local_t2p_l3406_c12c44ca88_400
                                    value_403 = _Cell(value_402)
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell("adjustments")
                                    _stmt_stack[-1].append(value_404)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_405 = 0.0
                                            value_406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_405,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_407)
                                        value_408 = value_407
                                    value_409 = _Cell(value_408)
                                    _stmt_stack[-1].append(value_409)
                                    value_410 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_403, value_404, value_409)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_411 = local_t2p_l3406_c12c44ca88_400
                                    value_412 = _Cell(value_411)
                                    _stmt_stack[-1].append(value_412)
                                    value_413 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = local_t2p_l3365_7063b1b2c3_49
                                    value_415 = _Cell(value_414)
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_412, value_413, value_415)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_417 = local_t2p_l3406_c12c44ca88_400
                                value_418 = value_417
                            value_419 = _Cell(value_418)
                            _stmt_stack[-1].append(value_419)
                            value_420 = _roots.keep(_Vector([value_399, value_419], 2))
                            local_t2p_l3407_f5d51500ec_420 = _roots.bind(_Cell(value_420))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_422 = _roots.keep(local_t2p_l3407_f5d51500ec_420)
                        value_423 = value_422
                    value_424 = _Cell(value_423)
                    _stmt_stack[-1].append(value_424)
                    value_425 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_391, value_393, value_395, value_424)
                    _stmt_stack[-1].append(value_425)
                    value_426 = value_425
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_427 = local_t2p_l3353_2216a74225_1.get()
                        local_t2p_l3408_40c663f92a_427 = value_427
                        _roots.scopes[-1].append(local_t2p_l3408_40c663f92a_427)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_429 = local_t2p_l3408_40c663f92a_427
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = "scheduleScrollReconcile"
                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_430, value_433)
                        _stmt_stack[-1].append(value_434)
                        local_t2p_l3409_a6a836600f_434 = value_434
                        _roots.scopes[-1].append(local_t2p_l3409_a6a836600f_434)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_436 = local_t2p_l3408_40c663f92a_427
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = local_t2p_l3409_a6a836600f_434
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_437, value_439)
                        _stmt_stack[-1].append(value_440)
                        local_t2p_l3410_43978669da_440 = value_440
                        _roots.scopes[-1].append(local_t2p_l3410_43978669da_440)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_442 = local_t2p_l3410_43978669da_440
                    value_443 = _Cell(value_442)
                    _stmt_stack[-1].append(value_443)
                    value_444 = local_t2p_l3408_40c663f92a_427
                    value_445 = _Cell(value_444)
                    _stmt_stack[-1].append(value_445)
                    value_446 = local_t2p_l3409_a6a836600f_434
                    value_447 = _Cell(value_446)
                    _stmt_stack[-1].append(value_447)
                    with _roots.heap.scope_context:
                        try:
                            value_448 = _Vector([], 0)
                            local_t2p_l3411_f8a4dfd30d_448 = _roots.bind(_Cell(value_448))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_450 = _roots.keep(local_t2p_l3411_f8a4dfd30d_448)
                        value_451 = value_450
                    value_452 = _Cell(value_451)
                    _stmt_stack[-1].append(value_452)
                    value_453 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_443, value_445, value_447, value_452)
                    _stmt_stack[-1].append(value_453)
                    value_454 = value_453
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_455)
                raise _Return(value_455)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15 = False
def fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15(state, local_t2p_l3626_9d2a422864_0, local_t2p_l3627_c185ecb962_1, local_t2p_l3628_5ae8be89c7_2, local_t2p_l3629_ce6487c007_3, local_t2p_l3630_e3c8b6b895_4, local_t2p_l3631_2d6d5712d1_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15, unit_b7330de0a65b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15 = True
    with state._heap.frame(state, (local_t2p_l3626_9d2a422864_0, local_t2p_l3627_c185ecb962_1, local_t2p_l3628_5ae8be89c7_2, local_t2p_l3629_ce6487c007_3, local_t2p_l3630_e3c8b6b895_4, local_t2p_l3631_2d6d5712d1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3626_9d2a422864_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3627_c185ecb962_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3631_2d6d5712d1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3628_5ae8be89c7_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3629_ce6487c007_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3631_2d6d5712d1_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3631_2d6d5712d1_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_27900____c3d3006b63(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc = False
def fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc(state, local_t2p_l3980_581f2bddc1_0, local_t2p_l3981_f7533ad76f_1, local_t2p_l3982_61b35f3fc7_2, local_t2p_l3983_71d9c1128d_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc = True
    with state._heap.frame(state, (local_t2p_l3980_581f2bddc1_0, local_t2p_l3981_f7533ad76f_1, local_t2p_l3982_61b35f3fc7_2, local_t2p_l3983_71d9c1128d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3980_581f2bddc1_0.get()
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a = False
def fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a(state, local_t2p_l4025_1d416618bb_0, local_t2p_l4026_e2bfe6575d_1, local_t2p_l4027_06e90fddc7_2, local_t2p_l4028_2bf7fb68eb_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a = True
    with state._heap.frame(state, (local_t2p_l4025_1d416618bb_0, local_t2p_l4026_e2bfe6575d_1, local_t2p_l4027_06e90fddc7_2, local_t2p_l4028_2bf7fb68eb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4025_1d416618bb_0.get()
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620 = False
def fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620(state, local_t2p_l4056_12623a10cc_0, local_t2p_l4057_35ee98e49d_1, local_t2p_l4058_cfe44d823d_2, local_t2p_l4059_9db3ad12ef_3, local_t2p_l4060_46f81bb8cd_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620, unit_010ddc700f9b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620 = True
    with state._heap.frame(state, (local_t2p_l4056_12623a10cc_0, local_t2p_l4057_35ee98e49d_1, local_t2p_l4058_cfe44d823d_2, local_t2p_l4059_9db3ad12ef_3, local_t2p_l4060_46f81bb8cd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4056_12623a10cc_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4060_46f81bb8cd_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4057_35ee98e49d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4058_cfe44d823d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf = False
def fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf(state, local_t2p_l4070_40d2ace36c_0, local_t2p_l4071_2377af97a7_1, local_t2p_l4072_bce473fbbd_2, local_t2p_l4073_a82ea8eb1b_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf = True
    with state._heap.frame(state, (local_t2p_l4070_40d2ace36c_0, local_t2p_l4071_2377af97a7_1, local_t2p_l4072_bce473fbbd_2, local_t2p_l4073_a82ea8eb1b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4070_40d2ace36c_0.get()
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
