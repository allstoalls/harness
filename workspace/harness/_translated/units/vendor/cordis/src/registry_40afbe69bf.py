# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd = False
def fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd"
    global _linked_fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l4_683efe3e44_3.get()
                        local_t2p_l5_b0cb50bf84_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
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
                                    value_8 = local_t2p_l5_b0cb50bf84_5.get()
                                    _stmt_stack[-1].append(value_8)
                                    value_9 = _Cell(value_8)
                                    _stmt_stack[-1].append(value_9)
                                    value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                                    if value_10:
                                        def value_11():
                                            with _roots.heap.statement_context:
                                                value_12 = local_t2p_l4_683efe3e44_3.get()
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
                                                local_t2p_l5_b0cb50bf84_5.value = value_23
                                        value_11()
                                    else:
                                        def value_24():
                                            with _roots.heap.statement_context:
                                                raise _Break()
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
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l5_b0cb50bf84_5.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                                    if value_27:
                                        def value_28():
                                            with _roots.heap.statement_context:
                                                value_29 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = _Cell("apply")
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                                                _stmt_stack[-1].append(value_32)
                                                value_33 = _Cell(value_32)
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_33)
                                                value_35 = value_34
                                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell(value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = "function"
                                                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = _Cell(value_39)
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_37, value_40)
                                                value_42 = value_41
                                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                                                _stmt_stack[-1].append(value_43)
                                                local_t2p_l5_b0cb50bf84_5.value = value_43
                                        value_28()
                                    else:
                                        def value_44():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_44()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_45 = local_t2p_l5_b0cb50bf84_5.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425 = False
def fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4):
    "Generated function: fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425"
    global _linked_fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425 = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9_48b1474cb7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10_bfb1783f2d_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        return value_15(value_18, value_21)
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d), (state, capture0, capture1,))
                value_22 = _roots.keep(value_15(value_12, value_14))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_7, value_8, value_9, value_10, value_23)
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
            try:
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_25)
                return value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f = False
def fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f(state) -> None:
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("vendor_cordis_src_registry_ts:1411")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell("Inject")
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
                                return fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_7()
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l11_3de17e38ad_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("resolve")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l12_ce5cecb714_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l12_ce5cecb714_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l12_ce5cecb714_14
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("resolve")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(1.0)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(True)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l12_ce5cecb714_14
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        def value_30(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_31 = capture0.get()
                                value_32 = _Cell(value_31)
                                return value_30(value_32)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670), (state, capture0,))
                        value_33 = _roots.keep(value_30(value_29))
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_23, value_24, value_25, value_26, value_27, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_22, value_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l11_3de17e38ad_10
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("resolve")
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l12_ce5cecb714_14
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_39, value_40, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l11_3de17e38ad_10
                    value_47 = value_46
                local_t2p_l13_7c5e0b83ce_47 = value_47
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = state.global_vendor_cordis_src_registry_ts_RegistrySe_38665c8c82.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_51 = _Cell("RegistryService")
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(False)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l14_1e0578a88a_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_53)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l15_c11a0aeb31_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_55)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = _Cell("RegistryService")
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l14_1e0578a88a_53
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0):
                            def invoke(argument1, argument2, argument3):
                                return fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                return value_60(value_62)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00), (state, capture0,))
                        value_63 = _roots.keep(value_60(value_59))
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l15_c11a0aeb31_55
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_57, value_64, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l16_0ee134e0ea_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l16_0ee134e0ea_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("prototype")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l17_abcbcd630c_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l17_abcbcd630c_72
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("counter")
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("")
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l14_1e0578a88a_53
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        def value_80(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_81 = capture0.get()
                                value_82 = _Cell(value_81)
                                return value_80(value_82)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f), (state, capture0,))
                        value_83 = _roots.keep(value_80(value_79))
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_77, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(False)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_75, value_76, value_86, value_88, value_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l17_abcbcd630c_72
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("size")
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("")
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l14_1e0578a88a_53
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        def value_97(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_98 = capture0.get()
                                value_99 = _Cell(value_98)
                                return value_97(value_99)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3), (state, capture0,))
                        value_100 = _roots.keep(value_97(value_96))
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_94, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(False)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_92, value_93, value_103, value_105, value_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l17_abcbcd630c_72
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("resolve")
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell("resolve")
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(1.0)
                        _stmt_stack[-1].append(value_112)
                        value_113 = local_t2p_l14_1e0578a88a_53
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        def value_115(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_116 = capture0.get()
                                value_117 = _Cell(value_116)
                                return value_115(value_117)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88), (state, capture0,))
                        value_118 = _roots.keep(value_115(value_114))
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_111, value_112, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_109, value_110, value_121)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_123 = local_t2p_l17_abcbcd630c_72
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("get")
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("get")
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(1.0)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l14_1e0578a88a_53
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        def value_130(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_131 = capture0.get()
                                value_132 = _Cell(value_131)
                                return value_130(value_132)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4), (state, capture0,))
                        value_133 = _roots.keep(value_130(value_129))
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_126, value_127, value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_124, value_125, value_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l17_abcbcd630c_72
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("has")
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("has")
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(1.0)
                        _stmt_stack[-1].append(value_142)
                        value_143 = local_t2p_l14_1e0578a88a_53
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        def value_145(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_146 = capture0.get()
                                value_147 = _Cell(value_146)
                                return value_145(value_147)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf), (state, capture0,))
                        value_148 = _roots.keep(value_145(value_144))
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_141, value_142, value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_139, value_140, value_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l17_abcbcd630c_72
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell("delete")
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell("delete")
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(1.0)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l14_1e0578a88a_53
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        def value_160(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_161 = capture0.get()
                                value_162 = _Cell(value_161)
                                return value_160(value_162)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a), (state, capture0,))
                        value_163 = _roots.keep(value_160(value_159))
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_156, value_157, value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_154, value_155, value_166)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l17_abcbcd630c_72
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell("keys")
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("keys")
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(0.0)
                        _stmt_stack[-1].append(value_172)
                        value_173 = local_t2p_l14_1e0578a88a_53
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        def value_175(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_176 = capture0.get()
                                value_177 = _Cell(value_176)
                                return value_175(value_177)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532), (state, capture0,))
                        value_178 = _roots.keep(value_175(value_174))
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_171, value_172, value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_169, value_170, value_181)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l17_abcbcd630c_72
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("values")
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell("values")
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(0.0)
                        _stmt_stack[-1].append(value_187)
                        value_188 = local_t2p_l14_1e0578a88a_53
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        def value_190(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_191 = capture0.get()
                                value_192 = _Cell(value_191)
                                return value_190(value_192)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7), (state, capture0,))
                        value_193 = _roots.keep(value_190(value_189))
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_186, value_187, value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_184, value_185, value_196)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_198 = local_t2p_l17_abcbcd630c_72
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell("entries")
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell("entries")
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(0.0)
                        _stmt_stack[-1].append(value_202)
                        value_203 = local_t2p_l14_1e0578a88a_53
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        def value_205(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_206 = capture0.get()
                                value_207 = _Cell(value_206)
                                return value_205(value_207)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d), (state, capture0,))
                        value_208 = _roots.keep(value_205(value_204))
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_201, value_202, value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_199, value_200, value_211)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l17_abcbcd630c_72
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("forEach")
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("forEach")
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(1.0)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l14_1e0578a88a_53
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        def value_220(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_221 = capture0.get()
                                value_222 = _Cell(value_221)
                                return value_220(value_222)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa), (state, capture0,))
                        value_223 = _roots.keep(value_220(value_219))
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_216, value_217, value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_214, value_215, value_226)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_228 = local_t2p_l17_abcbcd630c_72
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell("inject")
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell("inject")
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell(2.0)
                        _stmt_stack[-1].append(value_232)
                        value_233 = local_t2p_l14_1e0578a88a_53
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        def value_235(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_236 = capture0.get()
                                value_237 = _Cell(value_236)
                                return value_235(value_237)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884), (state, capture0,))
                        value_238 = _roots.keep(value_235(value_234))
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_231, value_232, value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_229, value_230, value_241)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_243 = local_t2p_l17_abcbcd630c_72
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell("use")
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell("use")
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(2.0)
                        _stmt_stack[-1].append(value_247)
                        value_248 = local_t2p_l14_1e0578a88a_53
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        def value_250(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_251 = capture0.get()
                                value_252 = _Cell(value_251)
                                return value_250(value_252)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4), (state, capture0,))
                        value_253 = _roots.keep(value_250(value_249))
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_246, value_247, value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_244, value_245, value_256)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_258 = local_t2p_l17_abcbcd630c_72
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell("plugin")
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell("plugin")
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(2.0)
                        _stmt_stack[-1].append(value_262)
                        value_263 = local_t2p_l14_1e0578a88a_53
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        def value_265(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_266 = capture0.get()
                                value_267 = _Cell(value_266)
                                return value_265(value_267)
                            return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23), (state, capture0,))
                        value_268 = _roots.keep(value_265(value_264))
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_261, value_262, value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_259, value_260, value_271)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_273 = local_t2p_l14_1e0578a88a_53
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = local_t2p_l16_0ee134e0ea_67
                        value_276 = _Cell(value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_274, value_276)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_278 = local_t2p_l16_0ee134e0ea_67
                    value_279 = value_278
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_280)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                value_6 = _Cell(value_5)
                value_7 = _Vector([value_2, value_4, value_6], 3)
                local_t2p_l18_8601e4b9fd_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l18_8601e4b9fd_7
                _roots.operands[0].append(value_9)
                return value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24(state) -> None:
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_bb92bc4e24 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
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
                value_4 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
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
                value_7 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_663b803873 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_663b803873(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_663b803873"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_663b803873, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_663b803873:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_663b803873 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Inject")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("Inject_1411")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7(state)
                    def clone():
                        return value_5()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("RegistryService")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("RegistryService_7834")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45(state)
                    def clone():
                        return value_14()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l19_4c1a73dcb3_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l19_4c1a73dcb3_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("Fiber")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./fiber.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940(state)
                    def clone():
                        return value_10()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("buildOuterStack")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state)
                    def clone():
                        return value_17()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state)
                    def clone():
                        return value_24()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("symbols")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state)
                    def clone():
                        return value_31()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("withProps")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state)
                    def clone():
                        return value_38()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42], 6))
                local_t2p_l20_414de710bd_43 = _roots.bind(_Cell(value_43))
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l20_414de710bd_43
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_a9525921b2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_c2b3382940 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2 = False
def fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_76be69e6b2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, local_t2p_l25_e68f9c066f_4, local_t2p_l26_3953cfda15_5, local_t2p_l27_bbe1d21ecf_6):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e, unit_232313f05355, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, local_t2p_l25_e68f9c066f_4, local_t2p_l26_3953cfda15_5, local_t2p_l27_bbe1d21ecf_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l22_ac72df1520_1.get()
                        local_t2p_l28_fa5f01525c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l28_fa5f01525c_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "call"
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
                            value_29 = local_t2p_l23_70c7383ef8_2.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                            if value_33:
                                value_35 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("withProps")
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("withProps")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_36, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_43 = local_t2p_l21_5df930dc86_0.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        def value_45():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_46 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_46)
                                                    local_t2p_l31_c45a39a612_46 = value_46
                                                    _roots.scopes[-1].append(local_t2p_l31_c45a39a612_46)
                                                with _roots.heap.statement_context:
                                                    value_48 = local_t2p_l31_c45a39a612_46
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = local_t2p_l23_70c7383ef8_2.get()
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _Cell(value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = local_t2p_l27_bbe1d21ecf_6.get()
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_49, value_55, value_57)
                                                value_59 = local_t2p_l31_c45a39a612_46
                                                value_60 = value_59
                                            return value_60
                                        value_61 = _roots.keep(value_45())
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _roots.keep(_Vector([value_44, value_62], 2))
                                        local_t2p_l32_adacdc6612_63 = _roots.bind(_Cell(value_63))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_65 = _roots.keep(local_t2p_l32_adacdc6612_63)
                                    value_66 = value_65
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell("withProps")
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(True)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_40, value_42, value_67, value_68, value_69)
                                _stmt_stack[-1].append(value_70)
                                value_34 = value_70
                            else:
                                value_71 = local_t2p_l21_5df930dc86_0.get()
                                _stmt_stack[-1].append(value_71)
                                value_34 = value_71
                            value_72 = _Cell(value_34)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _roots.keep(_Vector([value_72], 1))
                            local_t2p_l33_2273933e52_73 = _roots.bind(_Cell(value_73))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l33_2273933e52_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                _roots.operands[0].append(value_79)
                return value_79
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_80)
                return value_80
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc = False
def fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, local_t2p_l38_1ba6fabe56_4, local_t2p_l39_f5e4bdac94_5, local_t2p_l40_8779ef86a9_6):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, local_t2p_l38_1ba6fabe56_4, local_t2p_l39_f5e4bdac94_5, local_t2p_l40_8779ef86a9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35_b2aa569bbd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l36_817f2a98e4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l40_8779ef86a9_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l37_91a9f6584d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l38_1ba6fabe56_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l40_8779ef86a9_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_vendor_cordis_src_registry_ts_t2p_fn_228_c8fa56b41e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l47_e24738c294_6):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46 = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l47_e24738c294_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l41_2e65edf862_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("ctx")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l48_6e13c3f6c3_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l48_6e13c3f6c3_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "inject"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l49_dfa465f779_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l48_6e13c3f6c3_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l49_dfa465f779_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l50_a93244f920_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l50_a93244f920_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l48_6e13c3f6c3_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l49_dfa465f779_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l43_afdf41e8b9_2.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("")
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(1.0)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(True)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l41_2e65edf862_0.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l42_cf6373f4d7_1.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l44_98e87f3811_3.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            def value_47(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_48 = capture0.get()
                                    value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                                    value_50 = _Cell(value_49)
                                    value_51 = capture1.get()
                                    value_52 = _storage._copy_e18b50ad06c684(value_51, True)
                                    value_53 = _Cell(value_52)
                                    value_54 = capture2.get()
                                    value_55 = _Cell(value_54)
                                    return value_47(value_50, value_53, value_55)
                                return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_2_7da67a2dfc), (state, capture0, capture1, capture2,))
                            value_56 = _roots.keep(value_47(value_42, value_44, value_46))
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_36, value_37, value_38, value_39, value_40, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_35, value_59], 2))
                            local_t2p_l51_495981ac44_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l51_495981ac44_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, local_t2p_l56_3eec12e389_4, local_t2p_l57_b6d032597d_5, local_t2p_l58_6c79e4146d_6, local_t2p_l59_1390630493_7):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35"
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, local_t2p_l56_3eec12e389_4, local_t2p_l57_b6d032597d_5, local_t2p_l58_6c79e4146d_6, local_t2p_l59_1390630493_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l54_0591951947_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l55_88de113ff7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l59_1390630493_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l56_3eec12e389_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l57_b6d032597d_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_vendor_cordis_src_registry_ts_t2p_fn_222_fc0a0eab46(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, local_t2p_l64_adcd6ff785_4, local_t2p_l65_f9c133897b_5):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5 = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, local_t2p_l64_adcd6ff785_4, local_t2p_l65_f9c133897b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("property")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l66_5e235f308e_9 = value_9
                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l66_5e235f308e_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l65_f9c133897b_5.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("symbols")
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("symbols")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_16, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("tracker")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_14, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l67_c324e1f797_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l67_c324e1f797_24
                    value_27 = value_26.tag
                    value_28 = value_27 == 0
                    value_29 = value_28
                    if not value_28:
                        value_30 = local_t2p_l67_c324e1f797_24
                        value_31 = value_30.tag
                        value_32 = value_31 == 1
                        value_29 = value_32
                    if value_29:
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_34)
                        value_33 = value_34
                    else:
                        value_35 = local_t2p_l67_c324e1f797_24
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("property")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_33 = value_38
                    value_39 = _roots.keep(value_33)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_40)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_42 = local_t2p_l65_f9c133897b_5.get()
                                local_t2p_l68_7c1e8a52bd_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_42)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_44 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("symbols")
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell("symbols")
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_45, value_46, value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell("initHooks")
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                _stmt_stack[-1].append(value_51)
                                local_t2p_l69_b7c6e616fa_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_51)
                            except (_Return, _Thrown) as _stmt_error:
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
                                    value_53 = local_t2p_l68_7c1e8a52bd_42
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l69_b7c6e616fa_51
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_54, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    local_t2p_l70_df915044d4_57 = value_57
                                    _roots.scopes[-1].append(local_t2p_l70_df915044d4_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_59 = local_t2p_l70_df915044d4_57
                                value_60 = value_59.tag
                                value_61 = value_60 == 0
                                value_62 = value_61
                                if not value_61:
                                    value_63 = local_t2p_l70_df915044d4_57
                                    value_64 = value_63.tag
                                    value_65 = value_64 == 1
                                    value_62 = value_65
                                if value_62:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_67():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_68 = _Vector([], 0)
                                                        local_t2p_l71_410ee583b3_68 = _roots.bind(_Cell(value_68))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_70 = _roots.keep(local_t2p_l71_410ee583b3_68)
                                                    value_71 = value_70
                                                return value_71
                                            value_72 = _roots.keep(value_67())
                                            value_73 = _Cell(value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_73)
                                            _stmt_stack[-1].append(value_74)
                                            local_t2p_l72_8a8b358134_74 = value_74
                                            _roots.scopes[-1].append(local_t2p_l72_8a8b358134_74)
                                        _stmt_stack.append([])
                                        try:
                                            value_76 = local_t2p_l68_7c1e8a52bd_42
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = local_t2p_l69_b7c6e616fa_51
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = local_t2p_l72_8a8b358134_74
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(True)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_77, value_79, value_81, value_82)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_84 = local_t2p_l72_8a8b358134_74
                                        value_85 = value_84
                                    value_66 = value_85
                                else:
                                    value_86 = local_t2p_l70_df915044d4_57
                                    value_66 = value_86
                                value_87 = _roots.keep(value_66)
                            value_88 = _roots.keep(value_87)
                        local_t2p_l73_0c46b7f83c_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_88)
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l73_0c46b7f83c_88
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = "push"
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_91, value_94)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l74_dfd2936577_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l74_dfd2936577_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l73_0c46b7f83c_88
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = local_t2p_l74_dfd2936577_95
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_98, value_100)
                        _stmt_stack[-1].append(value_101)
                        local_t2p_l75_8904cfc5f1_101 = value_101
                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_103 = local_t2p_l75_8904cfc5f1_101
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = local_t2p_l73_0c46b7f83c_88
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = local_t2p_l74_dfd2936577_95
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_109 = _Cell("")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(0.0)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell("")
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(False)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l65_f9c133897b_5.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l60_9f8a8b22eb_0.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l61_2f58a2b6a6_1.get()
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = local_t2p_l66_5e235f308e_9
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            def value_122(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_123 = capture0.get()
                                    value_124 = _storage._copy_e18b50ad06c684(value_123, True)
                                    value_125 = _Cell(value_124)
                                    value_126 = capture1.get()
                                    value_127 = _storage._copy_e18b50ad06c684(value_126, True)
                                    value_128 = _Cell(value_127)
                                    value_129 = capture2.get()
                                    value_130 = _Cell(value_129)
                                    value_131 = capture3.get()
                                    value_132 = _Cell(value_131)
                                    return value_122(value_125, value_128, value_130, value_132)
                                return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_2_6efa566c35), (state, capture0, capture1, capture2, capture3,))
                            value_133 = _roots.keep(value_122(value_115, value_117, value_119, value_121))
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_109, value_110, value_111, value_112, value_113, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _roots.keep(_Vector([value_136], 1))
                            local_t2p_l76_7abea40ec6_137 = _roots.bind(_Cell(value_137))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = _roots.keep(local_t2p_l76_7abea40ec6_137)
                        value_140 = value_139
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_104, value_106, value_108, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = value_142
            try:
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_144)
                return value_144
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, local_t2p_l82_620cd159b2_5):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed"
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, local_t2p_l82_620cd159b2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l78_74f2c69a00_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l82_620cd159b2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l79_e582939d8a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l80_57d75c6e32_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l81_ac80d6242e_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_vendor_cordis_src_registry_ts_t2p_fn_210_ae8b4267a5(state, value_8, value_10, value_12, value_14, value_16, value_18)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, local_t2p_l88_53a4f681e3_5, local_t2p_l89_8ab40717a2_6, local_t2p_l90_7eadb0def4_7):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602 = True
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, local_t2p_l88_53a4f681e3_5, local_t2p_l89_8ab40717a2_6, local_t2p_l90_7eadb0def4_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l90_7eadb0def4_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("kind")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = "class"
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_13, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                if value_21:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_22 = _Cell("Object")
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(True)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_22, value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l91_73f9084c56_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l91_73f9084c56_24
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = "hasOwn"
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l92_887e886a3b_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l91_73f9084c56_24
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l92_887e886a3b_31
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l93_bae8f70828_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = local_t2p_l93_bae8f70828_37
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l91_73f9084c56_24
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l92_887e886a3b_31
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            with _roots.heap.scope_context:
                                try:
                                    value_45 = local_t2p_l89_8ab40717a2_6.get()
                                    value_46 = _Cell(value_45)
                                    value_47 = "inject"
                                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                    value_49 = _Cell(value_48)
                                    value_50 = _Vector([value_46, value_49], 2)
                                    local_t2p_l94_457d2acd90_50 = _roots.bind(_Cell(value_50))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_52 = _roots.keep(local_t2p_l94_457d2acd90_50)
                                value_53 = value_52
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = value_55
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                        value_59 = not (value_58)
                        value_60 = value_59
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                        if value_63:
                            with _roots.heap.statement_context:
                                value_64 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell("defineProperty")
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell("defineProperty")
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_65, value_66, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l89_8ab40717a2_6.get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = "inject"
                                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        def value_77():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_78 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(True)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_78, value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    local_t2p_l95_83189293b8_80 = value_80
                                                    _roots.scopes[-1].append(local_t2p_l95_83189293b8_80)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_82 = local_t2p_l95_83189293b8_80
                                                    value_83 = _Cell(value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = "create"
                                                    value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = _Cell(value_85)
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_83, value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    local_t2p_l96_15cb31a92e_87 = value_87
                                                    _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_87)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_89 = local_t2p_l95_83189293b8_80
                                                    value_90 = _Cell(value_89)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = local_t2p_l96_15cb31a92e_87
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_90, value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    local_t2p_l97_710aa6b62f_93 = value_93
                                                    _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_93)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_95 = local_t2p_l97_710aa6b62f_93
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = local_t2p_l95_83189293b8_80
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = local_t2p_l96_15cb31a92e_87
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_101 = _Cell("Object")
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_102)
                                                                        value_103 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_101, value_102)
                                                                        _stmt_stack[-1].append(value_103)
                                                                        local_t2p_l98_fb80d8a83a_103 = value_103
                                                                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_103)
                                                                    with _roots.heap.statement_context:
                                                                        value_105 = local_t2p_l98_fb80d8a83a_103
                                                                        value_106 = _Cell(value_105)
                                                                        _stmt_stack[-1].append(value_106)
                                                                        value_107 = "getPrototypeOf"
                                                                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                                                                        _stmt_stack[-1].append(value_108)
                                                                        value_109 = _Cell(value_108)
                                                                        _stmt_stack[-1].append(value_109)
                                                                        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_106, value_109)
                                                                        _stmt_stack[-1].append(value_110)
                                                                        local_t2p_l99_92f082e013_110 = value_110
                                                                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_110)
                                                                    with _roots.heap.statement_context:
                                                                        value_112 = local_t2p_l98_fb80d8a83a_103
                                                                        value_113 = _Cell(value_112)
                                                                        _stmt_stack[-1].append(value_113)
                                                                        value_114 = local_t2p_l99_92f082e013_110
                                                                        value_115 = _Cell(value_114)
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_113, value_115)
                                                                        _stmt_stack[-1].append(value_116)
                                                                        local_t2p_l100_b145b592de_116 = value_116
                                                                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_116)
                                                                    value_118 = local_t2p_l100_b145b592de_116
                                                                    value_119 = _Cell(value_118)
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = local_t2p_l98_fb80d8a83a_103
                                                                    value_121 = _Cell(value_120)
                                                                    _stmt_stack[-1].append(value_121)
                                                                    value_122 = local_t2p_l99_92f082e013_110
                                                                    value_123 = _Cell(value_122)
                                                                    _stmt_stack[-1].append(value_123)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_124 = local_t2p_l89_8ab40717a2_6.get()
                                                                            value_125 = _Cell(value_124)
                                                                            value_126 = _Vector([value_125], 1)
                                                                            local_t2p_l101_11840e347f_126 = _roots.bind(_Cell(value_126))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_128 = _roots.keep(local_t2p_l101_11840e347f_126)
                                                                        value_129 = value_128
                                                                    value_130 = _Cell(value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_119, value_121, value_123, value_130)
                                                                    _stmt_stack[-1].append(value_131)
                                                                    value_132 = value_131
                                                                value_133 = _Cell(value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = _Cell("inject")
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                                                                _stmt_stack[-1].append(value_135)
                                                                local_t2p_l102_cfdbf1cea5_135 = value_135
                                                                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_135)
                                                            value_137 = local_t2p_l102_cfdbf1cea5_135
                                                            value_138 = value_137.tag
                                                            value_139 = value_138 == 0
                                                            value_140 = value_139
                                                            if not value_139:
                                                                value_141 = local_t2p_l102_cfdbf1cea5_135
                                                                value_142 = value_141.tag
                                                                value_143 = value_142 == 1
                                                                value_140 = value_143
                                                            if value_140:
                                                                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                _stmt_stack[-1].append(value_145)
                                                                value_144 = value_145
                                                            else:
                                                                value_146 = local_t2p_l102_cfdbf1cea5_135
                                                                value_144 = value_146
                                                            value_147 = _roots.keep(value_144)
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = _roots.keep(_Vector([value_148], 1))
                                                        local_t2p_l103_c6600a5705_149 = _roots.bind(_Cell(value_149))
                                                    value_151 = _roots.keep(local_t2p_l103_c6600a5705_149)
                                                    value_152 = value_151
                                                value_153 = _Cell(value_152)
                                                _stmt_stack[-1].append(value_153)
                                                value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_96, value_98, value_100, value_153)
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = value_154
                                            return value_155
                                        value_156 = _roots.keep(value_77())
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = _roots.keep(_Vector([value_73, value_76, value_157], 3))
                                        local_t2p_l104_7e36effbcb_158 = _roots.bind(_Cell(value_158))
                                    value_160 = _roots.keep(local_t2p_l104_7e36effbcb_158)
                                    value_161 = value_160
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell("defineProperty")
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(True)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_69, value_71, value_162, value_163, value_164)
                                _stmt_stack[-1].append(value_165)
                            _stmt_stack.append([])
                            try:
                                value_166 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell("defineProperty")
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell("defineProperty")
                                _stmt_stack[-1].append(value_169)
                                value_170 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_167, value_168, value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_174 = local_t2p_l89_8ab40717a2_6.get()
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _Cell(value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell("inject")
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_175, value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_180, value_181, value_182)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell("checkProto")
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_184, value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = True
                                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_188,))
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = _Cell(value_189)
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = _roots.keep(_Vector([value_178, value_187, value_190], 3))
                                        local_t2p_l105_94afa48e74_191 = _roots.bind(_Cell(value_191))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_193 = _roots.keep(local_t2p_l105_94afa48e74_191)
                                    value_194 = value_193
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell("defineProperty")
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell(True)
                                _stmt_stack[-1].append(value_197)
                                value_198 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_171, value_173, value_195, value_196, value_197)
                                _stmt_stack[-1].append(value_198)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_199 = local_t2p_l89_8ab40717a2_6.get()
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell("inject")
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_200, value_201)
                                _stmt_stack[-1].append(value_202)
                                local_t2p_l106_ce297db04e_202 = value_202
                                _roots.scopes[-1].append(local_t2p_l106_ce297db04e_202)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_204 = local_t2p_l83_8862fa430a_0.get()
                                local_t2p_l107_4e12ac27c8_204 = value_204
                                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_204)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_206 = local_t2p_l84_b80febd6a6_1.get()
                                    local_t2p_l108_d9cd7b3475_206 = value_206
                                    _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_206)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_208 = local_t2p_l106_ce297db04e_202
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = local_t2p_l107_4e12ac27c8_204
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = local_t2p_l108_d9cd7b3475_206
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(True)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_209, value_211, value_213, value_214)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_216 = local_t2p_l108_d9cd7b3475_206
                                value_217 = value_216
                            value_218 = _roots.keep(value_217)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_219 = local_t2p_l90_7eadb0def4_7.get()
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell("kind")
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_220, value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = "method"
                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_223, value_226)
                        value_228 = value_227
                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_228,))
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_230)
                        if value_231:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_232 = _Cell("inject")
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = _Cell(False)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_232, value_233)
                                    _stmt_stack[-1].append(value_234)
                                    local_t2p_l109_9cb708f1bd_234 = _roots.bind(_Cell(value_234))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_236 = local_t2p_l109_9cb708f1bd_234.get()
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _Cell(value_236)
                                    _stmt_stack[-1].append(value_237)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_238():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_239 = local_t2p_l89_8ab40717a2_6.get()
                                                        local_t2p_l110_ea352cdc7a_239 = value_239
                                                        _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_239)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_241 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = _Cell(value_241)
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_242, value_243, value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = _Cell(value_245)
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = _Cell("decorator")
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_246, value_247)
                                                        _stmt_stack[-1].append(value_248)
                                                        local_t2p_l111_90fcc95819_248 = value_248
                                                        _roots.scopes[-1].append(local_t2p_l111_90fcc95819_248)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_250 = local_t2p_l110_ea352cdc7a_239
                                                            value_251 = _Cell(value_250)
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = local_t2p_l111_90fcc95819_248
                                                            value_253 = _Cell(value_252)
                                                            _stmt_stack[-1].append(value_253)
                                                            value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_251, value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            local_t2p_l112_d2555c70f0_254 = value_254
                                                            _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_254)
                                                        value_256 = local_t2p_l112_d2555c70f0_254
                                                        value_257 = value_256.tag
                                                        value_258 = value_257 == 0
                                                        value_259 = value_258
                                                        if not value_258:
                                                            value_260 = local_t2p_l112_d2555c70f0_254
                                                            value_261 = value_260.tag
                                                            value_262 = value_261 == 1
                                                            value_259 = value_262
                                                        if value_259:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_264 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_264)
                                                                            local_t2p_l113_2af19f2002_264 = value_264
                                                                            _roots.scopes[-1].append(local_t2p_l113_2af19f2002_264)
                                                                        value_266 = local_t2p_l113_2af19f2002_264
                                                                        value_267 = value_266
                                                                    local_t2p_l114_c1b047f1d0_267 = value_267
                                                                    _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_267)
                                                                with _roots.heap.statement_context:
                                                                    value_269 = local_t2p_l110_ea352cdc7a_239
                                                                    value_270 = _Cell(value_269)
                                                                    _stmt_stack[-1].append(value_270)
                                                                    value_271 = local_t2p_l111_90fcc95819_248
                                                                    value_272 = _Cell(value_271)
                                                                    _stmt_stack[-1].append(value_272)
                                                                    value_273 = local_t2p_l114_c1b047f1d0_267
                                                                    value_274 = _Cell(value_273)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_275)
                                                                    value_276 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_270, value_272, value_274, value_275)
                                                                value_277 = local_t2p_l114_c1b047f1d0_267
                                                                value_278 = value_277
                                                            value_263 = value_278
                                                        else:
                                                            value_279 = local_t2p_l112_d2555c70f0_254
                                                            value_263 = value_279
                                                        value_280 = _roots.keep(value_263)
                                                    value_281 = _roots.keep(value_280)
                                                return value_281
                                            value_282 = _roots.keep(value_238())
                                            local_t2p_l115_7d3eede67d_282 = _roots.bind(_Cell(value_282))
                                        try:
                                            value_284 = "inject"
                                            value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                                            local_t2p_l116_1b5eaeac14_285 = _roots.bind(_Cell(value_285))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_287():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_288 = local_t2p_l115_7d3eede67d_282.get()
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = _Cell(value_288)
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = local_t2p_l116_1b5eaeac14_285.get()
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = _Cell(value_290)
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_289, value_291)
                                                    _stmt_stack[-1].append(value_292)
                                                    local_t2p_l117_eddef7ff3e_292 = value_292
                                                    _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_292)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_294 = local_t2p_l117_eddef7ff3e_292
                                                value_295 = value_294.tag
                                                value_296 = value_295 == 0
                                                value_297 = value_296
                                                if not value_296:
                                                    value_298 = local_t2p_l117_eddef7ff3e_292
                                                    value_299 = value_298.tag
                                                    value_300 = value_299 == 1
                                                    value_297 = value_300
                                                if value_297:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_302 = _Cell("Object")
                                                                    _stmt_stack[-1].append(value_302)
                                                                    value_303 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_303)
                                                                    value_304 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_302, value_303)
                                                                    _stmt_stack[-1].append(value_304)
                                                                    local_t2p_l118_0f6ac37989_304 = value_304
                                                                    _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_304)
                                                                with _roots.heap.statement_context:
                                                                    value_306 = local_t2p_l118_0f6ac37989_304
                                                                    value_307 = _Cell(value_306)
                                                                    _stmt_stack[-1].append(value_307)
                                                                    value_308 = "create"
                                                                    value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                                                                    _stmt_stack[-1].append(value_309)
                                                                    value_310 = _Cell(value_309)
                                                                    _stmt_stack[-1].append(value_310)
                                                                    value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_307, value_310)
                                                                    _stmt_stack[-1].append(value_311)
                                                                    local_t2p_l119_ee62bc8e3f_311 = value_311
                                                                    _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_311)
                                                                with _roots.heap.statement_context:
                                                                    value_313 = local_t2p_l118_0f6ac37989_304
                                                                    value_314 = _Cell(value_313)
                                                                    _stmt_stack[-1].append(value_314)
                                                                    value_315 = local_t2p_l119_ee62bc8e3f_311
                                                                    value_316 = _Cell(value_315)
                                                                    _stmt_stack[-1].append(value_316)
                                                                    value_317 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_314, value_316)
                                                                    _stmt_stack[-1].append(value_317)
                                                                    local_t2p_l120_83e9545801_317 = value_317
                                                                    _roots.scopes[-1].append(local_t2p_l120_83e9545801_317)
                                                                value_319 = local_t2p_l120_83e9545801_317
                                                                value_320 = _Cell(value_319)
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = local_t2p_l118_0f6ac37989_304
                                                                value_322 = _Cell(value_321)
                                                                _stmt_stack[-1].append(value_322)
                                                                value_323 = local_t2p_l119_ee62bc8e3f_311
                                                                value_324 = _Cell(value_323)
                                                                _stmt_stack[-1].append(value_324)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        value_326 = _Cell(value_325)
                                                                        value_327 = _Vector([value_326], 1)
                                                                        local_t2p_l121_e79894b9e9_327 = _roots.bind(_Cell(value_327))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_329 = _roots.keep(local_t2p_l121_e79894b9e9_327)
                                                                    value_330 = value_329
                                                                value_331 = _Cell(value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_320, value_322, value_324, value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = value_332
                                                            local_t2p_l122_6062ad4e09_333 = value_333
                                                            _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_333)
                                                        with _roots.heap.statement_context:
                                                            value_335 = local_t2p_l115_7d3eede67d_282.get()
                                                            _stmt_stack[-1].append(value_335)
                                                            value_336 = _Cell(value_335)
                                                            _stmt_stack[-1].append(value_336)
                                                            value_337 = local_t2p_l116_1b5eaeac14_285.get()
                                                            _stmt_stack[-1].append(value_337)
                                                            value_338 = _Cell(value_337)
                                                            _stmt_stack[-1].append(value_338)
                                                            value_339 = local_t2p_l122_6062ad4e09_333
                                                            value_340 = _Cell(value_339)
                                                            _stmt_stack[-1].append(value_340)
                                                            value_341 = _Cell(True)
                                                            _stmt_stack[-1].append(value_341)
                                                            value_342 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_336, value_338, value_340, value_341)
                                                        value_343 = local_t2p_l122_6062ad4e09_333
                                                        value_344 = value_343
                                                    value_301 = value_344
                                                else:
                                                    value_345 = local_t2p_l117_eddef7ff3e_292
                                                    value_301 = value_345
                                                value_346 = _roots.keep(value_301)
                                            return value_346
                                        value_347 = _roots.keep(value_287())
                                        value_348 = value_347
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_237, value_349)
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_351 = local_t2p_l109_9cb708f1bd_234.get()
                                            _stmt_stack[-1].append(value_351)
                                            value_352 = _Cell(value_351)
                                            _stmt_stack[-1].append(value_352)
                                            value_353 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_352)
                                            _stmt_stack[-1].append(value_353)
                                            local_t2p_l123_b768544202_353 = _roots.bind(_Cell(value_353))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_355 = local_t2p_l83_8862fa430a_0.get()
                                            local_t2p_l124_90f030d837_355 = _roots.bind(_Cell(value_355))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_357():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_358 = local_t2p_l84_b80febd6a6_1.get()
                                                    local_t2p_l125_dfc203f750_358 = value_358
                                                    _roots.scopes[-1].append(local_t2p_l125_dfc203f750_358)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_360 = local_t2p_l123_b768544202_353.get()
                                                    _stmt_stack[-1].append(value_360)
                                                    value_361 = _Cell(value_360)
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = local_t2p_l124_90f030d837_355.get()
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = _Cell(value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = local_t2p_l125_dfc203f750_358
                                                    value_365 = _Cell(value_364)
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = _Cell(True)
                                                    _stmt_stack[-1].append(value_366)
                                                    value_367 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_361, value_363, value_365, value_366)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_368 = local_t2p_l125_dfc203f750_358
                                                value_369 = value_368
                                            return value_369
                                        value_370 = _roots.keep(value_357())
                                        value_371 = value_370
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_372 = local_t2p_l90_7eadb0def4_7.get()
                                            local_t2p_l126_a538c967b7_372 = value_372
                                            _roots.scopes[-1].append(local_t2p_l126_a538c967b7_372)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_374 = local_t2p_l126_a538c967b7_372
                                            value_375 = _Cell(value_374)
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = "addInitializer"
                                            value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_376,))
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = _Cell(value_377)
                                            _stmt_stack[-1].append(value_378)
                                            value_379 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_375, value_378)
                                            _stmt_stack[-1].append(value_379)
                                            local_t2p_l127_ca7e0756c7_379 = value_379
                                            _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_379)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_381 = local_t2p_l126_a538c967b7_372
                                            value_382 = _Cell(value_381)
                                            _stmt_stack[-1].append(value_382)
                                            value_383 = local_t2p_l127_ca7e0756c7_379
                                            value_384 = _Cell(value_383)
                                            _stmt_stack[-1].append(value_384)
                                            value_385 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_382, value_384)
                                            _stmt_stack[-1].append(value_385)
                                            local_t2p_l128_3a025aedb1_385 = value_385
                                            _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_385)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_387 = local_t2p_l128_3a025aedb1_385
                                        value_388 = _Cell(value_387)
                                        _stmt_stack[-1].append(value_388)
                                        value_389 = local_t2p_l126_a538c967b7_372
                                        value_390 = _Cell(value_389)
                                        _stmt_stack[-1].append(value_390)
                                        value_391 = local_t2p_l127_ca7e0756c7_379
                                        value_392 = _Cell(value_391)
                                        _stmt_stack[-1].append(value_392)
                                        def value_393():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_394 = _Cell("")
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = _Cell(0.0)
                                                    _stmt_stack[-1].append(value_395)
                                                    value_396 = _Cell("")
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = _Cell(True)
                                                    _stmt_stack[-1].append(value_397)
                                                    value_398 = _Cell(True)
                                                    _stmt_stack[-1].append(value_398)
                                                    value_399 = local_t2p_l89_8ab40717a2_6.get()
                                                    _stmt_stack[-1].append(value_399)
                                                    value_400 = _Cell(value_399)
                                                    _stmt_stack[-1].append(value_400)
                                                    value_401 = local_t2p_l109_9cb708f1bd_234.get()
                                                    _stmt_stack[-1].append(value_401)
                                                    value_402 = _Cell(value_401)
                                                    _stmt_stack[-1].append(value_402)
                                                    def value_403(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_404 = capture0.get()
                                                            value_405 = _storage._copy_e18b50ad06c684(value_404, True)
                                                            value_406 = _Cell(value_405)
                                                            value_407 = capture1.get()
                                                            value_408 = _Cell(value_407)
                                                            return value_403(value_406, value_408)
                                                        return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_2_e9e827c7ed), (state, capture0, capture1,))
                                                    value_409 = _roots.keep(value_403(value_400, value_402))
                                                    value_410 = _Cell(value_409)
                                                    _stmt_stack[-1].append(value_410)
                                                    value_411 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_394, value_395, value_396, value_397, value_398, value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    value_412 = _Cell(value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    value_413 = _roots.keep(_Vector([value_412], 1))
                                                    local_t2p_l129_56603719a4_413 = _roots.bind(_Cell(value_413))
                                                value_415 = _roots.keep(local_t2p_l129_56603719a4_413)
                                                value_416 = value_415
                                            return value_416
                                        value_417 = _roots.keep(value_393())
                                        value_418 = _Cell(value_417)
                                        _stmt_stack[-1].append(value_418)
                                        value_419 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_388, value_390, value_392, value_418)
                                        _stmt_stack[-1].append(value_419)
                                        value_420 = value_419
                        else:
                            _stmt_stack.append([])
                            try:
                                value_421 = _Cell("Error")
                                _stmt_stack[-1].append(value_421)
                                value_422 = _Cell(True)
                                _stmt_stack[-1].append(value_422)
                                value_423 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_421, value_422)
                                _stmt_stack[-1].append(value_423)
                                value_424 = _Cell(value_423)
                                _stmt_stack[-1].append(value_424)
                                with _roots.heap.scope_context:
                                    try:
                                        value_425 = "@Inject() can only be used on class or class methods"
                                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_425,))
                                        value_427 = _Cell(value_426)
                                        value_428 = _Vector([value_427], 1)
                                        local_t2p_l130_57da4bd172_428 = _roots.bind(_Cell(value_428))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_430 = _roots.keep(local_t2p_l130_57da4bd172_428)
                                    value_431 = value_430
                                value_432 = _Cell(value_431)
                                _stmt_stack[-1].append(value_432)
                                value_433 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_424, value_432)
                                _stmt_stack[-1].append(value_433)
                                raise _Thrown("_exception_e18b50ad06c684", value_433, True)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_434)
                raise _Return(value_434)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l136_ae846fa7aa_5):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_be713d491d = True
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l136_ae846fa7aa_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l131_8161343142_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l132_5f21fb8a24_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l136_ae846fa7aa_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l133_93c8fd8dd5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l134_a802cd0be7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l135_096085a258_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l136_ae846fa7aa_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l136_ae846fa7aa_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_vendor_cordis_src_registry_ts_t2p_fn_153_1a53b60602(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2, local_t2p_l140_e536a2cffc_3):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4 = True
    with state._heap.frame(state, (local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2, local_t2p_l140_e536a2cffc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l138_ca7e7b6362_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l140_e536a2cffc_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l137_81d478ef98_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l140_e536a2cffc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l140_e536a2cffc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_cordis_src_registry_ts_Inject_141_2ff3e7c425(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03(state, local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, local_t2p_l143_6d81c35155_2, local_t2p_l144_afba9a0f90_3, local_t2p_l145_0cd52f4c23_4, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03 = True
    with state._heap.frame(state, (local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, local_t2p_l143_6d81c35155_2, local_t2p_l144_afba9a0f90_3, local_t2p_l145_0cd52f4c23_4, local_t2p_l146_e0c98ecf34_5, local_t2p_l147_f90dc91665_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l147_f90dc91665_6.get()
                        local_t2p_l148_6d4368a803_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l148_6d4368a803_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l148_6d4368a803_8
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
                    if value_12:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = _Cell("Object")
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(True)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_14, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l149_a3697c3e83_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l149_a3697c3e83_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = "create"
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l150_e87f8ce08f_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l149_a3697c3e83_16
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l150_e87f8ce08f_23
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l151_9fc4f6207a_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = local_t2p_l151_9fc4f6207a_29
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l149_a3697c3e83_16
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l150_e87f8ce08f_23
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    value_38 = _Cell(value_37)
                                    value_39 = _Vector([value_38], 1)
                                    local_t2p_l152_3241db987f_39 = _roots.bind(_Cell(value_39))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = _roots.keep(local_t2p_l152_3241db987f_39)
                                value_42 = value_41
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = value_44
                        value_13 = value_45
                    else:
                        value_46 = local_t2p_l148_6d4368a803_8
                        value_13 = value_46
                    value_47 = _roots.keep(value_13)
                local_t2p_l153_32630c5be0_47 = _roots.bind(_Cell(value_47))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l146_e0c98ecf34_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                value_52 = not (value_51)
                value_53 = value_52
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l153_32630c5be0_47.get()
                        _stmt_stack[-1].append(value_57)
                        raise _Return(value_57)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_58 = _Cell("Array")
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l154_d6377fcd0c_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l154_d6377fcd0c_60
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = "isArray"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l155_a896252f35_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l154_d6377fcd0c_60
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l155_a896252f35_67
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l156_cfe87aebb9_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l156_cfe87aebb9_73
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l154_d6377fcd0c_60
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l155_a896252f35_67
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    with _roots.heap.scope_context:
                        try:
                            value_81 = local_t2p_l146_e0c98ecf34_5.get()
                            value_82 = _Cell(value_81)
                            value_83 = _Vector([value_82], 1)
                            local_t2p_l157_50fb04dc1b_83 = _roots.bind(_Cell(value_83))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_85 = _roots.keep(local_t2p_l157_50fb04dc1b_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_90)
                if value_91:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_92 = local_t2p_l146_e0c98ecf34_5.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_93)
                                _stmt_stack[-1].append(value_94)
                                local_t2p_l158_d72a5b5a82_94 = _roots.bind(_Cell(value_94))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l158_d72a5b5a82_94.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(0.0)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_97, value_98)
                                local_t2p_l159_6525af1b89_99 = value_99
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_101 = None
                                try:
                                    try:
                                        def value_103():
                                            nonlocal local_t2p_l159_6525af1b89_99
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_104 = local_t2p_l159_6525af1b89_99
                                                        value_105 = value_104 >= 0.0
                                                        value_106 = value_105
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_106:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_107 = local_t2p_l158_d72a5b5a82_94.get()
                                                                _stmt_stack[-1].append(value_107)
                                                                value_108 = _Cell(value_107)
                                                                _stmt_stack[-1].append(value_108)
                                                                value_109 = local_t2p_l159_6525af1b89_99
                                                                value_110 = _Cell(value_109)
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_108, value_110)
                                                                _stmt_stack[-1].append(value_111)
                                                                local_t2p_l160_dba3228c45_111 = value_111
                                                                _roots.scopes[-1].append(local_t2p_l160_dba3228c45_111)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_113 = local_t2p_l153_32630c5be0_47.get()
                                                                        local_t2p_l161_56399994a4_113 = value_113
                                                                        _roots.scopes[-1].append(local_t2p_l161_56399994a4_113)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_115 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = _Cell(value_115)
                                                                        _stmt_stack[-1].append(value_116)
                                                                        value_117 = _Cell("normalizeServiceName")
                                                                        _stmt_stack[-1].append(value_117)
                                                                        value_118 = _Cell("normalizeServiceName")
                                                                        _stmt_stack[-1].append(value_118)
                                                                        value_119 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_116, value_117, value_118)
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = _Cell(value_119)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = _Cell(value_121)
                                                                        _stmt_stack[-1].append(value_122)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_123 = local_t2p_l160_dba3228c45_111
                                                                                value_124 = _Cell(value_123)
                                                                                value_125 = _Vector([value_124], 1)
                                                                                local_t2p_l162_8080691cd2_125 = _roots.bind(_Cell(value_125))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_127 = _roots.keep(local_t2p_l162_8080691cd2_125)
                                                                            value_128 = value_127
                                                                        value_129 = _Cell(value_128)
                                                                        _stmt_stack[-1].append(value_129)
                                                                        value_130 = _Cell("normalizeServiceName")
                                                                        _stmt_stack[-1].append(value_130)
                                                                        value_131 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_120, value_122, value_129, value_130, value_131)
                                                                        _stmt_stack[-1].append(value_132)
                                                                        local_t2p_l163_2b47db7f96_132 = value_132
                                                                        _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_132)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                            local_t2p_l164_eedf7b2887_134 = value_134
                                                                            _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_134)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_136 = local_t2p_l161_56399994a4_113
                                                                            value_137 = _Cell(value_136)
                                                                            _stmt_stack[-1].append(value_137)
                                                                            value_138 = local_t2p_l163_2b47db7f96_132
                                                                            value_139 = _Cell(value_138)
                                                                            _stmt_stack[-1].append(value_139)
                                                                            value_140 = local_t2p_l164_eedf7b2887_134
                                                                            value_141 = _Cell(value_140)
                                                                            _stmt_stack[-1].append(value_141)
                                                                            value_142 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_142)
                                                                            value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_137, value_139, value_141, value_142)
                                                                        value_144 = local_t2p_l164_eedf7b2887_134
                                                                        value_145 = value_144
                                                                    value_146 = _roots.keep(value_145)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_147 = local_t2p_l158_d72a5b5a82_94.get()
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = _Cell(value_147)
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = local_t2p_l159_6525af1b89_99
                                                            value_150 = value_149 + 1.0
                                                            value_151 = _Cell(value_150)
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_148, value_151)
                                                            local_t2p_l159_6525af1b89_99 = value_152
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_103()
                                    except _Thrown as value_102:
                                        if value_102.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l165_e9f40e69ab_152 = _roots.bind(_Cell(value_102.value))
                                                with _roots.heap.statement_context:
                                                    value_154 = None
                                                    try:
                                                        try:
                                                            def value_156():
                                                                nonlocal local_t2p_l159_6525af1b89_99
                                                                with _roots.heap.statement_context:
                                                                    value_157 = local_t2p_l158_d72a5b5a82_94.get()
                                                                    _stmt_stack[-1].append(value_157)
                                                                    value_158 = _Cell(value_157)
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_158)
                                                            value_156()
                                                        except _Thrown as value_155:
                                                            if value_155.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l166_17780fbaaa_159 = _roots.bind(_Cell(value_155.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_155:
                                                        value_154 = value_155
                                                    if not isinstance(value_154, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_154):
                                                                pass
                                                        except BaseException as value_155:
                                                            value_154 = value_155
                                                    if value_154 is not None:
                                                        raise value_154
                                                _stmt_stack.append([])
                                                try:
                                                    value_161 = local_t2p_l165_e9f40e69ab_152.get()
                                                    _stmt_stack[-1].append(value_161)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_161, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_102:
                                    value_101 = value_102
                                if not isinstance(value_101, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_101):
                                            def value_162():
                                                nonlocal local_t2p_l159_6525af1b89_99
                                                _stmt_stack.append([])
                                                try:
                                                    value_163 = local_t2p_l158_d72a5b5a82_94.get()
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = _Cell(value_163)
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_164)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_162()
                                    except BaseException as value_102:
                                        value_101 = value_102
                                if value_101 is not None:
                                    raise value_101
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_166 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(True)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_166, value_167)
                                _stmt_stack[-1].append(value_168)
                                local_t2p_l167_539316a31d_168 = value_168
                                _roots.scopes[-1].append(local_t2p_l167_539316a31d_168)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_170 = local_t2p_l167_539316a31d_168
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = "has"
                                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_171, value_174)
                                _stmt_stack[-1].append(value_175)
                                local_t2p_l168_b0cb593167_175 = value_175
                                _roots.scopes[-1].append(local_t2p_l168_b0cb593167_175)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l167_539316a31d_168
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = local_t2p_l168_b0cb593167_175
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_178, value_180)
                                _stmt_stack[-1].append(value_181)
                                local_t2p_l169_cfb1510321_181 = value_181
                                _roots.scopes[-1].append(local_t2p_l169_cfb1510321_181)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = local_t2p_l169_cfb1510321_181
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l167_539316a31d_168
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = local_t2p_l168_b0cb593167_175
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l146_e0c98ecf34_5.get()
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_192, value_193, value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell("checkProto")
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_196, value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _roots.keep(_Vector([value_190, value_199], 2))
                                    local_t2p_l170_ee05324780_200 = _roots.bind(_Cell(value_200))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_202 = _roots.keep(local_t2p_l170_ee05324780_200)
                                value_203 = value_202
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_184, value_186, value_188, value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = value_205
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_207)
                        if value_208:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_209 = _Cell("Object")
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _Cell(True)
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_209, value_210)
                                        _stmt_stack[-1].append(value_211)
                                        local_t2p_l171_a234491217_211 = value_211
                                        _roots.scopes[-1].append(local_t2p_l171_a234491217_211)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_213 = local_t2p_l171_a234491217_211
                                        value_214 = _Cell(value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = "assign"
                                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _Cell(value_216)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_214, value_217)
                                        _stmt_stack[-1].append(value_218)
                                        local_t2p_l172_329f1406cf_218 = value_218
                                        _roots.scopes[-1].append(local_t2p_l172_329f1406cf_218)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_220 = local_t2p_l171_a234491217_211
                                        value_221 = _Cell(value_220)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = local_t2p_l172_329f1406cf_218
                                        value_223 = _Cell(value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_221, value_223)
                                        _stmt_stack[-1].append(value_224)
                                        local_t2p_l173_06567c6827_224 = value_224
                                        _roots.scopes[-1].append(local_t2p_l173_06567c6827_224)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_226 = local_t2p_l173_06567c6827_224
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = local_t2p_l171_a234491217_211
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = local_t2p_l172_329f1406cf_218
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_232 = local_t2p_l153_32630c5be0_47.get()
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = _Cell(value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = local_t2p_l141_870182163f_0.get()
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = _Cell(value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell(value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            def value_240():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_241 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_241)
                                                                value_242 = _Cell(True)
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_241, value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                local_t2p_l174_40543aba3e_243 = value_243
                                                                _roots.scopes[-1].append(local_t2p_l174_40543aba3e_243)
                                                            with _roots.heap.statement_context:
                                                                value_245 = local_t2p_l174_40543aba3e_243
                                                                value_246 = _Cell(value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = "getPrototypeOf"
                                                                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = _Cell(value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_246, value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                local_t2p_l175_9a4619eb6b_250 = value_250
                                                                _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_250)
                                                            with _roots.heap.statement_context:
                                                                value_252 = local_t2p_l174_40543aba3e_243
                                                                value_253 = _Cell(value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = local_t2p_l175_9a4619eb6b_250
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_253, value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                local_t2p_l176_e12fe5541c_256 = value_256
                                                                _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_256)
                                                            value_258 = local_t2p_l176_e12fe5541c_256
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = local_t2p_l174_40543aba3e_243
                                                            value_261 = _Cell(value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = local_t2p_l175_9a4619eb6b_250
                                                            value_263 = _Cell(value_262)
                                                            _stmt_stack[-1].append(value_263)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_264 = local_t2p_l146_e0c98ecf34_5.get()
                                                                    value_265 = _Cell(value_264)
                                                                    value_266 = _Vector([value_265], 1)
                                                                    local_t2p_l177_6943ff4e80_266 = _roots.bind(_Cell(value_266))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_268 = _roots.keep(local_t2p_l177_6943ff4e80_266)
                                                                value_269 = value_268
                                                            value_270 = _Cell(value_269)
                                                            _stmt_stack[-1].append(value_270)
                                                            value_271 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_259, value_261, value_263, value_270)
                                                            _stmt_stack[-1].append(value_271)
                                                            value_272 = value_271
                                                        value_273 = _Cell(value_272)
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = _roots.keep(_Vector([value_273], 1))
                                                        local_t2p_l178_3fae759af4_274 = _roots.bind(_Cell(value_274))
                                                    value_276 = _roots.keep(local_t2p_l178_3fae759af4_274)
                                                    value_277 = value_276
                                                return value_277
                                            value_278 = _roots.keep(value_240())
                                            value_279 = _Cell(value_278)
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = _Cell("resolve")
                                            _stmt_stack[-1].append(value_280)
                                            value_281 = _Cell(True)
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_237, value_239, value_279, value_280, value_281)
                                            _stmt_stack[-1].append(value_282)
                                            value_283 = _Cell(value_282)
                                            _stmt_stack[-1].append(value_283)
                                            value_284 = _roots.keep(_Vector([value_233, value_283], 2))
                                            local_t2p_l179_3f91bb9e57_284 = _roots.bind(_Cell(value_284))
                                        value_286 = _roots.keep(local_t2p_l179_3f91bb9e57_284)
                                        value_287 = value_286
                                    value_288 = _Cell(value_287)
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_227, value_229, value_231, value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = value_289
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_291():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_292 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_292)
                                                    value_293 = _Cell(True)
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_292, value_293)
                                                    _stmt_stack[-1].append(value_294)
                                                    local_t2p_l180_1b5db7117d_294 = value_294
                                                    _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_294)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_296 = local_t2p_l180_1b5db7117d_294
                                                    value_297 = _Cell(value_296)
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = "keys"
                                                    value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = _Cell(value_299)
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_297, value_300)
                                                    _stmt_stack[-1].append(value_301)
                                                    local_t2p_l181_d33c509333_301 = value_301
                                                    _roots.scopes[-1].append(local_t2p_l181_d33c509333_301)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_303 = local_t2p_l180_1b5db7117d_294
                                                    value_304 = _Cell(value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = local_t2p_l181_d33c509333_301
                                                    value_306 = _Cell(value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_304, value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    local_t2p_l182_cadb927072_307 = value_307
                                                    _roots.scopes[-1].append(local_t2p_l182_cadb927072_307)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_309 = local_t2p_l182_cadb927072_307
                                                value_310 = _Cell(value_309)
                                                _stmt_stack[-1].append(value_310)
                                                value_311 = local_t2p_l180_1b5db7117d_294
                                                value_312 = _Cell(value_311)
                                                _stmt_stack[-1].append(value_312)
                                                value_313 = local_t2p_l181_d33c509333_301
                                                value_314 = _Cell(value_313)
                                                _stmt_stack[-1].append(value_314)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_315 = local_t2p_l146_e0c98ecf34_5.get()
                                                        value_316 = _Cell(value_315)
                                                        value_317 = _Vector([value_316], 1)
                                                        local_t2p_l183_c8ce4b4dfb_317 = _roots.bind(_Cell(value_317))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_319 = _roots.keep(local_t2p_l183_c8ce4b4dfb_317)
                                                    value_320 = value_319
                                                value_321 = _Cell(value_320)
                                                _stmt_stack[-1].append(value_321)
                                                value_322 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_310, value_312, value_314, value_321)
                                                _stmt_stack[-1].append(value_322)
                                                value_323 = value_322
                                            return value_323
                                        value_324 = _roots.keep(value_291())
                                        value_325 = _Cell(value_324)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_325)
                                        _stmt_stack[-1].append(value_326)
                                        local_t2p_l184_b59a86a168_326 = _roots.bind(_Cell(value_326))
                                    _stmt_stack.append([])
                                    try:
                                        value_328 = local_t2p_l184_b59a86a168_326.get()
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = _Cell(value_328)
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_329, value_330)
                                        local_t2p_l185_cf50a3ed13_331 = value_331
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_333 = None
                                        try:
                                            try:
                                                def value_335():
                                                    nonlocal local_t2p_l185_cf50a3ed13_331
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_336 = local_t2p_l185_cf50a3ed13_331
                                                                value_337 = value_336 >= 0.0
                                                                value_338 = value_337
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_338:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_339 = local_t2p_l184_b59a86a168_326.get()
                                                                    _stmt_stack[-1].append(value_339)
                                                                    value_340 = _Cell(value_339)
                                                                    _stmt_stack[-1].append(value_340)
                                                                    value_341 = local_t2p_l185_cf50a3ed13_331
                                                                    value_342 = _Cell(value_341)
                                                                    _stmt_stack[-1].append(value_342)
                                                                    value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_340, value_342)
                                                                    _stmt_stack[-1].append(value_343)
                                                                    value_344 = _Cell(value_343)
                                                                    _stmt_stack[-1].append(value_344)
                                                                    value_345 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_344)
                                                                    local_t2p_l186_9ff616a9ae_345 = value_345
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_347 = local_t2p_l153_32630c5be0_47.get()
                                                                            local_t2p_l187_a8ac76b31e_347 = value_347
                                                                            _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_347)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_349 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                            _stmt_stack[-1].append(value_349)
                                                                            value_350 = _Cell(value_349)
                                                                            _stmt_stack[-1].append(value_350)
                                                                            value_351 = _Cell("normalizeServiceName")
                                                                            _stmt_stack[-1].append(value_351)
                                                                            value_352 = _Cell("normalizeServiceName")
                                                                            _stmt_stack[-1].append(value_352)
                                                                            value_353 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_350, value_351, value_352)
                                                                            _stmt_stack[-1].append(value_353)
                                                                            value_354 = _Cell(value_353)
                                                                            _stmt_stack[-1].append(value_354)
                                                                            value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_355)
                                                                            value_356 = _Cell(value_355)
                                                                            _stmt_stack[-1].append(value_356)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_357 = local_t2p_l186_9ff616a9ae_345
                                                                                    value_358 = value_357
                                                                                    value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_358,))
                                                                                    value_360 = _Cell(value_359)
                                                                                    value_361 = _Vector([value_360], 1)
                                                                                    local_t2p_l188_42f5e9db0d_361 = _roots.bind(_Cell(value_361))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_363 = _roots.keep(local_t2p_l188_42f5e9db0d_361)
                                                                                value_364 = value_363
                                                                            value_365 = _Cell(value_364)
                                                                            _stmt_stack[-1].append(value_365)
                                                                            value_366 = _Cell("normalizeServiceName")
                                                                            _stmt_stack[-1].append(value_366)
                                                                            value_367 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_367)
                                                                            value_368 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_354, value_356, value_365, value_366, value_367)
                                                                            _stmt_stack[-1].append(value_368)
                                                                            local_t2p_l189_8a5c294126_368 = value_368
                                                                            _roots.scopes[-1].append(local_t2p_l189_8a5c294126_368)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_370 = local_t2p_l146_e0c98ecf34_5.get()
                                                                                        _stmt_stack[-1].append(value_370)
                                                                                        value_371 = _Cell(value_370)
                                                                                        _stmt_stack[-1].append(value_371)
                                                                                        value_372 = local_t2p_l186_9ff616a9ae_345
                                                                                        value_373 = value_372
                                                                                        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                                                                                        _stmt_stack[-1].append(value_374)
                                                                                        value_375 = _Cell(value_374)
                                                                                        _stmt_stack[-1].append(value_375)
                                                                                        value_376 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_371, value_375)
                                                                                        _stmt_stack[-1].append(value_376)
                                                                                        local_t2p_l190_f685e4f0ec_376 = value_376
                                                                                        _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_376)
                                                                                    value_378 = local_t2p_l190_f685e4f0ec_376
                                                                                    value_379 = value_378.tag
                                                                                    value_380 = value_379 == 0
                                                                                    value_381 = value_380
                                                                                    if not value_380:
                                                                                        value_382 = local_t2p_l190_f685e4f0ec_376
                                                                                        value_383 = value_382.tag
                                                                                        value_384 = value_383 == 1
                                                                                        value_381 = value_384
                                                                                    if value_381:
                                                                                        value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                        _stmt_stack[-1].append(value_386)
                                                                                        value_385 = value_386
                                                                                    else:
                                                                                        value_387 = local_t2p_l190_f685e4f0ec_376
                                                                                        value_385 = value_387
                                                                                    value_388 = _roots.keep(value_385)
                                                                                local_t2p_l191_cb775d94fb_388 = value_388
                                                                                _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_388)
                                                                            with _roots.heap.statement_context:
                                                                                value_390 = local_t2p_l187_a8ac76b31e_347
                                                                                value_391 = _Cell(value_390)
                                                                                _stmt_stack[-1].append(value_391)
                                                                                value_392 = local_t2p_l189_8a5c294126_368
                                                                                value_393 = _Cell(value_392)
                                                                                _stmt_stack[-1].append(value_393)
                                                                                value_394 = local_t2p_l191_cb775d94fb_388
                                                                                value_395 = _Cell(value_394)
                                                                                _stmt_stack[-1].append(value_395)
                                                                                value_396 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_396)
                                                                                value_397 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_391, value_393, value_395, value_396)
                                                                            value_398 = local_t2p_l191_cb775d94fb_388
                                                                            value_399 = value_398
                                                                        value_400 = _roots.keep(value_399)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_401 = local_t2p_l184_b59a86a168_326.get()
                                                                    _stmt_stack[-1].append(value_401)
                                                                    value_402 = _Cell(value_401)
                                                                    _stmt_stack[-1].append(value_402)
                                                                    value_403 = local_t2p_l185_cf50a3ed13_331
                                                                    value_404 = value_403 + 1.0
                                                                    value_405 = _Cell(value_404)
                                                                    _stmt_stack[-1].append(value_405)
                                                                    value_406 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_402, value_405)
                                                                    local_t2p_l185_cf50a3ed13_331 = value_406
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_335()
                                            except _Thrown as value_334:
                                                if value_334.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l192_b4c235048b_406 = _roots.bind(_Cell(value_334.value))
                                                        with _roots.heap.statement_context:
                                                            value_408 = None
                                                            try:
                                                                try:
                                                                    def value_410():
                                                                        nonlocal local_t2p_l185_cf50a3ed13_331
                                                                        with _roots.heap.statement_context:
                                                                            value_411 = local_t2p_l184_b59a86a168_326.get()
                                                                            _stmt_stack[-1].append(value_411)
                                                                            value_412 = _Cell(value_411)
                                                                            _stmt_stack[-1].append(value_412)
                                                                            value_413 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_412)
                                                                    value_410()
                                                                except _Thrown as value_409:
                                                                    if value_409.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l193_447a231ebb_413 = _roots.bind(_Cell(value_409.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_409:
                                                                value_408 = value_409
                                                            if not isinstance(value_408, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_408):
                                                                        pass
                                                                except BaseException as value_409:
                                                                    value_408 = value_409
                                                            if value_408 is not None:
                                                                raise value_408
                                                        with _roots.heap.statement_context:
                                                            value_415 = local_t2p_l192_b4c235048b_406.get()
                                                            _stmt_stack[-1].append(value_415)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_415, True)
                                                else:
                                                    raise
                                        except BaseException as value_334:
                                            value_333 = value_334
                                        if not isinstance(value_333, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_333):
                                                    def value_416():
                                                        nonlocal local_t2p_l185_cf50a3ed13_331
                                                        with _roots.heap.statement_context:
                                                            value_417 = local_t2p_l184_b59a86a168_326.get()
                                                            _stmt_stack[-1].append(value_417)
                                                            value_418 = _Cell(value_417)
                                                            _stmt_stack[-1].append(value_418)
                                                            value_419 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_418)
                                                    value_416()
                                            except BaseException as value_334:
                                                value_333 = value_334
                                        if value_333 is not None:
                                            raise value_333
                        else:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_420():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_421 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_421)
                                                    value_422 = _Cell(True)
                                                    _stmt_stack[-1].append(value_422)
                                                    value_423 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_421, value_422)
                                                    _stmt_stack[-1].append(value_423)
                                                    local_t2p_l194_cfeac37c04_423 = value_423
                                                    _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_423)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_425 = local_t2p_l194_cfeac37c04_423
                                                    value_426 = _Cell(value_425)
                                                    _stmt_stack[-1].append(value_426)
                                                    value_427 = "keys"
                                                    value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
                                                    _stmt_stack[-1].append(value_428)
                                                    value_429 = _Cell(value_428)
                                                    _stmt_stack[-1].append(value_429)
                                                    value_430 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_426, value_429)
                                                    _stmt_stack[-1].append(value_430)
                                                    local_t2p_l195_c327a541d6_430 = value_430
                                                    _roots.scopes[-1].append(local_t2p_l195_c327a541d6_430)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_432 = local_t2p_l194_cfeac37c04_423
                                                    value_433 = _Cell(value_432)
                                                    _stmt_stack[-1].append(value_433)
                                                    value_434 = local_t2p_l195_c327a541d6_430
                                                    value_435 = _Cell(value_434)
                                                    _stmt_stack[-1].append(value_435)
                                                    value_436 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_433, value_435)
                                                    _stmt_stack[-1].append(value_436)
                                                    local_t2p_l196_c7afb23433_436 = value_436
                                                    _roots.scopes[-1].append(local_t2p_l196_c7afb23433_436)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_438 = local_t2p_l196_c7afb23433_436
                                                value_439 = _Cell(value_438)
                                                _stmt_stack[-1].append(value_439)
                                                value_440 = local_t2p_l194_cfeac37c04_423
                                                value_441 = _Cell(value_440)
                                                _stmt_stack[-1].append(value_441)
                                                value_442 = local_t2p_l195_c327a541d6_430
                                                value_443 = _Cell(value_442)
                                                _stmt_stack[-1].append(value_443)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_444 = local_t2p_l146_e0c98ecf34_5.get()
                                                        value_445 = _Cell(value_444)
                                                        value_446 = _Vector([value_445], 1)
                                                        local_t2p_l197_205f8a75d2_446 = _roots.bind(_Cell(value_446))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_448 = _roots.keep(local_t2p_l197_205f8a75d2_446)
                                                    value_449 = value_448
                                                value_450 = _Cell(value_449)
                                                _stmt_stack[-1].append(value_450)
                                                value_451 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_439, value_441, value_443, value_450)
                                                _stmt_stack[-1].append(value_451)
                                                value_452 = value_451
                                            return value_452
                                        value_453 = _roots.keep(value_420())
                                        value_454 = _Cell(value_453)
                                        _stmt_stack[-1].append(value_454)
                                        value_455 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_454)
                                        _stmt_stack[-1].append(value_455)
                                        local_t2p_l198_da5bf2b888_455 = _roots.bind(_Cell(value_455))
                                    _stmt_stack.append([])
                                    try:
                                        value_457 = local_t2p_l198_da5bf2b888_455.get()
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = _Cell(value_457)
                                        _stmt_stack[-1].append(value_458)
                                        value_459 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_459)
                                        value_460 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_458, value_459)
                                        local_t2p_l199_7c77063e68_460 = value_460
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_462 = None
                                        try:
                                            try:
                                                def value_464():
                                                    nonlocal local_t2p_l199_7c77063e68_460
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_465 = local_t2p_l199_7c77063e68_460
                                                                value_466 = value_465 >= 0.0
                                                                value_467 = value_466
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_467:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_468 = local_t2p_l198_da5bf2b888_455.get()
                                                                    _stmt_stack[-1].append(value_468)
                                                                    value_469 = _Cell(value_468)
                                                                    _stmt_stack[-1].append(value_469)
                                                                    value_470 = local_t2p_l199_7c77063e68_460
                                                                    value_471 = _Cell(value_470)
                                                                    _stmt_stack[-1].append(value_471)
                                                                    value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_469, value_471)
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = _Cell(value_472)
                                                                    _stmt_stack[-1].append(value_473)
                                                                    value_474 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_473)
                                                                    local_t2p_l200_41909c15b8_474 = value_474
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_476 = local_t2p_l153_32630c5be0_47.get()
                                                                            local_t2p_l201_6cec617665_476 = value_476
                                                                            _roots.scopes[-1].append(local_t2p_l201_6cec617665_476)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_478 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                            _stmt_stack[-1].append(value_478)
                                                                            value_479 = _Cell(value_478)
                                                                            _stmt_stack[-1].append(value_479)
                                                                            value_480 = _Cell("normalizeServiceName")
                                                                            _stmt_stack[-1].append(value_480)
                                                                            value_481 = _Cell("normalizeServiceName")
                                                                            _stmt_stack[-1].append(value_481)
                                                                            value_482 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_479, value_480, value_481)
                                                                            _stmt_stack[-1].append(value_482)
                                                                            value_483 = _Cell(value_482)
                                                                            _stmt_stack[-1].append(value_483)
                                                                            value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_484)
                                                                            value_485 = _Cell(value_484)
                                                                            _stmt_stack[-1].append(value_485)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_486 = local_t2p_l200_41909c15b8_474
                                                                                    value_487 = value_486
                                                                                    value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_487,))
                                                                                    value_489 = _Cell(value_488)
                                                                                    value_490 = _Vector([value_489], 1)
                                                                                    local_t2p_l202_29620d5fd4_490 = _roots.bind(_Cell(value_490))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_492 = _roots.keep(local_t2p_l202_29620d5fd4_490)
                                                                                value_493 = value_492
                                                                            value_494 = _Cell(value_493)
                                                                            _stmt_stack[-1].append(value_494)
                                                                            value_495 = _Cell("normalizeServiceName")
                                                                            _stmt_stack[-1].append(value_495)
                                                                            value_496 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_496)
                                                                            value_497 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_483, value_485, value_494, value_495, value_496)
                                                                            _stmt_stack[-1].append(value_497)
                                                                            local_t2p_l203_4e0e49947a_497 = value_497
                                                                            _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_497)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_499 = local_t2p_l146_e0c98ecf34_5.get()
                                                                                        _stmt_stack[-1].append(value_499)
                                                                                        value_500 = _Cell(value_499)
                                                                                        _stmt_stack[-1].append(value_500)
                                                                                        value_501 = local_t2p_l200_41909c15b8_474
                                                                                        value_502 = value_501
                                                                                        value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_502,))
                                                                                        _stmt_stack[-1].append(value_503)
                                                                                        value_504 = _Cell(value_503)
                                                                                        _stmt_stack[-1].append(value_504)
                                                                                        value_505 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_500, value_504)
                                                                                        _stmt_stack[-1].append(value_505)
                                                                                        local_t2p_l204_5d2babe075_505 = value_505
                                                                                        _roots.scopes[-1].append(local_t2p_l204_5d2babe075_505)
                                                                                    value_507 = local_t2p_l204_5d2babe075_505
                                                                                    value_508 = value_507.tag
                                                                                    value_509 = value_508 == 0
                                                                                    value_510 = value_509
                                                                                    if not value_509:
                                                                                        value_511 = local_t2p_l204_5d2babe075_505
                                                                                        value_512 = value_511.tag
                                                                                        value_513 = value_512 == 1
                                                                                        value_510 = value_513
                                                                                    if value_510:
                                                                                        value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                        _stmt_stack[-1].append(value_515)
                                                                                        value_514 = value_515
                                                                                    else:
                                                                                        value_516 = local_t2p_l204_5d2babe075_505
                                                                                        value_514 = value_516
                                                                                    value_517 = _roots.keep(value_514)
                                                                                local_t2p_l205_1523613f66_517 = value_517
                                                                                _roots.scopes[-1].append(local_t2p_l205_1523613f66_517)
                                                                            with _roots.heap.statement_context:
                                                                                value_519 = local_t2p_l201_6cec617665_476
                                                                                value_520 = _Cell(value_519)
                                                                                _stmt_stack[-1].append(value_520)
                                                                                value_521 = local_t2p_l203_4e0e49947a_497
                                                                                value_522 = _Cell(value_521)
                                                                                _stmt_stack[-1].append(value_522)
                                                                                value_523 = local_t2p_l205_1523613f66_517
                                                                                value_524 = _Cell(value_523)
                                                                                _stmt_stack[-1].append(value_524)
                                                                                value_525 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_525)
                                                                                value_526 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_520, value_522, value_524, value_525)
                                                                            value_527 = local_t2p_l205_1523613f66_517
                                                                            value_528 = value_527
                                                                        value_529 = _roots.keep(value_528)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_530 = local_t2p_l198_da5bf2b888_455.get()
                                                                    _stmt_stack[-1].append(value_530)
                                                                    value_531 = _Cell(value_530)
                                                                    _stmt_stack[-1].append(value_531)
                                                                    value_532 = local_t2p_l199_7c77063e68_460
                                                                    value_533 = value_532 + 1.0
                                                                    value_534 = _Cell(value_533)
                                                                    _stmt_stack[-1].append(value_534)
                                                                    value_535 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_531, value_534)
                                                                    local_t2p_l199_7c77063e68_460 = value_535
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_464()
                                            except _Thrown as value_463:
                                                if value_463.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l206_5d7f623191_535 = _roots.bind(_Cell(value_463.value))
                                                        with _roots.heap.statement_context:
                                                            value_537 = None
                                                            try:
                                                                try:
                                                                    def value_539():
                                                                        nonlocal local_t2p_l199_7c77063e68_460
                                                                        with _roots.heap.statement_context:
                                                                            value_540 = local_t2p_l198_da5bf2b888_455.get()
                                                                            _stmt_stack[-1].append(value_540)
                                                                            value_541 = _Cell(value_540)
                                                                            _stmt_stack[-1].append(value_541)
                                                                            value_542 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_541)
                                                                    value_539()
                                                                except _Thrown as value_538:
                                                                    if value_538.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l207_f203ca8f52_542 = _roots.bind(_Cell(value_538.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_538:
                                                                value_537 = value_538
                                                            if not isinstance(value_537, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_537):
                                                                        pass
                                                                except BaseException as value_538:
                                                                    value_537 = value_538
                                                            if value_537 is not None:
                                                                raise value_537
                                                        with _roots.heap.statement_context:
                                                            value_544 = local_t2p_l206_5d7f623191_535.get()
                                                            _stmt_stack[-1].append(value_544)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_544, True)
                                                else:
                                                    raise
                                        except BaseException as value_463:
                                            value_462 = value_463
                                        if not isinstance(value_462, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_462):
                                                    def value_545():
                                                        nonlocal local_t2p_l199_7c77063e68_460
                                                        with _roots.heap.statement_context:
                                                            value_546 = local_t2p_l198_da5bf2b888_455.get()
                                                            _stmt_stack[-1].append(value_546)
                                                            value_547 = _Cell(value_546)
                                                            _stmt_stack[-1].append(value_547)
                                                            value_548 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_547)
                                                    value_545()
                                            except BaseException as value_463:
                                                value_462 = value_463
                                        if value_462 is not None:
                                            raise value_462
            _stmt_stack.append([])
            try:
                value_549 = local_t2p_l153_32630c5be0_47.get()
                _stmt_stack[-1].append(value_549)
                raise _Return(value_549)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_550)
                raise _Return(value_550)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, local_t2p_l212_c44a312e45_4):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_2_e9ebbb2670 = True
    with state._heap.frame(state, (local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, local_t2p_l212_c44a312e45_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l208_22c452a454_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l212_c44a312e45_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l209_724b6680cc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l210_0f00f135c2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l211_804722c2e7_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l212_c44a312e45_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l212_c44a312e45_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_cordis_src_registry_ts_t2p_fn_290_b6115eec03(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe = False
def fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe = True
    with state._heap.frame(state, (local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l214_0cab2ba1c0_1.get()
                        local_t2p_l215_d22d0faa12_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_3)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_5 = "_counter"
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                        local_t2p_l216_8c17a7d239_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l215_d22d0faa12_3
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l216_8c17a7d239_6
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_9, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l217_b4ca42f6f8_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l217_b4ca42f6f8_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(1.0)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l218_d0778f7314_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l218_d0778f7314_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l215_d22d0faa12_3
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l216_8c17a7d239_6
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l218_d0778f7314_19
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(True)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_22, value_24, value_26, value_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l218_d0778f7314_19
                    value_30 = value_29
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
            try:
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_8_a6b4184f0f"
    with state._heap.frame(state, (local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l220_e44eb8cb0e_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_registry_ts_t2p_method_c59d6e5fbe(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae = False
def fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae(state, local_t2p_l222_6f0d581dde_0, local_t2p_l223_5ab93ccfa9_1):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae = True
    with state._heap.frame(state, (local_t2p_l222_6f0d581dde_0, local_t2p_l223_5ab93ccfa9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l223_5ab93ccfa9_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("_internal")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("size")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_8_3e14f779b3"
    with state._heap.frame(state, (local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l224_cf6aece5de_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l225_a8efe57cb0_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_registry_ts_t2p_method_10c449cbae(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c = False
def fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c = True
    with state._heap.frame(state, (local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l228_6a7fb1bc94_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l230_8e22a7c75d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l227_2d4d13c241_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l230_8e22a7c75d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cordis_src_registry_ts_isApplicab_acf7889cbd(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511(state, local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511 = True
    with state._heap.frame(state, (local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l233_e0ea624ee3_2.get()
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                            value_9 = value_8
                            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = "function"
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_14)
                            value_16 = value_15
                            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                            if value_19:
                                _stmt_stack.append([])
                                try:
                                    value_20 = local_t2p_l233_e0ea624ee3_2.get()
                                    _stmt_stack[-1].append(value_20)
                                    raise _Return(value_20)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_21 = _Cell("vendor_cordis_src_registry_ts:338")
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("isApplicable")
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(1.0)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(True)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(True)
                            _stmt_stack[-1].append(value_26)
                            def value_27():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_27()
                                return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_v_658bd7369c), (state, ))
                            value_28 = _roots.keep(value_27())
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_21, value_22, value_23, value_24, value_25, value_26, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            with _roots.heap.scope_context:
                                try:
                                    value_34 = local_t2p_l233_e0ea624ee3_2.get()
                                    value_35 = _Cell(value_34)
                                    value_36 = _Vector([value_35], 1)
                                    local_t2p_l234_99f8724dff_36 = _roots.bind(_Cell(value_36))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_38 = _roots.keep(local_t2p_l234_99f8724dff_36)
                                value_39 = value_38
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("isApplicable")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(True)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_31, value_33, value_40, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                            if value_45:
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l233_e0ea624ee3_2.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("apply")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    raise _Return(value_49)
                                except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_5:
                        if value_5.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l235_26c22d455c_49 = _roots.bind(_Cell(value_5.value))
                        else:
                            raise
                except BaseException as value_5:
                    value_4 = value_5
                if not isinstance(value_4, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_4):
                            pass
                    except BaseException as value_5:
                        value_4 = value_5
                if value_4 is not None:
                    raise value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_51)
                raise _Return(value_51)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_f5942ecc88 = True
    with state._heap.frame(state, (local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l236_fe30b3e5b5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l237_c486ecb3d7_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l238_82cc8a8f4f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_registry_ts_t2p_method_e89c43e511(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504(state, local_t2p_l239_4a1fc9c484_0, local_t2p_l240_b2de68daa3_1, local_t2p_l241_ea025e53d8_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504 = True
    with state._heap.frame(state, (local_t2p_l239_4a1fc9c484_0, local_t2p_l240_b2de68daa3_1, local_t2p_l241_ea025e53d8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("key")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l242_b6edf2537f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l242_b6edf2537f_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l240_b2de68daa3_1.get()
                        local_t2p_l243_ca8ea9adc4_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l243_ca8ea9adc4_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "resolve"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l244_a1c0e986e2_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l243_ca8ea9adc4_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l244_a1c0e986e2_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l245_2dbae27358_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l245_2dbae27358_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l245_2dbae27358_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l243_ca8ea9adc4_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l244_a1c0e986e2_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l241_ea025e53d8_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l246_0cb76d6b74_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l246_0cb76d6b74_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_42 = local_t2p_l242_b6edf2537f_6
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l247_8ba40fafca_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l247_8ba40fafca_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                    if value_48:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l240_b2de68daa3_1.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell("_internal")
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                _stmt_stack[-1].append(value_53)
                                local_t2p_l248_babe08786a_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l248_babe08786a_53)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l248_babe08786a_53
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = "get"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_56, value_59)
                                _stmt_stack[-1].append(value_60)
                                local_t2p_l249_fdaedc4341_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_60)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l248_babe08786a_53
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l249_fdaedc4341_60
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_63, value_65)
                                _stmt_stack[-1].append(value_66)
                                local_t2p_l250_56655f14ae_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l250_56655f14ae_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = local_t2p_l250_56655f14ae_66
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l248_babe08786a_53
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l249_fdaedc4341_60
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l242_b6edf2537f_6
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _roots.keep(_Vector([value_77], 1))
                                    local_t2p_l251_ee109d0e5e_78 = _roots.bind(_Cell(value_78))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_80 = _roots.keep(local_t2p_l251_ee109d0e5e_78)
                                value_81 = value_80
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_69, value_71, value_73, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = value_83
                        value_49 = value_84
                    else:
                        value_85 = local_t2p_l247_8ba40fafca_44
                        value_49 = value_85
                    value_86 = _roots.keep(value_49)
                _roots.operands[0].append(value_86)
                return value_86
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_87)
                return value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_8_5cb51755f4 = True
    with state._heap.frame(state, (local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l252_8ef0626be3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l253_976a7ba71d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l254_9eb1c5a67d_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_registry_ts_t2p_method_af8c7af504(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_9561733984 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_9561733984(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_9561733984"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9561733984, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9561733984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9561733984 = True
    with state._heap.frame(state, (local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("key")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l258_e93f55970c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l258_e93f55970c_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l258_e93f55970c_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l256_f6bd75e590_1.get()
                        local_t2p_l259_a965fa378c_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l259_a965fa378c_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "resolve"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l260_14554628c3_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l260_14554628c3_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l259_a965fa378c_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l260_14554628c3_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l261_2cf8e99793_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l261_2cf8e99793_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l259_a965fa378c_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l260_14554628c3_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l257_5f50f1db47_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l262_1a84a42345_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l262_1a84a42345_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_42 = local_t2p_l258_e93f55970c_6
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_45)
                        value_47 = not (value_46)
                        value_48 = value_47
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                        value_52 = not (value_51)
                        value_53 = value_52
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l263_8a9df07565_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l263_8a9df07565_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l263_8a9df07565_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                    if value_58:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l256_f6bd75e590_1.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell("_internal")
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                                _stmt_stack[-1].append(value_63)
                                local_t2p_l264_f5e4a8caf5_63 = value_63
                                _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_63)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l264_f5e4a8caf5_63
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = "has"
                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l265_b22032509d_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l265_b22032509d_70)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l264_f5e4a8caf5_63
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l265_b22032509d_70
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                _stmt_stack[-1].append(value_76)
                                local_t2p_l266_fee92970db_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l266_fee92970db_76)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = local_t2p_l266_fee92970db_76
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l264_f5e4a8caf5_63
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l265_b22032509d_70
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l258_e93f55970c_6
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _roots.keep(_Vector([value_87], 1))
                                    local_t2p_l267_652bd99482_88 = _roots.bind(_Cell(value_88))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = _roots.keep(local_t2p_l267_652bd99482_88)
                                value_91 = value_90
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = value_93
                        value_59 = value_94
                    else:
                        value_95 = local_t2p_l263_8a9df07565_54
                        value_59 = value_95
                    value_96 = _roots.keep(value_59)
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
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
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_97)
                return value_97
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf = False
def fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_6a7da09dbf = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l268_7121389634_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l269_2fffba3d24_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l270_e75ef8568a_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_registry_ts_t2p_method_9561733984(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a = False
def fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a = True
    with state._heap.frame(state, (local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("key")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l274_814c01004e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l274_814c01004e_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = _Cell("runtime")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l275_13f950b6f8_10 = value_10
                _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l274_814c01004e_6
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l272_de3e04135b_1.get()
                        local_t2p_l276_55f02fefb6_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l276_55f02fefb6_14)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l276_55f02fefb6_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "resolve"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l277_0aa4415d08_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l277_0aa4415d08_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l276_55f02fefb6_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l277_0aa4415d08_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l278_ed361bf816_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l278_ed361bf816_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l278_ed361bf816_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l276_55f02fefb6_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l277_0aa4415d08_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l273_599ca134c8_2.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l279_6d31a1df08_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l279_6d31a1df08_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l275_13f950b6f8_10
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l274_814c01004e_6
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l280_ccb2842d97_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l280_ccb2842d97_50
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_53)
                    if value_54:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l272_de3e04135b_1.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell("_internal")
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                                _stmt_stack[-1].append(value_59)
                                local_t2p_l281_864fd093f5_59 = value_59
                                _roots.scopes[-1].append(local_t2p_l281_864fd093f5_59)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l281_864fd093f5_59
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = "get"
                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                                _stmt_stack[-1].append(value_66)
                                local_t2p_l282_eccd916f33_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l282_eccd916f33_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_68 = local_t2p_l281_864fd093f5_59
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = local_t2p_l282_eccd916f33_66
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                                _stmt_stack[-1].append(value_72)
                                local_t2p_l283_a60f7df81f_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_74 = local_t2p_l283_a60f7df81f_72
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l281_864fd093f5_59
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l282_eccd916f33_66
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l274_814c01004e_6
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _roots.keep(_Vector([value_83], 1))
                                    local_t2p_l284_dfa7d30a39_84 = _roots.bind(_Cell(value_84))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = _roots.keep(local_t2p_l284_dfa7d30a39_84)
                                value_87 = value_86
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = value_89
                        value_55 = value_90
                    else:
                        value_91 = local_t2p_l280_ccb2842d97_50
                        value_55 = value_91
                    value_92 = _roots.keep(value_55)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l275_13f950b6f8_10
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_98)
                value_100 = not (value_99)
                value_101 = value_100
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                if value_104:
                    _stmt_stack.append([])
                    try:
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_105)
                        raise _Return(value_105)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_106 = local_t2p_l272_de3e04135b_1.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("_internal")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        local_t2p_l285_2425caa580_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l285_2425caa580_109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l285_2425caa580_109
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = "delete"
                        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_112, value_115)
                        _stmt_stack[-1].append(value_116)
                        local_t2p_l286_8dc26dbca8_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_116)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l285_2425caa580_109
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l286_8dc26dbca8_116
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_119, value_121)
                        _stmt_stack[-1].append(value_122)
                        local_t2p_l287_01dde00aec_122 = value_122
                        _roots.scopes[-1].append(local_t2p_l287_01dde00aec_122)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_124 = local_t2p_l287_01dde00aec_122
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l285_2425caa580_109
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = local_t2p_l286_8dc26dbca8_116
                    value_129 = _Cell(value_128)
                    _stmt_stack[-1].append(value_129)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_130 = local_t2p_l274_814c01004e_6
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _roots.keep(_Vector([value_133], 1))
                            local_t2p_l288_8122bdc4d3_134 = _roots.bind(_Cell(value_134))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_136 = _roots.keep(local_t2p_l288_8122bdc4d3_134)
                        value_137 = value_136
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_125, value_127, value_129, value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = value_139
            except (_Return, _Thrown) as _stmt_error:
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
                        value_141 = local_t2p_l275_13f950b6f8_10
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell("fibers")
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_147)
                        _stmt_stack[-1].append(value_148)
                        local_t2p_l289_4cb4af9464_148 = _roots.bind(_Cell(value_148))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l289_4cb4af9464_148.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(0.0)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_151, value_152)
                        local_t2p_l290_3751000242_153 = value_153
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_155 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_157 = local_t2p_l290_3751000242_153
                                            value_158 = value_157 >= 0.0
                                            value_159 = value_158
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_159:
                                            break
                                        try:
                                            def value_160():
                                                nonlocal local_t2p_l290_3751000242_153
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_161 = local_t2p_l289_4cb4af9464_148.get()
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l290_3751000242_153
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_162, value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        local_t2p_l291_5809a249c8_165 = value_165
                                                        _roots.scopes[-1].append(local_t2p_l291_5809a249c8_165)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_167 = local_t2p_l291_5809a249c8_165
                                                                local_t2p_l292_88a9b18506_167 = value_167
                                                                _roots.scopes[-1].append(local_t2p_l292_88a9b18506_167)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_169 = local_t2p_l292_88a9b18506_167
                                                                value_170 = _Cell(value_169)
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = "dispose"
                                                                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                                                                _stmt_stack[-1].append(value_172)
                                                                value_173 = _Cell(value_172)
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_170, value_173)
                                                                _stmt_stack[-1].append(value_174)
                                                                local_t2p_l293_f687b2b006_174 = value_174
                                                                _roots.scopes[-1].append(local_t2p_l293_f687b2b006_174)
                                                            with _roots.heap.statement_context:
                                                                value_176 = local_t2p_l292_88a9b18506_167
                                                                value_177 = _Cell(value_176)
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = local_t2p_l293_f687b2b006_174
                                                                value_179 = _Cell(value_178)
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_177, value_179)
                                                                _stmt_stack[-1].append(value_180)
                                                                local_t2p_l294_45012bf809_180 = value_180
                                                                _roots.scopes[-1].append(local_t2p_l294_45012bf809_180)
                                                            value_182 = local_t2p_l294_45012bf809_180
                                                            value_183 = _Cell(value_182)
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = local_t2p_l292_88a9b18506_167
                                                            value_185 = _Cell(value_184)
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = local_t2p_l293_f687b2b006_174
                                                            value_187 = _Cell(value_186)
                                                            _stmt_stack[-1].append(value_187)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_188 = _Vector([], 0)
                                                                    local_t2p_l295_2000fa4f39_188 = _roots.bind(_Cell(value_188))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_190 = _roots.keep(local_t2p_l295_2000fa4f39_188)
                                                                value_191 = value_190
                                                            value_192 = _Cell(value_191)
                                                            _stmt_stack[-1].append(value_192)
                                                            value_193 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_183, value_185, value_187, value_192)
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = value_193
                                            value_160()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_195():
                                                nonlocal local_t2p_l290_3751000242_153
                                                _stmt_stack.append([])
                                                try:
                                                    value_196 = local_t2p_l289_4cb4af9464_148.get()
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = local_t2p_l290_3751000242_153
                                                    value_199 = value_198 + 1.0
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_197, value_200)
                                                    local_t2p_l290_3751000242_153 = value_201
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_195()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_156:
                                if value_156.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l296_e9b6d1fa5b_201 = _roots.bind(_Cell(value_156.value))
                                        with _roots.heap.statement_context:
                                            value_203 = None
                                            try:
                                                try:
                                                    def value_205():
                                                        nonlocal local_t2p_l290_3751000242_153
                                                        with _roots.heap.statement_context:
                                                            value_206 = local_t2p_l289_4cb4af9464_148.get()
                                                            _stmt_stack[-1].append(value_206)
                                                            value_207 = _Cell(value_206)
                                                            _stmt_stack[-1].append(value_207)
                                                            value_208 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_207)
                                                    value_205()
                                                except _Thrown as value_204:
                                                    if value_204.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l297_2848b409cc_208 = _roots.bind(_Cell(value_204.value))
                                                    else:
                                                        raise
                                            except BaseException as value_204:
                                                value_203 = value_204
                                            if not isinstance(value_203, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_203):
                                                        pass
                                                except BaseException as value_204:
                                                    value_203 = value_204
                                            if value_203 is not None:
                                                raise value_203
                                        _stmt_stack.append([])
                                        try:
                                            value_210 = local_t2p_l296_e9b6d1fa5b_201.get()
                                            _stmt_stack[-1].append(value_210)
                                            raise _Thrown("_exception_e18b50ad06c684", value_210, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_156:
                            value_155 = value_156
                        if not isinstance(value_155, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_155):
                                    _stmt_stack.append([])
                                    try:
                                        value_211 = local_t2p_l289_4cb4af9464_148.get()
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _Cell(value_211)
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_212)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_156:
                                value_155 = value_156
                        if value_155 is not None:
                            raise value_155
            _stmt_stack.append([])
            try:
                value_214 = local_t2p_l275_13f950b6f8_10
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                _stmt_stack[-1].append(value_216)
                raise _Return(value_216)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_217)
                raise _Return(value_217)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a = False
def fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a(state, local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_9_c22e5eac9a = True
    with state._heap.frame(state, (local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l298_485020c907_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l299_75376850f1_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l300_5837fcac6d_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_registry_ts_t2p_method_9eda3dd63a(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd = False
def fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd = True
    with state._heap.frame(state, (local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l302_10e8864d93_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("_internal")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l303_3e82642130_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l303_3e82642130_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l303_3e82642130_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "keys"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l304_f7bf752b09_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l303_3e82642130_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l304_f7bf752b09_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l305_b60955803d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l305_b60955803d_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l305_b60955803d_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l303_3e82642130_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l304_f7bf752b09_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l306_e215249c92_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l306_e215249c92_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

def fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532(state, local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, local_t2p_l309_1a90556cb8_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_9_3fdc5b6532"
    with state._heap.frame(state, (local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, local_t2p_l309_1a90556cb8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l307_165bfd6498_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l308_3e54626ab3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_registry_ts_t2p_method_bcf3c51bcd(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec = False
def fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec = True
    with state._heap.frame(state, (local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l311_53ad2dc0e0_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("_internal")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l312_ab6f8b126c_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l312_ab6f8b126c_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "values"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l313_f74b5ddcdd_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l312_ab6f8b126c_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l313_f74b5ddcdd_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l314_1c638b37ab_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l314_1c638b37ab_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l314_1c638b37ab_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l312_ab6f8b126c_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l313_f74b5ddcdd_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l315_124c45f2b1_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l315_124c45f2b1_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

def fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_9_9ba4e6b2b7"
    with state._heap.frame(state, (local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l316_152145f1e3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l317_421895d534_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_registry_ts_t2p_method_6b530e4cec(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f = False
def fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f(state, local_t2p_l319_55f9447d0a_0, local_t2p_l320_011cf9de93_1):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f = True
    with state._heap.frame(state, (local_t2p_l319_55f9447d0a_0, local_t2p_l320_011cf9de93_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l320_011cf9de93_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("_internal")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l321_fbd27d887b_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l321_fbd27d887b_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "entries"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l322_de35ee4485_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l322_de35ee4485_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l321_fbd27d887b_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l322_de35ee4485_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l323_ed570822ba_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l323_ed570822ba_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l323_ed570822ba_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l321_fbd27d887b_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l322_de35ee4485_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l324_b4cf9a5979_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l324_b4cf9a5979_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

def fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_37d2cbf12d"
    with state._heap.frame(state, (local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l325_70cef00322_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l326_c078a6d1d4_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_registry_ts_t2p_method_f244b0681f(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994(state, local_t2p_l328_670452ffce_0, local_t2p_l329_66e44cccec_1, local_t2p_l330_a7a556d2e6_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994 = True
    with state._heap.frame(state, (local_t2p_l328_670452ffce_0, local_t2p_l329_66e44cccec_1, local_t2p_l330_a7a556d2e6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l329_66e44cccec_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("_internal")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l331_04a0b96ad3_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l331_04a0b96ad3_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "forEach"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l332_2e8e5cea2c_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l331_04a0b96ad3_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l332_2e8e5cea2c_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l333_c4a0bbdee7_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l333_c4a0bbdee7_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l331_04a0b96ad3_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l332_2e8e5cea2c_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l330_a7a556d2e6_2.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l334_b526001ead_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l334_b526001ead_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_b67985feaa = True
    with state._heap.frame(state, (local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l335_a902c26e78_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l336_38fbb941ca_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l337_e2a8cb9c5b_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_registry_ts_t2p_method_4075b47994(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b = False
def fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b(state, local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1, local_t2p_l340_8671252379_2, local_t2p_l341_e05c5baa67_3):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b = True
    with state._heap.frame(state, (local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1, local_t2p_l340_8671252379_2, local_t2p_l341_e05c5baa67_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l339_697156627f_1.get()
                        local_t2p_l342_b343c6b969_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l342_b343c6b969_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l342_b343c6b969_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "use"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l343_a5205c3b57_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l343_a5205c3b57_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l342_b343c6b969_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l343_a5205c3b57_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l344_14dfc5db96_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l344_14dfc5db96_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l344_14dfc5db96_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l342_b343c6b969_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l343_a5205c3b57_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_26)
                                    local_t2p_l345_3f7dd99a61_26 = value_26
                                    _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l345_3f7dd99a61_26
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("inject")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l340_8671252379_2.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_29, value_30, value_32)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l345_3f7dd99a61_26
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("apply")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l341_e05c5baa67_3.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_35, value_36, value_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l345_3f7dd99a61_26
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("name")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l341_e05c5baa67_3.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("name")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_41, value_42, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = local_t2p_l345_3f7dd99a61_26
                                value_50 = value_49
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l346_6915abd1f2_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l346_6915abd1f2_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_5208fcd884 = True
    with state._heap.frame(state, (local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l347_8684e3be51_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l348_5ae7dcd2e8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l349_5e2d6d5316_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l349_5e2d6d5316_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_vendor_cordis_src_registry_ts_t2p_method_fd2f343f0b(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9 = False
def fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9(state, local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2, local_t2p_l353_e7ab0aad91_3, local_t2p_l354_3cc7795cc5_4, local_t2p_l355_f589554cb5_5, local_t2p_l356_bd67c8ae33_6):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9 = True
    with state._heap.frame(state, (local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2, local_t2p_l353_e7ab0aad91_3, local_t2p_l354_3cc7795cc5_4, local_t2p_l355_f589554cb5_5, local_t2p_l356_bd67c8ae33_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_8 = local_t2p_l351_b2d5fd1391_1.get()
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                                _stmt_stack[-1].append(value_10)
                                local_t2p_l357_942e417ea2_10 = value_10
                                _roots.scopes[-1].append(local_t2p_l357_942e417ea2_10)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l357_942e417ea2_10
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = "await"
                                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                                _stmt_stack[-1].append(value_17)
                                local_t2p_l358_0a0b7adb78_17 = value_17
                                _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_17)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l357_942e417ea2_10
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l358_0a0b7adb78_17
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l359_4d42653e51_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l359_4d42653e51_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = local_t2p_l359_4d42653e51_23
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l357_942e417ea2_10
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l358_0a0b7adb78_17
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            with _roots.heap.scope_context:
                                try:
                                    value_31 = _Vector([], 0)
                                    local_t2p_l360_0fb3d2e78f_31 = _roots.bind(_Cell(value_31))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_33 = _roots.keep(local_t2p_l360_0fb3d2e78f_31)
                                value_34 = value_33
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = value_36
                        local_t2p_l361_5f6d7b4964_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l361_5f6d7b4964_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l361_5f6d7b4964_37
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = "then"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_40, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l362_879b73cb89_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l362_879b73cb89_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l361_5f6d7b4964_37
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l362_879b73cb89_44
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_47, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l363_609a962c3d_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l363_609a962c3d_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l363_609a962c3d_50
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l361_5f6d7b4964_37
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l362_879b73cb89_44
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    with _roots.heap.scope_context:
                        try:
                            value_58 = local_t2p_l355_f589554cb5_5.get()
                            value_59 = _Cell(value_58)
                            value_60 = local_t2p_l356_bd67c8ae33_6.get()
                            value_61 = _Cell(value_60)
                            value_62 = _Vector([value_59, value_61], 2)
                            local_t2p_l364_986e6144f4_62 = _roots.bind(_Cell(value_62))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_64 = _roots.keep(local_t2p_l364_986e6144f4_62)
                        value_65 = value_64
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_53, value_55, value_57, value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = value_67
                _roots.operands[0].append(value_68)
                return value_68
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, local_t2p_l369_94f30f14f9_4, local_t2p_l370_2b87c65c33_5):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328 = True
    with state._heap.frame(state, (local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, local_t2p_l369_94f30f14f9_4, local_t2p_l370_2b87c65c33_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l365_dc11485d25_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l366_a68c10f84e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l370_2b87c65c33_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l367_14d9630820_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l368_362cc58a57_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l370_2b87c65c33_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l370_2b87c65c33_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_vendor_cordis_src_registry_ts_t2p_fn_121_866a39f1f9(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc = False
def fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc(state, local_t2p_l371_6ecd3c440e_0, local_t2p_l372_e9c71ca793_1, local_t2p_l373_fd1ef3ff75_2, local_t2p_l374_9ec5c4477e_3, local_t2p_l375_d66d67585e_4):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc = True
    with state._heap.frame(state, (local_t2p_l371_6ecd3c440e_0, local_t2p_l372_e9c71ca793_1, local_t2p_l373_fd1ef3ff75_2, local_t2p_l374_9ec5c4477e_3, local_t2p_l375_d66d67585e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l375_d66d67585e_4.get()
                        local_t2p_l376_fb16f85676_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l376_fb16f85676_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l376_fb16f85676_6
                    value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
                    if value_10:
                        value_12 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_13, value_14, value_15)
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
                                local_t2p_l377_3c3776ac74_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l377_3c3776ac74_20)
                            value_23 = value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_24, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_11 = value_27
                    else:
                        value_28 = local_t2p_l376_fb16f85676_6
                        value_11 = value_28
                    value_29 = _roots.keep(value_11)
                local_t2p_l378_4cbf8bf8ea_29 = value_29
                _roots.scopes[-1].append(local_t2p_l378_4cbf8bf8ea_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = _Cell("callback")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l379_bc5cb47596_33 = _roots.bind(_Cell(value_33))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = _Cell("runtime")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l380_2a14d53fa9_37 = value_37
                _roots.scopes[-1].append(local_t2p_l380_2a14d53fa9_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = _Cell("fiber")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(False)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l381_1f63369ed3_41 = value_41
                _roots.scopes[-1].append(local_t2p_l381_1f63369ed3_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = _Cell("wrapped")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(False)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l382_eec980ca0d_45 = value_45
                _roots.scopes[-1].append(local_t2p_l382_eec980ca0d_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l379_bc5cb47596_33.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    try:
                        value_49 = local_t2p_l372_e9c71ca793_1.get()
                        local_t2p_l383_c3ad26a57c_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l383_c3ad26a57c_49)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l383_c3ad26a57c_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "resolve"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l384_0b8bfe78f7_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l384_0b8bfe78f7_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l383_c3ad26a57c_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l384_0b8bfe78f7_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l385_56d5c46ce1_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l385_56d5c46ce1_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l385_56d5c46ce1_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l383_c3ad26a57c_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l384_0b8bfe78f7_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        try:
                            value_70 = local_t2p_l373_fd1ef3ff75_2.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_71], 1)
                            local_t2p_l386_24bcf44e94_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l386_24bcf44e94_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l379_bc5cb47596_33.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                value_86 = not (value_85)
                value_87 = value_86
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_89)
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_91 = _Cell("Error")
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(True)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_95 = "invalid plugin, expect function or object with an \"apply\" method, received "
                                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l373_fd1ef3ff75_2.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_99)
                                value_101 = value_100
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_97, value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _roots.keep(_Vector([value_105], 1))
                                local_t2p_l387_4172b1a838_106 = _roots.bind(_Cell(value_106))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l387_4172b1a838_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_94, value_110)
                        _stmt_stack[-1].append(value_111)
                        raise _Thrown("_exception_e18b50ad06c684", value_111, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_112 = local_t2p_l372_e9c71ca793_1.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell("ctx")
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_113, value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("fiber")
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                        _stmt_stack[-1].append(value_118)
                        local_t2p_l388_6f31287587_118 = value_118
                        _roots.scopes[-1].append(local_t2p_l388_6f31287587_118)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l388_6f31287587_118
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = "assertLive"
                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_121, value_124)
                        _stmt_stack[-1].append(value_125)
                        local_t2p_l389_3da7494dc8_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_125)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l388_6f31287587_118
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l389_3da7494dc8_125
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_128, value_130)
                        _stmt_stack[-1].append(value_131)
                        local_t2p_l390_a7b6cdc305_131 = value_131
                        _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_131)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_133 = local_t2p_l390_a7b6cdc305_131
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = local_t2p_l388_6f31287587_118
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = local_t2p_l389_3da7494dc8_125
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    with _roots.heap.scope_context:
                        try:
                            value_139 = _Vector([], 0)
                            local_t2p_l391_0a6d4143c5_139 = _roots.bind(_Cell(value_139))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_141 = _roots.keep(local_t2p_l391_0a6d4143c5_139)
                        value_142 = value_141
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_134, value_136, value_138, value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = value_144
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_146 = local_t2p_l380_2a14d53fa9_37
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l372_e9c71ca793_1.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("_internal")
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l392_0156687b58_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l392_0156687b58_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l392_0156687b58_151
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = "get"
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_154, value_157)
                        _stmt_stack[-1].append(value_158)
                        local_t2p_l393_684f42a4bb_158 = value_158
                        _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_158)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_160 = local_t2p_l392_0156687b58_151
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = local_t2p_l393_684f42a4bb_158
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_161, value_163)
                        _stmt_stack[-1].append(value_164)
                        local_t2p_l394_ee865972b1_164 = value_164
                        _roots.scopes[-1].append(local_t2p_l394_ee865972b1_164)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_166 = local_t2p_l394_ee865972b1_164
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l392_0156687b58_151
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = local_t2p_l393_684f42a4bb_158
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_172 = local_t2p_l379_bc5cb47596_33.get()
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _roots.keep(_Vector([value_175], 1))
                            local_t2p_l395_a63f6b0a08_176 = _roots.bind(_Cell(value_176))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_178 = _roots.keep(local_t2p_l395_a63f6b0a08_176)
                        value_179 = value_178
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_167, value_169, value_171, value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = value_181
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_183)
            except (_Return, _Thrown) as _stmt_error:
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
                value_185 = local_t2p_l380_2a14d53fa9_37
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_188)
                value_190 = not (value_189)
                value_191 = value_190
                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_191,))
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_193)
                if value_194:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_195 = _Cell("name")
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(True)
                            _stmt_stack[-1].append(value_196)
                            value_197 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_195, value_196)
                            _stmt_stack[-1].append(value_197)
                            local_t2p_l396_9ca710b6bd_197 = _roots.bind(_Cell(value_197))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_199 = local_t2p_l396_9ca710b6bd_197.get()
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = local_t2p_l373_fd1ef3ff75_2.get()
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell("name")
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_202, value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_200, value_205)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_207 = local_t2p_l396_9ca710b6bd_197.get()
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = "apply"
                            value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_210, value_213)
                            value_215 = value_214
                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_215,))
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_217)
                            if value_218:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_219():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_220 = _Cell("undefined")
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = _Cell(True)
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_220, value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    local_t2p_l397_42544d1d8d_222 = value_222
                                                    _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_222)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_224 = local_t2p_l396_9ca710b6bd_197.get()
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = _Cell(value_224)
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = local_t2p_l397_42544d1d8d_222
                                                    value_227 = _Cell(value_226)
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_225, value_227)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_229 = local_t2p_l397_42544d1d8d_222
                                                value_230 = value_229
                                            return value_230
                                        value_231 = _roots.keep(value_219())
                                        value_232 = value_231
                                except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_233():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_234 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_234)
                                                    local_t2p_l398_6356d2a8f4_234 = value_234
                                                    _roots.scopes[-1].append(local_t2p_l398_6356d2a8f4_234)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_236 = local_t2p_l398_6356d2a8f4_234
                                                    value_237 = _Cell(value_236)
                                                    _stmt_stack[-1].append(value_237)
                                                    value_238 = _Cell("name")
                                                    _stmt_stack[-1].append(value_238)
                                                    value_239 = local_t2p_l396_9ca710b6bd_197.get()
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = _Cell(value_239)
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240)
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = _Cell(value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_237, value_238, value_242)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_244 = local_t2p_l398_6356d2a8f4_234
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _Cell("callback")
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = local_t2p_l379_bc5cb47596_33.get()
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = _Cell(value_247)
                                                    _stmt_stack[-1].append(value_248)
                                                    value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                                                    _stmt_stack[-1].append(value_249)
                                                    value_250 = _Cell(value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_245, value_246, value_250)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_252 = local_t2p_l398_6356d2a8f4_234
                                                    value_253 = _Cell(value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = _Cell("fibers")
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = _Cell("Set")
                                                    _stmt_stack[-1].append(value_255)
                                                    value_256 = _Cell(True)
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_255, value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = _Cell(value_257)
                                                    _stmt_stack[-1].append(value_258)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_259 = _Vector([], 0)
                                                            local_t2p_l399_3667e9a70a_259 = _roots.bind(_Cell(value_259))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_261 = _roots.keep(local_t2p_l399_3667e9a70a_259)
                                                        value_262 = value_261
                                                    value_263 = _Cell(value_262)
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_258, value_263)
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = _Cell(value_264)
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_253, value_254, value_265)
                                                _stmt_stack.append([])
                                                try:
                                                    value_267 = local_t2p_l398_6356d2a8f4_234
                                                    value_268 = _Cell(value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = _Cell("Config")
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = local_t2p_l373_fd1ef3ff75_2.get()
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = _Cell(value_270)
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = _Cell("Config")
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_271, value_272)
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = _Cell(value_273)
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_268, value_269, value_274)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_276 = local_t2p_l398_6356d2a8f4_234
                                                value_277 = value_276
                                            return value_277
                                        value_278 = _roots.keep(value_233())
                                        local_t2p_l400_502dc902b0_278 = value_278
                                        _roots.scopes[-1].append(local_t2p_l400_502dc902b0_278)
                                    _stmt_stack.append([])
                                    try:
                                        value_280 = local_t2p_l380_2a14d53fa9_37
                                        value_281 = _Cell(value_280)
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = local_t2p_l400_502dc902b0_278
                                        value_283 = _Cell(value_282)
                                        _stmt_stack[-1].append(value_283)
                                        value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_281, value_283)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_285 = local_t2p_l400_502dc902b0_278
                                    value_286 = value_285
                                value_287 = _roots.keep(value_286)
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_288 = local_t2p_l372_e9c71ca793_1.get()
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = _Cell(value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = _Cell("_internal")
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_289, value_290)
                                    _stmt_stack[-1].append(value_291)
                                    local_t2p_l401_708029a851_291 = value_291
                                    _roots.scopes[-1].append(local_t2p_l401_708029a851_291)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_293 = local_t2p_l401_708029a851_291
                                    value_294 = _Cell(value_293)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = "set"
                                    value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = _Cell(value_296)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_294, value_297)
                                    _stmt_stack[-1].append(value_298)
                                    local_t2p_l402_f15f260e94_298 = value_298
                                    _roots.scopes[-1].append(local_t2p_l402_f15f260e94_298)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_300 = local_t2p_l401_708029a851_291
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = local_t2p_l402_f15f260e94_298
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_301, value_303)
                                    _stmt_stack[-1].append(value_304)
                                    local_t2p_l403_6b35d8057f_304 = value_304
                                    _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_304)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_306 = local_t2p_l403_6b35d8057f_304
                                value_307 = _Cell(value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = local_t2p_l401_708029a851_291
                                value_309 = _Cell(value_308)
                                _stmt_stack[-1].append(value_309)
                                value_310 = local_t2p_l402_f15f260e94_298
                                value_311 = _Cell(value_310)
                                _stmt_stack[-1].append(value_311)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_312 = local_t2p_l379_bc5cb47596_33.get()
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _Cell(value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = _Cell(value_314)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = local_t2p_l380_2a14d53fa9_37
                                        value_317 = _Cell(value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = _Cell(value_318)
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = _roots.keep(_Vector([value_315, value_319], 2))
                                        local_t2p_l404_5f22ac6c13_320 = _roots.bind(_Cell(value_320))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_322 = _roots.keep(local_t2p_l404_5f22ac6c13_320)
                                    value_323 = value_322
                                value_324 = _Cell(value_323)
                                _stmt_stack[-1].append(value_324)
                                value_325 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_307, value_309, value_311, value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = value_325
                        except (_Return, _Thrown) as _stmt_error:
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
                value_327 = local_t2p_l381_1f63369ed3_41
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = _Cell("Fiber")
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell("Fiber")
                _stmt_stack[-1].append(value_332)
                value_333 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_330, value_331, value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_335 = local_t2p_l372_e9c71ca793_1.get()
                        _stmt_stack[-1].append(value_335)
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell("ctx")
                        _stmt_stack[-1].append(value_337)
                        value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_336, value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell(value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = local_t2p_l374_9ec5c4477e_3.get()
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_342 = _Cell("vendor_cordis_src_registry_ts:1411")
                                _stmt_stack[-1].append(value_342)
                                value_343 = _Cell("Inject")
                                _stmt_stack[-1].append(value_343)
                                value_344 = _Cell(2.0)
                                _stmt_stack[-1].append(value_344)
                                value_345 = _Cell("")
                                _stmt_stack[-1].append(value_345)
                                value_346 = _Cell(True)
                                _stmt_stack[-1].append(value_346)
                                value_347 = _Cell(True)
                                _stmt_stack[-1].append(value_347)
                                def value_348():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_348()
                                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4), (state, ))
                                value_349 = _roots.keep(value_348())
                                value_350 = _Cell(value_349)
                                _stmt_stack[-1].append(value_350)
                                value_351 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_342, value_343, value_344, value_345, value_346, value_347, value_350)
                                _stmt_stack[-1].append(value_351)
                                local_t2p_l405_1e5446f27f_351 = value_351
                                _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_351)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_353 = local_t2p_l405_1e5446f27f_351
                                value_354 = _Cell(value_353)
                                _stmt_stack[-1].append(value_354)
                                value_355 = "resolve"
                                value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
                                _stmt_stack[-1].append(value_356)
                                value_357 = _Cell(value_356)
                                _stmt_stack[-1].append(value_357)
                                value_358 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_354, value_357)
                                _stmt_stack[-1].append(value_358)
                                local_t2p_l406_d8306e591d_358 = value_358
                                _roots.scopes[-1].append(local_t2p_l406_d8306e591d_358)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_360 = local_t2p_l405_1e5446f27f_351
                                value_361 = _Cell(value_360)
                                _stmt_stack[-1].append(value_361)
                                value_362 = local_t2p_l406_d8306e591d_358
                                value_363 = _Cell(value_362)
                                _stmt_stack[-1].append(value_363)
                                value_364 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_361, value_363)
                                _stmt_stack[-1].append(value_364)
                                local_t2p_l407_abe4c55afc_364 = value_364
                                _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_364)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_366 = local_t2p_l407_abe4c55afc_364
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = local_t2p_l405_1e5446f27f_351
                            value_369 = _Cell(value_368)
                            _stmt_stack[-1].append(value_369)
                            value_370 = local_t2p_l406_d8306e591d_358
                            value_371 = _Cell(value_370)
                            _stmt_stack[-1].append(value_371)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_372 = local_t2p_l373_fd1ef3ff75_2.get()
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = _Cell(value_372)
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = _Cell("inject")
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_373, value_374)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = _Cell(value_375)
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = _roots.keep(_Vector([value_376], 1))
                                    local_t2p_l408_0278637f05_377 = _roots.bind(_Cell(value_377))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_379 = _roots.keep(local_t2p_l408_0278637f05_377)
                                value_380 = value_379
                            value_381 = _Cell(value_380)
                            _stmt_stack[-1].append(value_381)
                            value_382 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_367, value_369, value_371, value_381)
                            _stmt_stack[-1].append(value_382)
                            value_383 = value_382
                        value_384 = _Cell(value_383)
                        _stmt_stack[-1].append(value_384)
                        value_385 = local_t2p_l380_2a14d53fa9_37
                        value_386 = _Cell(value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = local_t2p_l378_4cbf8bf8ea_29
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _roots.keep(_Vector([value_339, value_341, value_384, value_388, value_390], 5))
                        local_t2p_l409_9f61996219_391 = _roots.bind(_Cell(value_391))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_393 = _roots.keep(local_t2p_l409_9f61996219_391)
                    value_394 = value_393
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_334, value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell(value_396)
                _stmt_stack[-1].append(value_397)
                value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_328, value_397)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_399 = local_t2p_l382_eec980ca0d_45
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_401 = _Cell("Object")
                        _stmt_stack[-1].append(value_401)
                        value_402 = _Cell(True)
                        _stmt_stack[-1].append(value_402)
                        value_403 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_401, value_402)
                        _stmt_stack[-1].append(value_403)
                        local_t2p_l410_988862de5b_403 = value_403
                        _roots.scopes[-1].append(local_t2p_l410_988862de5b_403)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_405 = local_t2p_l410_988862de5b_403
                        value_406 = _Cell(value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = "create"
                        value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_407,))
                        _stmt_stack[-1].append(value_408)
                        value_409 = _Cell(value_408)
                        _stmt_stack[-1].append(value_409)
                        value_410 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_406, value_409)
                        _stmt_stack[-1].append(value_410)
                        local_t2p_l411_d1da75cbbd_410 = value_410
                        _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_410)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_412 = local_t2p_l410_988862de5b_403
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = local_t2p_l411_d1da75cbbd_410
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_413, value_415)
                        _stmt_stack[-1].append(value_416)
                        local_t2p_l412_d6f2a82f83_416 = value_416
                        _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_416)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_418 = local_t2p_l412_d6f2a82f83_416
                    value_419 = _Cell(value_418)
                    _stmt_stack[-1].append(value_419)
                    value_420 = local_t2p_l410_988862de5b_403
                    value_421 = _Cell(value_420)
                    _stmt_stack[-1].append(value_421)
                    value_422 = local_t2p_l411_d1da75cbbd_410
                    value_423 = _Cell(value_422)
                    _stmt_stack[-1].append(value_423)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_424 = local_t2p_l381_1f63369ed3_41
                            value_425 = _Cell(value_424)
                            _stmt_stack[-1].append(value_425)
                            value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_425)
                            _stmt_stack[-1].append(value_426)
                            value_427 = _Cell(value_426)
                            _stmt_stack[-1].append(value_427)
                            value_428 = _roots.keep(_Vector([value_427], 1))
                            local_t2p_l413_db0194291d_428 = _roots.bind(_Cell(value_428))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_430 = _roots.keep(local_t2p_l413_db0194291d_428)
                        value_431 = value_430
                    value_432 = _Cell(value_431)
                    _stmt_stack[-1].append(value_432)
                    value_433 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_419, value_421, value_423, value_432)
                    _stmt_stack[-1].append(value_433)
                    value_434 = value_433
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_400, value_435)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_437 = local_t2p_l382_eec980ca0d_45
                        value_438 = _Cell(value_437)
                        _stmt_stack[-1].append(value_438)
                        value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                        _stmt_stack[-1].append(value_439)
                        local_t2p_l414_2e85eb511f_439 = value_439
                        _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_439)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_441 = "then"
                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                        local_t2p_l415_301f0c8f2d_442 = value_442
                        _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_442)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_444 = _Cell("")
                            _stmt_stack[-1].append(value_444)
                            value_445 = _Cell(2.0)
                            _stmt_stack[-1].append(value_445)
                            value_446 = _Cell("")
                            _stmt_stack[-1].append(value_446)
                            value_447 = _Cell(False)
                            _stmt_stack[-1].append(value_447)
                            value_448 = _Cell(True)
                            _stmt_stack[-1].append(value_448)
                            value_449 = local_t2p_l371_6ecd3c440e_0.get()
                            _stmt_stack[-1].append(value_449)
                            value_450 = _Cell(value_449)
                            _stmt_stack[-1].append(value_450)
                            value_451 = local_t2p_l381_1f63369ed3_41
                            value_452 = _Cell(value_451)
                            _stmt_stack[-1].append(value_452)
                            def value_453(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_454 = capture0.get()
                                    value_455 = _Cell(value_454)
                                    value_456 = capture1.get()
                                    value_457 = _Cell(value_456)
                                    return value_453(value_455, value_457)
                                return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_1_aa7da80328), (state, capture0, capture1,))
                            value_458 = _roots.keep(value_453(value_450, value_452))
                            value_459 = _Cell(value_458)
                            _stmt_stack[-1].append(value_459)
                            value_460 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_444, value_445, value_446, value_447, value_448, value_459)
                            _stmt_stack[-1].append(value_460)
                            local_t2p_l416_80449e707c_460 = value_460
                            _roots.scopes[-1].append(local_t2p_l416_80449e707c_460)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_462 = local_t2p_l414_2e85eb511f_439
                            value_463 = _Cell(value_462)
                            _stmt_stack[-1].append(value_463)
                            value_464 = local_t2p_l415_301f0c8f2d_442
                            value_465 = _Cell(value_464)
                            _stmt_stack[-1].append(value_465)
                            value_466 = local_t2p_l416_80449e707c_460
                            value_467 = _Cell(value_466)
                            _stmt_stack[-1].append(value_467)
                            value_468 = _Cell(True)
                            _stmt_stack[-1].append(value_468)
                            value_469 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_463, value_465, value_467, value_468)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_470 = local_t2p_l416_80449e707c_460
                        value_471 = value_470
                    value_472 = _roots.keep(value_471)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_473 = local_t2p_l382_eec980ca0d_45
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_474)
                _stmt_stack[-1].append(value_475)
                raise _Return(value_475)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_476)
                raise _Return(value_476)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_a0bcf57fe4 = True
    with state._heap.frame(state, (local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l417_d86c330bbb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l418_86f5d81ddc_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l419_2e543eb58d_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l419_2e543eb58d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l419_2e543eb58d_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(2.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_vendor_cordis_src_registry_ts_t2p_method_614d5ba3cc(state, value_5, value_7, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388 = False
def fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388 = True
    with state._heap.frame(state, (local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l424_7b20a309d4_4.get()
                        local_t2p_l425_ecf64a3b95_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l425_ecf64a3b95_6
                    value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
                    if value_10:
                        value_12 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_13, value_14, value_15)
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
                                local_t2p_l426_7af04a8f4d_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l426_7af04a8f4d_20)
                            value_23 = value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_24, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_11 = value_27
                    else:
                        value_28 = local_t2p_l425_ecf64a3b95_6
                        value_11 = value_28
                    value_29 = _roots.keep(value_11)
                local_t2p_l427_7597dba74e_29 = value_29
                _roots.scopes[-1].append(local_t2p_l427_7597dba74e_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_31 = local_t2p_l421_8683cd7679_1.get()
                        local_t2p_l428_bb839307d8_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l428_bb839307d8_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l428_bb839307d8_31
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = "use"
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l429_566fb868c4_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l429_566fb868c4_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l428_bb839307d8_31
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l429_566fb868c4_38
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l430_688a88d892_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l430_688a88d892_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l430_688a88d892_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l428_bb839307d8_31
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l429_566fb868c4_38
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    with _roots.heap.scope_context:
                        try:
                            value_52 = local_t2p_l422_e0d8907585_2.get()
                            value_53 = _Cell(value_52)
                            value_54 = local_t2p_l423_fc274b76e1_3.get()
                            value_55 = _Cell(value_54)
                            value_56 = local_t2p_l427_7597dba74e_29
                            value_57 = _Cell(value_56)
                            value_58 = _Vector([value_53, value_55, value_57], 3)
                            local_t2p_l431_a3c7a6ae7b_58 = _roots.bind(_Cell(value_58))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = _roots.keep(local_t2p_l431_a3c7a6ae7b_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
                _roots.operands[0].append(value_64)
                return value_64
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_65)
                return value_65
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23 = False
def fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23(state, local_t2p_l432_a407c87dff_0, local_t2p_l433_9754cc4ce1_1, local_t2p_l434_82ee72bd7a_2):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_call_1_43b9f72f23 = True
    with state._heap.frame(state, (local_t2p_l432_a407c87dff_0, local_t2p_l433_9754cc4ce1_1, local_t2p_l434_82ee72bd7a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l432_a407c87dff_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l433_9754cc4ce1_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l434_82ee72bd7a_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l434_82ee72bd7a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l434_82ee72bd7a_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(2.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_vendor_cordis_src_registry_ts_t2p_method_6f04f81388(state, value_5, value_7, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417 = False
def fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, local_t2p_l438_aa2616c465_3):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417 = True
    with state._heap.frame(state, (local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, local_t2p_l438_aa2616c465_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l436_f9299e6a57_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("ctx")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l437_889804e607_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l436_f9299e6a57_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_counter")
                _stmt_stack[-1].append(value_13)
                value_14 = 0.0
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_12, value_13, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l436_f9299e6a57_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_internal")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("Map")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = _Vector([], 0)
                        local_t2p_l439_3c123da189_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l439_3c123da189_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_19, value_20, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l436_f9299e6a57_1.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("symbols")
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("symbols")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_44, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("tracker")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_52)
                                local_t2p_l440_8d797c0d3a_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l440_8d797c0d3a_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l440_8d797c0d3a_52
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell("property")
                                _stmt_stack[-1].append(value_56)
                                value_57 = "ctx"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_55, value_56, value_59)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l440_8d797c0d3a_52
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell("noShadow")
                                _stmt_stack[-1].append(value_63)
                                value_64 = True
                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_62, value_63, value_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = local_t2p_l440_8d797c0d3a_52
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _roots.keep(_Vector([value_42, value_51, value_70], 3))
                        local_t2p_l441_8510a59661_71 = _roots.bind(_Cell(value_71))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l441_8510a59661_71)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(True)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_38, value_40, value_75, value_76, value_77)
                _stmt_stack[-1].append(value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00 = False
def fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_registry_ts_t2p_constr_cdf6b5bc00 = True
    with state._heap.frame(state, (local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l442_981916214f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l443_7cdff1acde_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l444_0c7325cf67_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l445_8af2c7bced_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cordis_src_registry_ts_t2p_ctor_7_408bd3e417(state, value_6, value_8, value_13, value_15)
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

def fn_vendor_cordis_src_registry_ts_t2p_module_6d24f8c271(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_6d24f8c271"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7 = False
def fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cordis_src_registry_ts_t2p_export_ad8c6e7cf7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cordis_src_registry_ts:1411")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("Inject")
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
                        return fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_call_v_ff954cc6e4), (state, ))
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

def fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_export_d87fd05d45"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_registry_ts_RegistrySe_38665c8c82.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6 = False
def fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6(state) -> None:
    "Generated function: fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6"
    global _linked_fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_776dcce4f0), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_46ca8a3c8f), (state, ))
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
                value_10 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_663b803873(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_663b803873, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_663b803873), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217, invoke, clone, state._function_code(fn_vendor_cordis_src_registry_ts_t2p_module_955e5ff217), (state, ))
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
                value_19 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/registry.ts")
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

_linked_fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7 = False
def fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7"
    global _linked_fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_RegistrySe_67f5d088f7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("RegistryService")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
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

_linked_fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f = False
def fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f(state):
    "Generated function: fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f"
    global _linked_fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_registry_ts_t2p_module_9a323f351f = True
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

def fn_vendor_cordis_src_registry_ts__initializ_fc0af68ae5(state) -> None:
    "Generated function: fn_vendor_cordis_src_registry_ts__initializ_fc0af68ae5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_cordis_src_registry_ts__initializ_a8314eeba6(state)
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
