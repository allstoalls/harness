# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae = False
def fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae"
    global _linked_fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, _leaf_result))

_linked_fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f = False
def fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f"
    global _linked_fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l7_cf2c831fd4_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_6, value_8)
                        value_10 = value_9
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l8_73d7c64049_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l8_73d7c64049_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = local_t2p_l8_73d7c64049_11
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                    if value_15:
                        value_17 = local_t2p_l8_73d7c64049_11
                        value_16 = value_17
                    else:
                        value_18 = local_t2p_l7_cf2c831fd4_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("undefined")
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(True)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_19, value_23)
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_16 = value_26
                    value_27 = _roots.keep(value_16)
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
            try:
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_28)
                return value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b = False
def fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b"
    global _linked_fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("vendor_cosmokit_src_misc_ts:1212")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("isNullable")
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
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l12_ce5cecb714_3.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l13_7c5e0b83ce_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l13_7c5e0b83ce_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("isNullable")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                value_30 = not (value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59 = False
def fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59"
    global _linked_fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59 = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l17_abcbcd630c_3.get()
                        local_t2p_l18_8601e4b9fd_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_7 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_7:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_8 = local_t2p_l18_8601e4b9fd_5.get()
                                    _stmt_stack[-1].append(value_8)
                                    value_9 = _Cell(value_8)
                                    _stmt_stack[-1].append(value_9)
                                    value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                                    if value_10:
                                        def value_11():
                                            _stmt_stack.append([])
                                            try:
                                                value_12 = local_t2p_l17_abcbcd630c_3.get()
                                                _stmt_stack[-1].append(value_12)
                                                value_13 = _Cell(value_12)
                                                _stmt_stack[-1].append(value_13)
                                                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_13)
                                                value_15 = value_14
                                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                                                _stmt_stack[-1].append(value_16)
                                                value_17 = _Cell(value_16)
                                                _stmt_stack[-1].append(value_17)
                                                value_18 = "object"
                                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                                                _stmt_stack[-1].append(value_19)
                                                value_20 = _Cell(value_19)
                                                _stmt_stack[-1].append(value_20)
                                                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_17, value_20)
                                                value_22 = value_21
                                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                                                _stmt_stack[-1].append(value_23)
                                                local_t2p_l18_8601e4b9fd_5.value = value_23
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_11()
                                    else:
                                        def value_24():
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
                                        value_24()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_25 = local_t2p_l18_8601e4b9fd_5.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                                    if value_27:
                                        def value_28():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_29 = _Cell("Array")
                                                        _stmt_stack[-1].append(value_29)
                                                        value_30 = _Cell(True)
                                                        _stmt_stack[-1].append(value_30)
                                                        value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_29, value_30)
                                                        _stmt_stack[-1].append(value_31)
                                                        local_t2p_l19_4c1a73dcb3_31 = value_31
                                                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_31)
                                                    with _roots.heap.statement_context:
                                                        value_33 = local_t2p_l19_4c1a73dcb3_31
                                                        value_34 = _Cell(value_33)
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = "isArray"
                                                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l20_414de710bd_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l20_414de710bd_38)
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l19_4c1a73dcb3_31
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = local_t2p_l20_414de710bd_38
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                                                        _stmt_stack[-1].append(value_44)
                                                        local_t2p_l21_5df930dc86_44 = value_44
                                                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_44)
                                                    value_46 = local_t2p_l21_5df930dc86_44
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = local_t2p_l19_4c1a73dcb3_31
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = local_t2p_l20_414de710bd_38
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_52 = local_t2p_l17_abcbcd630c_3.get()
                                                            value_53 = _Cell(value_52)
                                                            value_54 = _Vector([value_53], 1)
                                                            local_t2p_l22_ac72df1520_54 = _roots.bind(_Cell(value_54))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_56 = _roots.keep(local_t2p_l22_ac72df1520_54)
                                                        value_57 = value_56
                                                    value_58 = _Cell(value_57)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = value_59
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                                                value_63 = not (value_62)
                                                value_64 = value_63
                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                                                _stmt_stack[-1].append(value_65)
                                                local_t2p_l18_8601e4b9fd_5.value = value_65
                                        value_28()
                                    else:
                                        def value_66():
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
                                        value_66()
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
                    value_67 = local_t2p_l18_8601e4b9fd_5.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = value_67
                _roots.operands[0].append(value_68)
                return value_68
            try:
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_69)
                return value_69
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1 = False
def fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, local_t2p_l27_bbe1d21ecf_4):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1"
    global _linked_fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, local_t2p_l27_bbe1d21ecf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l28_fa5f01525c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l28_fa5f01525c_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "fromEntries"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l29_4c5d1997b2_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l28_fa5f01525c_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l29_4c5d1997b2_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l30_f4b3324412_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l30_f4b3324412_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l30_f4b3324412_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l28_fa5f01525c_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l29_4c5d1997b2_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_29 = _Cell("Object")
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = _Cell(True)
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_29, value_30)
                                            _stmt_stack[-1].append(value_31)
                                            local_t2p_l31_c45a39a612_31 = value_31
                                            _roots.scopes[-1].append(local_t2p_l31_c45a39a612_31)
                                        with _roots.heap.statement_context:
                                            value_33 = local_t2p_l31_c45a39a612_31
                                            value_34 = _Cell(value_33)
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = "entries"
                                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = _Cell(value_36)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                                            _stmt_stack[-1].append(value_38)
                                            local_t2p_l32_adacdc6612_38 = value_38
                                            _roots.scopes[-1].append(local_t2p_l32_adacdc6612_38)
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l31_c45a39a612_31
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = local_t2p_l32_adacdc6612_38
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                                            _stmt_stack[-1].append(value_44)
                                            local_t2p_l33_2273933e52_44 = value_44
                                            _roots.scopes[-1].append(local_t2p_l33_2273933e52_44)
                                        value_46 = local_t2p_l33_2273933e52_44
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l31_c45a39a612_31
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = local_t2p_l32_adacdc6612_38
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        def value_52():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_53 = local_t2p_l26_3953cfda15_3.get()
                                                    value_54 = _Cell(value_53)
                                                    value_55 = _Vector([value_54], 1)
                                                    local_t2p_l34_ff37ecc8ca_55 = _roots.bind(_Cell(value_55))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_57 = _roots.keep(local_t2p_l34_ff37ecc8ca_55)
                                                value_58 = value_57
                                            return value_58
                                        value_59 = _roots.keep(value_52())
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = value_61
                                    local_t2p_l35_b2aa569bbd_62 = value_62
                                    _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_62)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l35_b2aa569bbd_62
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = "filter"
                                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    local_t2p_l36_817f2a98e4_69 = value_69
                                    _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_69)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l35_b2aa569bbd_62
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l36_817f2a98e4_69
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_72, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    local_t2p_l37_91a9f6584d_75 = value_75
                                    _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_75)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_77 = local_t2p_l37_91a9f6584d_75
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l35_b2aa569bbd_62
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l36_817f2a98e4_69
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_83 = _Cell("")
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _Cell("")
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _Cell(False)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(True)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l27_bbe1d21ecf_4.get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        def value_90(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_91 = capture0.get()
                                                value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                                                value_93 = _Cell(value_92)
                                                return value_90(value_93)
                                            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400), (state, capture0,))
                                        value_94 = _roots.keep(value_90(value_89))
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_83, value_84, value_85, value_86, value_87, value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _roots.keep(_Vector([value_97], 1))
                                        local_t2p_l38_1ba6fabe56_98 = _roots.bind(_Cell(value_98))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_100 = _roots.keep(local_t2p_l38_1ba6fabe56_98)
                                    value_101 = value_100
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_78, value_80, value_82, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = value_103
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _roots.keep(_Vector([value_105], 1))
                            local_t2p_l39_f5e4bdac94_106 = _roots.bind(_Cell(value_106))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_108 = _roots.keep(local_t2p_l39_f5e4bdac94_106)
                        value_109 = value_108
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = value_111
                _roots.operands[0].append(value_112)
                return value_112
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_113)
                return value_113
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91 = False
def fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, local_t2p_l43_afdf41e8b9_3, local_t2p_l44_98e87f3811_4):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91"
    global _linked_fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91 = True
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, local_t2p_l43_afdf41e8b9_3, local_t2p_l44_98e87f3811_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l45_43479e4ff3_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l45_43479e4ff3_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "fromEntries"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l46_1d7e83e9bb_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l45_43479e4ff3_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l46_1d7e83e9bb_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l47_e24738c294_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l47_e24738c294_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l45_43479e4ff3_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l46_1d7e83e9bb_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_29 = _Cell("Object")
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = _Cell(True)
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_29, value_30)
                                            _stmt_stack[-1].append(value_31)
                                            local_t2p_l48_6e13c3f6c3_31 = value_31
                                            _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_31)
                                        with _roots.heap.statement_context:
                                            value_33 = local_t2p_l48_6e13c3f6c3_31
                                            value_34 = _Cell(value_33)
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = "entries"
                                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = _Cell(value_36)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                                            _stmt_stack[-1].append(value_38)
                                            local_t2p_l49_dfa465f779_38 = value_38
                                            _roots.scopes[-1].append(local_t2p_l49_dfa465f779_38)
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l48_6e13c3f6c3_31
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = local_t2p_l49_dfa465f779_38
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                                            _stmt_stack[-1].append(value_44)
                                            local_t2p_l50_a93244f920_44 = value_44
                                            _roots.scopes[-1].append(local_t2p_l50_a93244f920_44)
                                        value_46 = local_t2p_l50_a93244f920_44
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l48_6e13c3f6c3_31
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = local_t2p_l49_dfa465f779_38
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        def value_52():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_53 = local_t2p_l43_afdf41e8b9_3.get()
                                                    value_54 = _Cell(value_53)
                                                    value_55 = _Vector([value_54], 1)
                                                    local_t2p_l51_495981ac44_55 = _roots.bind(_Cell(value_55))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_57 = _roots.keep(local_t2p_l51_495981ac44_55)
                                                value_58 = value_57
                                            return value_58
                                        value_59 = _roots.keep(value_52())
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = value_61
                                    local_t2p_l52_4223434bf1_62 = value_62
                                    _roots.scopes[-1].append(local_t2p_l52_4223434bf1_62)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l52_4223434bf1_62
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = "map"
                                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    local_t2p_l53_5fc9cb59f5_69 = value_69
                                    _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_69)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l52_4223434bf1_62
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l53_5fc9cb59f5_69
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_72, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    local_t2p_l54_0591951947_75 = value_75
                                    _roots.scopes[-1].append(local_t2p_l54_0591951947_75)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_77 = local_t2p_l54_0591951947_75
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l52_4223434bf1_62
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l53_5fc9cb59f5_69
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_83 = _Cell("")
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _Cell("")
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _Cell(False)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(True)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l44_98e87f3811_4.get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        def value_90(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_91 = capture0.get()
                                                value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                                                value_93 = _Cell(value_92)
                                                return value_90(value_93)
                                            return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02), (state, capture0,))
                                        value_94 = _roots.keep(value_90(value_89))
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_83, value_84, value_85, value_86, value_87, value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _roots.keep(_Vector([value_97], 1))
                                        local_t2p_l55_88de113ff7_98 = _roots.bind(_Cell(value_98))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_100 = _roots.keep(local_t2p_l55_88de113ff7_98)
                                    value_101 = value_100
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_78, value_80, value_82, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = value_103
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _roots.keep(_Vector([value_105], 1))
                            local_t2p_l56_3eec12e389_106 = _roots.bind(_Cell(value_106))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_108 = _roots.keep(local_t2p_l56_3eec12e389_106)
                        value_109 = value_108
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = value_111
                _roots.operands[0].append(value_112)
                return value_112
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_113)
                return value_113
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080 = False
def fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4, local_t2p_l62_b3013a9588_5):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080"
    global _linked_fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080 = True
    with state._heap.frame(state, (local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, local_t2p_l61_2f58a2b6a6_4, local_t2p_l62_b3013a9588_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("result")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l63_db453540ac_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l61_2f58a2b6a6_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_19)
                                local_t2p_l64_adcd6ff785_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_19)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l64_adcd6ff785_19
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l60_9f8a8b22eb_3.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_22, value_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = local_t2p_l64_adcd6ff785_19
                            value_27 = value_26
                        raise _Return(value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l63_db453540ac_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l65_f9c133897b_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l65_f9c133897b_30
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = local_t2p_l61_2f58a2b6a6_4.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l66_5e235f308e_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l66_5e235f308e_38.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(0.0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_41, value_42)
                        local_t2p_l67_c324e1f797_43 = value_43
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_47 = local_t2p_l67_c324e1f797_43
                                            value_48 = value_47 >= 0.0
                                            value_49 = value_48
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_49:
                                            break
                                        try:
                                            def value_50():
                                                nonlocal local_t2p_l67_c324e1f797_43
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l66_5e235f308e_38.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = local_t2p_l67_c324e1f797_43
                                                        value_54 = _Cell(value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_52, value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        local_t2p_l68_7c1e8a52bd_55 = value_55
                                                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_55)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_57 = local_t2p_l62_b3013a9588_5.get()
                                                                local_t2p_l69_b7c6e616fa_57 = value_57
                                                                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_57)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_59 = local_t2p_l69_b7c6e616fa_57
                                                            value_60 = _Cell(value_59)
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_60)
                                                            if value_61:
                                                                value_63 = local_t2p_l69_b7c6e616fa_57
                                                                value_62 = value_63
                                                            else:
                                                                value_64 = local_t2p_l60_9f8a8b22eb_3.get()
                                                                _stmt_stack[-1].append(value_64)
                                                                value_65 = _Cell(value_64)
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = local_t2p_l68_7c1e8a52bd_55
                                                                value_67 = _Cell(value_66)
                                                                _stmt_stack[-1].append(value_67)
                                                                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_65, value_67)
                                                                _stmt_stack[-1].append(value_68)
                                                                value_69 = _Cell(value_68)
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = _Cell("undefined")
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = _Cell(True)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_70, value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = _Cell(value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_69, value_73)
                                                                value_75 = not (value_74)
                                                                value_76 = value_75
                                                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
                                                                _stmt_stack[-1].append(value_77)
                                                                value_62 = value_77
                                                            value_78 = _roots.keep(value_62)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                                                        if value_80:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_81 = local_t2p_l63_db453540ac_9.get()
                                                                        _stmt_stack[-1].append(value_81)
                                                                        value_82 = _Cell(value_81)
                                                                        _stmt_stack[-1].append(value_82)
                                                                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                                                                        _stmt_stack[-1].append(value_83)
                                                                        local_t2p_l70_df915044d4_83 = value_83
                                                                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_83)
                                                                    try:
                                                                        value_85 = local_t2p_l68_7c1e8a52bd_55
                                                                        local_t2p_l71_410ee583b3_85 = value_85
                                                                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_85)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_87 = local_t2p_l60_9f8a8b22eb_3.get()
                                                                            _stmt_stack[-1].append(value_87)
                                                                            value_88 = _Cell(value_87)
                                                                            _stmt_stack[-1].append(value_88)
                                                                            value_89 = local_t2p_l68_7c1e8a52bd_55
                                                                            value_90 = _Cell(value_89)
                                                                            _stmt_stack[-1].append(value_90)
                                                                            value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_88, value_90)
                                                                            _stmt_stack[-1].append(value_91)
                                                                            local_t2p_l72_8a8b358134_91 = value_91
                                                                            _roots.scopes[-1].append(local_t2p_l72_8a8b358134_91)
                                                                        with _roots.heap.statement_context:
                                                                            value_93 = local_t2p_l70_df915044d4_83
                                                                            value_94 = _Cell(value_93)
                                                                            _stmt_stack[-1].append(value_94)
                                                                            value_95 = local_t2p_l71_410ee583b3_85
                                                                            value_96 = _Cell(value_95)
                                                                            _stmt_stack[-1].append(value_96)
                                                                            value_97 = local_t2p_l72_8a8b358134_91
                                                                            value_98 = _Cell(value_97)
                                                                            _stmt_stack[-1].append(value_98)
                                                                            value_99 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_99)
                                                                            value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_94, value_96, value_98, value_99)
                                                                        value_101 = local_t2p_l72_8a8b358134_91
                                                                        value_102 = value_101
                                                                    value_103 = _roots.keep(value_102)
                                                        else:
                                                            pass
                                            value_50()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_104():
                                                nonlocal local_t2p_l67_c324e1f797_43
                                                _stmt_stack.append([])
                                                try:
                                                    value_105 = local_t2p_l66_5e235f308e_38.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = _Cell(value_105)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = local_t2p_l67_c324e1f797_43
                                                    value_108 = value_107 + 1.0
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_106, value_109)
                                                    local_t2p_l67_c324e1f797_43 = value_110
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_104()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_46:
                                if value_46.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l73_0c46b7f83c_110 = _roots.bind(_Cell(value_46.value))
                                        with _roots.heap.statement_context:
                                            value_112 = None
                                            try:
                                                try:
                                                    def value_114():
                                                        nonlocal local_t2p_l67_c324e1f797_43
                                                        with _roots.heap.statement_context:
                                                            value_115 = local_t2p_l66_5e235f308e_38.get()
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = _Cell(value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_116)
                                                    value_114()
                                                except _Thrown as value_113:
                                                    if value_113.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l74_dfd2936577_117 = _roots.bind(_Cell(value_113.value))
                                                    else:
                                                        raise
                                            except BaseException as value_113:
                                                value_112 = value_113
                                            if not isinstance(value_112, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_112):
                                                        pass
                                                except BaseException as value_113:
                                                    value_112 = value_113
                                            if value_112 is not None:
                                                raise value_112
                                        _stmt_stack.append([])
                                        try:
                                            value_119 = local_t2p_l73_0c46b7f83c_110.get()
                                            _stmt_stack[-1].append(value_119)
                                            raise _Thrown("_exception_e18b50ad06c684", value_119, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_46:
                            value_45 = value_46
                        if not isinstance(value_45, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_45):
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l66_5e235f308e_38.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_121)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_46:
                                value_45 = value_46
                        if value_45 is not None:
                            raise value_45
            _stmt_stack.append([])
            try:
                value_123 = local_t2p_l63_db453540ac_9.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                _stmt_stack[-1].append(value_125)
                raise _Return(value_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_126)
                raise _Return(value_126)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567 = False
def fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567"
    global _linked_fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567 = True
    with state._heap.frame(state, (local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4,)) as _roots:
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
                local_t2p_l80_57d75c6e32_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l79_e582939d8a_4.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                value_13 = not (value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l81_ac80d6242e_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l81_ac80d6242e_18
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l78_74f2c69a00_3.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_21, value_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = local_t2p_l81_ac80d6242e_18
                            value_26 = value_25
                        raise _Return(value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l80_57d75c6e32_8.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l82_620cd159b2_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l82_620cd159b2_29
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l78_74f2c69a00_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_32, value_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l82_620cd159b2_29
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_38)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = local_t2p_l79_e582939d8a_4.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l83_8862fa430a_42 = _roots.bind(_Cell(value_42))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l83_8862fa430a_42.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(0.0)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_45, value_46)
                        local_t2p_l84_b80febd6a6_47 = value_47
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_49 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_51 = local_t2p_l84_b80febd6a6_47
                                            value_52 = value_51 >= 0.0
                                            value_53 = value_52
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_53:
                                            break
                                        try:
                                            def value_54():
                                                nonlocal local_t2p_l84_b80febd6a6_47
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_55 = local_t2p_l83_8862fa430a_42.get()
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _Cell(value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = local_t2p_l84_b80febd6a6_47
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_56, value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        local_t2p_l85_d19e62c43f_59 = value_59
                                                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_59)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_61 = _Cell("Reflect")
                                                                _stmt_stack[-1].append(value_61)
                                                                value_62 = _Cell(True)
                                                                _stmt_stack[-1].append(value_62)
                                                                value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_61, value_62)
                                                                _stmt_stack[-1].append(value_63)
                                                                local_t2p_l86_e42fdd540d_63 = value_63
                                                                _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_63)
                                                            with _roots.heap.statement_context:
                                                                value_65 = local_t2p_l86_e42fdd540d_63
                                                                value_66 = _Cell(value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = "deleteProperty"
                                                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                                                _stmt_stack[-1].append(value_68)
                                                                value_69 = _Cell(value_68)
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                                                                _stmt_stack[-1].append(value_70)
                                                                local_t2p_l87_b8501ed3b0_70 = value_70
                                                                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_70)
                                                            with _roots.heap.statement_context:
                                                                value_72 = local_t2p_l86_e42fdd540d_63
                                                                value_73 = _Cell(value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = local_t2p_l87_b8501ed3b0_70
                                                                value_75 = _Cell(value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                                                _stmt_stack[-1].append(value_76)
                                                                local_t2p_l88_53a4f681e3_76 = value_76
                                                                _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_76)
                                                            value_78 = local_t2p_l88_53a4f681e3_76
                                                            value_79 = _Cell(value_78)
                                                            _stmt_stack[-1].append(value_79)
                                                            value_80 = local_t2p_l86_e42fdd540d_63
                                                            value_81 = _Cell(value_80)
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = local_t2p_l87_b8501ed3b0_70
                                                            value_83 = _Cell(value_82)
                                                            _stmt_stack[-1].append(value_83)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_84 = local_t2p_l80_57d75c6e32_8.get()
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = _Cell(value_84)
                                                                    _stmt_stack[-1].append(value_85)
                                                                    value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                                                                    _stmt_stack[-1].append(value_86)
                                                                    value_87 = _Cell(value_86)
                                                                    _stmt_stack[-1].append(value_87)
                                                                    value_88 = local_t2p_l85_d19e62c43f_59
                                                                    value_89 = _Cell(value_88)
                                                                    _stmt_stack[-1].append(value_89)
                                                                    value_90 = _roots.keep(_Vector([value_87, value_89], 2))
                                                                    local_t2p_l89_8ab40717a2_90 = _roots.bind(_Cell(value_90))
                                                                value_92 = _roots.keep(local_t2p_l89_8ab40717a2_90)
                                                                value_93 = value_92
                                                            value_94 = _Cell(value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = value_95
                                            value_54()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_97():
                                                nonlocal local_t2p_l84_b80febd6a6_47
                                                _stmt_stack.append([])
                                                try:
                                                    value_98 = local_t2p_l83_8862fa430a_42.get()
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = local_t2p_l84_b80febd6a6_47
                                                    value_101 = value_100 + 1.0
                                                    value_102 = _Cell(value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_99, value_102)
                                                    local_t2p_l84_b80febd6a6_47 = value_103
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_97()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_50:
                                if value_50.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l90_7eadb0def4_103 = _roots.bind(_Cell(value_50.value))
                                        with _roots.heap.statement_context:
                                            value_105 = None
                                            try:
                                                try:
                                                    def value_107():
                                                        nonlocal local_t2p_l84_b80febd6a6_47
                                                        with _roots.heap.statement_context:
                                                            value_108 = local_t2p_l83_8862fa430a_42.get()
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = _Cell(value_108)
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_109)
                                                    value_107()
                                                except _Thrown as value_106:
                                                    if value_106.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l91_73f9084c56_110 = _roots.bind(_Cell(value_106.value))
                                                    else:
                                                        raise
                                            except BaseException as value_106:
                                                value_105 = value_106
                                            if not isinstance(value_105, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_105):
                                                        pass
                                                except BaseException as value_106:
                                                    value_105 = value_106
                                            if value_105 is not None:
                                                raise value_105
                                        _stmt_stack.append([])
                                        try:
                                            value_112 = local_t2p_l90_7eadb0def4_103.get()
                                            _stmt_stack[-1].append(value_112)
                                            raise _Thrown("_exception_e18b50ad06c684", value_112, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_50:
                            value_49 = value_50
                        if not isinstance(value_49, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_49):
                                    _stmt_stack.append([])
                                    try:
                                        value_113 = local_t2p_l83_8862fa430a_42.get()
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_114)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_50:
                                value_49 = value_50
                        if value_49 is not None:
                            raise value_49
            _stmt_stack.append([])
            try:
                value_116 = local_t2p_l80_57d75c6e32_8.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                _stmt_stack[-1].append(value_118)
                raise _Return(value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_119)
                raise _Return(value_119)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba = False
def fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba(state, local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2, local_t2p_l95_83189293b8_3, local_t2p_l96_15cb31a92e_4, local_t2p_l97_710aa6b62f_5):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba"
    global _linked_fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba = True
    with state._heap.frame(state, (local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2, local_t2p_l95_83189293b8_3, local_t2p_l96_15cb31a92e_4, local_t2p_l97_710aa6b62f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l98_fb80d8a83a_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l98_fb80d8a83a_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "defineProperty"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l99_92f082e013_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l98_fb80d8a83a_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l99_92f082e013_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l100_b145b592de_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l100_b145b592de_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l98_fb80d8a83a_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l99_92f082e013_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l95_83189293b8_3.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l96_15cb31a92e_4.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_34)
                                    local_t2p_l101_11840e347f_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l101_11840e347f_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l101_11840e347f_34
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("writable")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = True
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_37, value_38, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l101_11840e347f_34
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("value")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l97_710aa6b62f_5.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_44, value_45, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l101_11840e347f_34
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("enumerable")
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = False
                                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_50, value_51, value_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_56 = local_t2p_l101_11840e347f_34
                                value_57 = value_56
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _roots.keep(_Vector([value_31, value_33, value_58], 3))
                            local_t2p_l102_cfdbf1cea5_59 = _roots.bind(_Cell(value_59))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_61 = _roots.keep(local_t2p_l102_cfdbf1cea5_59)
                        value_62 = value_61
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = value_64
                _roots.operands[0].append(value_65)
                return value_65
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_66)
                return value_66
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l103_c6600a5705_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l103_c6600a5705_1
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_4f2d71da53 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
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
                value_4 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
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
                value_7 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc = False
def fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("noop")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("noop_1122")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1(state)
                    def clone():
                        return value_5()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("isNullable")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("isNullable_1212")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c(state)
                    def clone():
                        return value_14()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("isNonNullable")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("isNonNullable_1404")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41(state)
                    def clone():
                        return value_23()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("isPlainObject_1553")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42(state)
                    def clone():
                        return value_32()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("filterKeys")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("filterKeys_1717")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1(state)
                    def clone():
                        return value_41()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("mapValues")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("mapValues_2329")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a(state)
                    def clone():
                        return value_50()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("valueMap")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("mapValues_2329")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a(state)
                    def clone():
                        return value_59()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("pick")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("pick_2714")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3(state)
                    def clone():
                        return value_68()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("omit")
                _stmt_stack[-1].append(value_73)
                value_74 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("omit_3067")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc(state)
                    def clone():
                        return value_77()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_73, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_82)
                value_83 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("defineProperty_3380")
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9(state)
                    def clone():
                        return value_86()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_82, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81, value_90], 10))
                local_t2p_l104_7e36effbcb_91 = _roots.bind(_Cell(value_91))
            except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l104_7e36effbcb_91
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l105_94afa48e74_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l105_94afa48e74_1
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l107_4e12ac27c8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l109_9cb708f1bd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l106_ce297db04e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l109_9cb708f1bd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_misc_ts_isNullable_1_314b81e81f(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l114_c1b047f1d0_4):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9, unit_232313f05355, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9 = True
    with state._heap.frame(state, (local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l114_c1b047f1d0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l114_c1b047f1d0_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l115_7d3eede67d_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l116_1b5eaeac14_9 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_11 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l115_7d3eede67d_8.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_14, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l116_1b5eaeac14_9.value = value_16
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_12:
                                if value_12.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l117_eddef7ff3e_16 = _roots.bind(_Cell(value_12.value))
                                        with _roots.heap.statement_context:
                                            value_18 = None
                                            try:
                                                try:
                                                    def value_20():
                                                        with _roots.heap.statement_context:
                                                            value_21 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_23 = local_t2p_l115_7d3eede67d_8.get()
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = _Cell(value_23)
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_24)
                                                                except _Thrown as value_22:
                                                                    if value_22.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l118_0f6ac37989_25 = _roots.bind(_Cell(value_22.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_22:
                                                                value_21 = value_22
                                                            if not isinstance(value_21, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_21):
                                                                        pass
                                                                except BaseException as value_22:
                                                                    value_21 = value_22
                                                            if value_21 is not None:
                                                                raise value_21
                                                    value_20()
                                                except _Thrown as value_19:
                                                    if value_19.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l119_ee62bc8e3f_26 = _roots.bind(_Cell(value_19.value))
                                                    else:
                                                        raise
                                            except BaseException as value_19:
                                                value_18 = value_19
                                            if not isinstance(value_18, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_18):
                                                        pass
                                                except BaseException as value_19:
                                                    value_18 = value_19
                                            if value_18 is not None:
                                                raise value_18
                                        _stmt_stack.append([])
                                        try:
                                            value_28 = local_t2p_l117_eddef7ff3e_16.get()
                                            _stmt_stack[-1].append(value_28)
                                            raise _Thrown("_exception_e18b50ad06c684", value_28, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_12:
                            value_11 = value_12
                        if not isinstance(value_11, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_11):
                                    pass
                            except BaseException as value_12:
                                value_11 = value_12
                        if value_11 is not None:
                            raise value_11
                    value_29 = local_t2p_l116_1b5eaeac14_9.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29
                local_t2p_l120_83e9545801_30 = value_30
                _roots.scopes[-1].append(local_t2p_l120_83e9545801_30)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l121_e79894b9e9_31 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_33 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l115_7d3eede67d_8.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l121_e79894b9e9_31.value = value_38
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_34:
                                if value_34.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l122_6062ad4e09_38 = _roots.bind(_Cell(value_34.value))
                                        with _roots.heap.statement_context:
                                            value_40 = None
                                            try:
                                                try:
                                                    def value_42():
                                                        with _roots.heap.statement_context:
                                                            value_43 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_45 = local_t2p_l115_7d3eede67d_8.get()
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = _Cell(value_45)
                                                                        _stmt_stack[-1].append(value_46)
                                                                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_46)
                                                                except _Thrown as value_44:
                                                                    if value_44.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l123_b768544202_47 = _roots.bind(_Cell(value_44.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_44:
                                                                value_43 = value_44
                                                            if not isinstance(value_43, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_43):
                                                                        pass
                                                                except BaseException as value_44:
                                                                    value_43 = value_44
                                                            if value_43 is not None:
                                                                raise value_43
                                                    value_42()
                                                except _Thrown as value_41:
                                                    if value_41.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l124_90f030d837_48 = _roots.bind(_Cell(value_41.value))
                                                    else:
                                                        raise
                                            except BaseException as value_41:
                                                value_40 = value_41
                                            if not isinstance(value_40, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_40):
                                                        pass
                                                except BaseException as value_41:
                                                    value_40 = value_41
                                            if value_40 is not None:
                                                raise value_40
                                        _stmt_stack.append([])
                                        try:
                                            value_50 = local_t2p_l122_6062ad4e09_38.get()
                                            _stmt_stack[-1].append(value_50)
                                            raise _Thrown("_exception_e18b50ad06c684", value_50, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_34:
                            value_33 = value_34
                        if not isinstance(value_33, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_33):
                                    pass
                            except BaseException as value_34:
                                value_33 = value_34
                        if value_33 is not None:
                            raise value_33
                    value_51 = local_t2p_l121_e79894b9e9_31.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                local_t2p_l125_dfc203f750_52 = value_52
                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_52)
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l115_7d3eede67d_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(2.0)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_55, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l110_ea352cdc7a_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        value_62 = local_t2p_l120_83e9545801_30
                        value_63 = _Cell(value_62)
                        value_64 = local_t2p_l125_dfc203f750_52
                        value_65 = _Cell(value_64)
                        value_66 = _Vector([value_63, value_65], 2)
                        local_t2p_l126_a538c967b7_66 = _roots.bind(_Cell(value_66))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = _roots.keep(local_t2p_l126_a538c967b7_66)
                    value_69 = value_68
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("filter")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(True)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_59, value_61, value_70, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                raise _Return(value_73)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_220_bd3e6ce400 = True
    with state._heap.frame(state, (local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l127_ca7e0756c7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l131_8161343142_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l128_3a025aedb1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l129_56603719a4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l131_8161343142_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_cosmokit_src_misc_ts_t2p_fn_2207__1a2c4866f9(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed = False
def fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, local_t2p_l136_ae846fa7aa_4):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed = True
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, local_t2p_l136_ae846fa7aa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l136_ae846fa7aa_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l137_81d478ef98_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l138_ca7e7b6362_9 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_11 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l137_81d478ef98_8.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_14, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l138_ca7e7b6362_9.value = value_16
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_12:
                                if value_12.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l139_5521bc3a57_16 = _roots.bind(_Cell(value_12.value))
                                        with _roots.heap.statement_context:
                                            value_18 = None
                                            try:
                                                try:
                                                    def value_20():
                                                        with _roots.heap.statement_context:
                                                            value_21 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_23 = local_t2p_l137_81d478ef98_8.get()
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = _Cell(value_23)
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_24)
                                                                except _Thrown as value_22:
                                                                    if value_22.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l140_e536a2cffc_25 = _roots.bind(_Cell(value_22.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_22:
                                                                value_21 = value_22
                                                            if not isinstance(value_21, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_21):
                                                                        pass
                                                                except BaseException as value_22:
                                                                    value_21 = value_22
                                                            if value_21 is not None:
                                                                raise value_21
                                                    value_20()
                                                except _Thrown as value_19:
                                                    if value_19.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l141_870182163f_26 = _roots.bind(_Cell(value_19.value))
                                                    else:
                                                        raise
                                            except BaseException as value_19:
                                                value_18 = value_19
                                            if not isinstance(value_18, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_18):
                                                        pass
                                                except BaseException as value_19:
                                                    value_18 = value_19
                                            if value_18 is not None:
                                                raise value_18
                                        _stmt_stack.append([])
                                        try:
                                            value_28 = local_t2p_l139_5521bc3a57_16.get()
                                            _stmt_stack[-1].append(value_28)
                                            raise _Thrown("_exception_e18b50ad06c684", value_28, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_12:
                            value_11 = value_12
                        if not isinstance(value_11, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_11):
                                    pass
                            except BaseException as value_12:
                                value_11 = value_12
                        if value_11 is not None:
                            raise value_11
                    value_29 = local_t2p_l138_ca7e7b6362_9.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29
                local_t2p_l142_7614050236_30 = value_30
                _roots.scopes[-1].append(local_t2p_l142_7614050236_30)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l143_6d81c35155_31 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_33 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l137_81d478ef98_8.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l143_6d81c35155_31.value = value_38
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_34:
                                if value_34.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l144_afba9a0f90_38 = _roots.bind(_Cell(value_34.value))
                                        with _roots.heap.statement_context:
                                            value_40 = None
                                            try:
                                                try:
                                                    def value_42():
                                                        with _roots.heap.statement_context:
                                                            value_43 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_45 = local_t2p_l137_81d478ef98_8.get()
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = _Cell(value_45)
                                                                        _stmt_stack[-1].append(value_46)
                                                                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_46)
                                                                except _Thrown as value_44:
                                                                    if value_44.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l145_0cd52f4c23_47 = _roots.bind(_Cell(value_44.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_44:
                                                                value_43 = value_44
                                                            if not isinstance(value_43, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_43):
                                                                        pass
                                                                except BaseException as value_44:
                                                                    value_43 = value_44
                                                            if value_43 is not None:
                                                                raise value_43
                                                    value_42()
                                                except _Thrown as value_41:
                                                    if value_41.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l146_e0c98ecf34_48 = _roots.bind(_Cell(value_41.value))
                                                    else:
                                                        raise
                                            except BaseException as value_41:
                                                value_40 = value_41
                                            if not isinstance(value_40, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_40):
                                                        pass
                                                except BaseException as value_41:
                                                    value_40 = value_41
                                            if value_40 is not None:
                                                raise value_40
                                        _stmt_stack.append([])
                                        try:
                                            value_50 = local_t2p_l144_afba9a0f90_38.get()
                                            _stmt_stack[-1].append(value_50)
                                            raise _Thrown("_exception_e18b50ad06c684", value_50, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_34:
                            value_33 = value_34
                        if not isinstance(value_33, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_33):
                                    pass
                            except BaseException as value_34:
                                value_33 = value_34
                        if value_33 is not None:
                            raise value_33
                    value_51 = local_t2p_l143_6d81c35155_31.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                local_t2p_l147_f90dc91665_52 = value_52
                _roots.scopes[-1].append(local_t2p_l147_f90dc91665_52)
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l137_81d478ef98_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(2.0)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_55, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l142_7614050236_30
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l132_5f21fb8a24_0.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        with _roots.heap.scope_context:
                            try:
                                value_64 = local_t2p_l147_f90dc91665_52
                                value_65 = _Cell(value_64)
                                value_66 = local_t2p_l142_7614050236_30
                                value_67 = _Cell(value_66)
                                value_68 = _Vector([value_65, value_67], 2)
                                local_t2p_l148_6d4368a803_68 = _roots.bind(_Cell(value_68))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_70 = _roots.keep(local_t2p_l148_6d4368a803_68)
                            value_71 = value_70
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("transform")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(True)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_61, value_63, value_72, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _roots.keep(_Vector([value_59, value_76], 2))
                        local_t2p_l149_a3697c3e83_77 = _roots.bind(_Cell(value_77))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l149_a3697c3e83_77)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_81)
                _stmt_stack[-1].append(value_82)
                raise _Return(value_82)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_247_b3a21e9a02 = True
    with state._heap.frame(state, (local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l150_e87f8ce08f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l154_d6377fcd0c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l151_9fc4f6207a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l152_3241db987f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l154_d6377fcd0c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_cosmokit_src_misc_ts_t2p_fn_2476__a877e0f3ed(state, value_7, value_9, value_11, value_13, value_18)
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

def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f"
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l156_cfe87aebb9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l158_d72a5b5a82_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l155_a896252f35_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_vendor_cosmokit_src_misc_ts_noop_1122____51314d62ae(state, value_6, value_8, value_10)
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

def fn_vendor_cosmokit_src_misc_ts_t2p_module_r_4e2e750d10(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_r_4e2e750d10"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3d37ed76f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:1122")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("noop")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_ffb76d4c6f), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_8d9a973a6c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:1212")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isNullable")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_5e06bdb15b), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7 = True
    with state._heap.frame(state, (local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l160_dba3228c45_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l162_8080691cd2_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l159_6525af1b89_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l162_8080691cd2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_misc_ts_isNonNullabl_6cf5c2ee8b(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_222e714a41 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:1404")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isNonNullable")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_74f19cb9f7), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc = True
    with state._heap.frame(state, (local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l164_eedf7b2887_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l166_17780fbaaa_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l163_2b47db7f96_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l166_17780fbaaa_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_misc_ts_isPlainObjec_cb67bcda59(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_bfb0c7db42 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:1553")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_fb85c877cc), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985 = True
    with state._heap.frame(state, (local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l168_b0cb593167_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l167_539316a31d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_cosmokit_src_misc_ts_filterKeys_1_2bb0cc3db1(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_b3aa404ac1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:1717")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("filterKeys")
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
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_8c122af985), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100 = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l172_329f1406cf_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l171_a234491217_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_cosmokit_src_misc_ts_mapValues_23_97f0cd5c91(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_9163b0e46a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:2329")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("mapValues")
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
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_94111ad100), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e = True
    with state._heap.frame(state, (local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l176_e12fe5541c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l178_3fae759af4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l175_9a4619eb6b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l178_3fae759af4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l178_3fae759af4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l178_3fae759af4_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_cosmokit_src_misc_ts_pick_2714____5c5fafb080(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_f39a5511b3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:2714")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("pick")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_211e46054e), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780 = True
    with state._heap.frame(state, (local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l180_1b5db7117d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l182_cadb927072_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l179_3f91bb9e57_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l182_cadb927072_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l182_cadb927072_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_cosmokit_src_misc_ts_omit_3067____5cef01d567(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_07b251fecc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:3067")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("omit")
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
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_247f1b5780), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097 = True
    with state._heap.frame(state, (local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l184_b59a86a168_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l186_9ff616a9ae_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l183_c8ce4b4dfb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l186_9ff616a9ae_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l186_9ff616a9ae_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l186_9ff616a9ae_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_cosmokit_src_misc_ts_defineProper_831b8747ba(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_export_v_3540e13cd9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_misc_ts:3380")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_call_ven_e652310097), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b = False
def fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b"
    global _linked_fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_module_d_151e54df2d), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_module_b_04e48f2666), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_module_e_eff9a3f7bc), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773, invoke, clone, state._function_code(fn_vendor_cosmokit_src_misc_ts_t2p_module_i_73b1fe7773), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cosmokit/src/misc.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9 = False
def fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9(state):
    "Generated function: fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9"
    global _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_misc_ts_t2p_module_r_0c07cd7ae9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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

def fn_vendor_cosmokit_src_misc_ts__initializat_23298db1fc(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_misc_ts__initializat_23298db1fc"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_cosmokit_src_misc_ts__initializat_38b255d93b(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
