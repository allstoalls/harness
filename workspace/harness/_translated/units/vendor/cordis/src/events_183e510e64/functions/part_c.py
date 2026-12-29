# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_isBailed_465_caa84a6a15 = False
def fn_vendor_cordis_src_events_ts_isBailed_465_caa84a6a15(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn_vendor_cordis_src_events_ts_isBailed_465_caa84a6a15"
    global _linked_fn_vendor_cordis_src_events_ts_isBailed_465_caa84a6a15, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_isBailed_465_caa84a6a15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_isBailed_465_caa84a6a15 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_6, value_8)
                        value_10 = not (value_9)
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l5_b0cb50bf84_12 = _roots.bind(_Cell(value_12))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_14 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_14:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l5_b0cb50bf84_12.get()
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                                    if value_17:
                                        def value_18():
                                            with _roots.heap.statement_context:
                                                value_19 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_19)
                                                value_20 = _Cell(value_19)
                                                _stmt_stack[-1].append(value_20)
                                                value_21 = False
                                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                                                _stmt_stack[-1].append(value_22)
                                                value_23 = _Cell(value_22)
                                                _stmt_stack[-1].append(value_23)
                                                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_20, value_23)
                                                value_25 = not (value_24)
                                                value_26 = value_25
                                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                                                _stmt_stack[-1].append(value_27)
                                                local_t2p_l5_b0cb50bf84_12.value = value_27
                                        value_18()
                                    else:
                                        def value_28():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_28()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l5_b0cb50bf84_12.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                                    if value_31:
                                        def value_32():
                                            with _roots.heap.statement_context:
                                                value_33 = local_t2p_l4_683efe3e44_3.get()
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = _Cell(value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = _Cell("undefined")
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = _Cell(True)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_34, value_38)
                                                value_40 = not (value_39)
                                                value_41 = value_40
                                                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                                                _stmt_stack[-1].append(value_42)
                                                local_t2p_l5_b0cb50bf84_12.value = value_42
                                        value_32()
                                    else:
                                        def value_43():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_43()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_44 = local_t2p_l5_b0cb50bf84_12.get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_46)
                return value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981 = False
def fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, local_t2p_l38_1ba6fabe56_5, local_t2p_l39_f5e4bdac94_6):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981, unit_ae8ac099c20e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, local_t2p_l38_1ba6fabe56_5, local_t2p_l39_f5e4bdac94_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l35_b2aa569bbd_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l39_f5e4bdac94_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l37_91a9f6584d_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l39_f5e4bdac94_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_fn_8713__6ad790ac92(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_8_e1450d49e0 = False
def fn_vendor_cordis_src_events_ts_t2p_method_8_e1450d49e0(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, local_t2p_l43_afdf41e8b9_3):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_8_e1450d49e0"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_e1450d49e0, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b9f644c79035, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_e1450d49e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_e1450d49e0 = True
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, local_t2p_l43_afdf41e8b9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("thisArg")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l44_98e87f3811_7 = value_7
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("name")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l45_43479e4ff3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("filter")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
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
                value_17 = _Cell("hooks")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l47_e24738c294_19 = value_19
                _roots.scopes[-1].append(local_t2p_l47_e24738c294_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l44_98e87f3811_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l43_afdf41e8b9_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = 0.0
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = "object"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_33, value_36)
                        value_38 = value_37
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l48_6e13c3f6c3_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l48_6e13c3f6c3_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                    if value_43:
                        value_45 = local_t2p_l48_6e13c3f6c3_39
                        value_44 = value_45
                    else:
                        value_46 = local_t2p_l43_afdf41e8b9_3.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = 0.0
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_52)
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = "function"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_56, value_59)
                        value_61 = value_60
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_44 = value_62
                    value_63 = _roots.keep(value_44)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                if value_65:
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l43_afdf41e8b9_3.get()
                            local_t2p_l49_dfa465f779_67 = value_67
                            _roots.scopes[-1].append(local_t2p_l49_dfa465f779_67)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l49_dfa465f779_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = "shift"
                            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                            _stmt_stack[-1].append(value_74)
                            local_t2p_l50_a93244f920_74 = value_74
                            _roots.scopes[-1].append(local_t2p_l50_a93244f920_74)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_76 = local_t2p_l49_dfa465f779_67
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l50_a93244f920_74
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                            _stmt_stack[-1].append(value_80)
                            local_t2p_l51_495981ac44_80 = value_80
                            _roots.scopes[-1].append(local_t2p_l51_495981ac44_80)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_82 = local_t2p_l51_495981ac44_80
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l49_dfa465f779_67
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l50_a93244f920_74
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        with _roots.heap.scope_context:
                            try:
                                value_88 = _Vector([], 0)
                                local_t2p_l52_4223434bf1_88 = _roots.bind(_Cell(value_88))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_90 = _roots.keep(local_t2p_l52_4223434bf1_88)
                            value_91 = value_90
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = value_93
                    value_66 = value_94
                else:
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_95)
                    value_66 = value_95
                value_96 = _Cell(value_66)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l45_43479e4ff3_11
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    try:
                        value_100 = local_t2p_l43_afdf41e8b9_3.get()
                        local_t2p_l53_5fc9cb59f5_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_100)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l53_5fc9cb59f5_100
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = "shift"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_103, value_106)
                        _stmt_stack[-1].append(value_107)
                        local_t2p_l54_0591951947_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l54_0591951947_107)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l53_5fc9cb59f5_100
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l54_0591951947_107
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_110, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l55_88de113ff7_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_113)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_115 = local_t2p_l55_88de113ff7_113
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = local_t2p_l53_5fc9cb59f5_100
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = local_t2p_l54_0591951947_107
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    with _roots.heap.scope_context:
                        try:
                            value_121 = _Vector([], 0)
                            local_t2p_l56_3eec12e389_121 = _roots.bind(_Cell(value_121))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_123 = _roots.keep(local_t2p_l56_3eec12e389_121)
                        value_124 = value_123
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_116, value_118, value_120, value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_128)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l45_43479e4ff3_11
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_133)
                                value_135 = value_134
                                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = "string"
                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_137, value_140)
                                value_142 = not (value_141)
                                value_143 = value_142
                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
                                _stmt_stack[-1].append(value_144)
                                local_t2p_l57_b6d032597d_144 = value_144
                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_144)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_146 = local_t2p_l57_b6d032597d_144
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                            if value_148:
                                value_150 = local_t2p_l57_b6d032597d_144
                                value_149 = value_150
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_151 = local_t2p_l45_43479e4ff3_11
                                        value_152 = _Cell(value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                                        _stmt_stack[-1].append(value_153)
                                        local_t2p_l58_6c79e4146d_153 = value_153
                                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_153)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_155 = local_t2p_l58_6c79e4146d_153
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = "startsWith"
                                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_156, value_159)
                                        _stmt_stack[-1].append(value_160)
                                        local_t2p_l59_1390630493_160 = value_160
                                        _roots.scopes[-1].append(local_t2p_l59_1390630493_160)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_162 = local_t2p_l58_6c79e4146d_153
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = local_t2p_l59_1390630493_160
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_163, value_165)
                                        _stmt_stack[-1].append(value_166)
                                        local_t2p_l60_9f8a8b22eb_166 = value_166
                                        _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_166)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_168 = local_t2p_l60_9f8a8b22eb_166
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = local_t2p_l58_6c79e4146d_153
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = local_t2p_l59_1390630493_160
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_174 = "internal/"
                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                            value_176 = _Cell(value_175)
                                            value_177 = _Vector([value_176], 1)
                                            local_t2p_l61_2f58a2b6a6_177 = _roots.bind(_Cell(value_177))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_179 = _roots.keep(local_t2p_l61_2f58a2b6a6_177)
                                        value_180 = value_179
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_169, value_171, value_173, value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = value_182
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_184)
                                value_186 = not (value_185)
                                value_187 = value_186
                                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
                                _stmt_stack[-1].append(value_188)
                                value_149 = value_188
                            value_189 = _roots.keep(value_149)
                        local_t2p_l62_b3013a9588_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_191 = local_t2p_l62_b3013a9588_189
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_192)
                    if value_193:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_195 = local_t2p_l41_2e65edf862_1.get()
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell("_hooks")
                                _stmt_stack[-1].append(value_197)
                                value_198 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_196, value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = "internal/dispatch"
                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_199, value_202)
                                _stmt_stack[-1].append(value_203)
                                local_t2p_l63_db453540ac_203 = value_203
                                _roots.scopes[-1].append(local_t2p_l63_db453540ac_203)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_205 = local_t2p_l63_db453540ac_203
                            value_206 = value_205.tag
                            value_207 = value_206 == 0
                            value_208 = value_207
                            if not value_207:
                                value_209 = local_t2p_l63_db453540ac_203
                                value_210 = value_209.tag
                                value_211 = value_210 == 1
                                value_208 = value_211
                            if value_208:
                                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_213)
                                value_212 = value_213
                            else:
                                value_214 = local_t2p_l63_db453540ac_203
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = _Cell("length")
                                _stmt_stack[-1].append(value_216)
                                value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_215, value_216)
                                _stmt_stack[-1].append(value_217)
                                value_212 = value_217
                            value_218 = _roots.keep(value_212)
                        value_194 = value_218
                    else:
                        value_219 = local_t2p_l62_b3013a9588_189
                        value_194 = value_219
                    value_220 = _roots.keep(value_194)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                if value_222:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_223 = local_t2p_l41_2e65edf862_1.get()
                                local_t2p_l64_adcd6ff785_223 = value_223
                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_223)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_225 = local_t2p_l64_adcd6ff785_223
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                value_227 = "emit"
                                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                                _stmt_stack[-1].append(value_228)
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_226, value_229)
                                _stmt_stack[-1].append(value_230)
                                local_t2p_l65_f9c133897b_230 = value_230
                                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_230)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_232 = local_t2p_l64_adcd6ff785_223
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = local_t2p_l65_f9c133897b_230
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_233, value_235)
                                _stmt_stack[-1].append(value_236)
                                local_t2p_l66_5e235f308e_236 = value_236
                                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_236)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = local_t2p_l66_5e235f308e_236
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            value_240 = local_t2p_l64_adcd6ff785_223
                            value_241 = _Cell(value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = local_t2p_l65_f9c133897b_230
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_244 = "internal/dispatch"
                                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = local_t2p_l42_cf6373f4d7_2.get()
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = local_t2p_l45_43479e4ff3_11
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = local_t2p_l43_afdf41e8b9_3.get()
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = local_t2p_l44_98e87f3811_7
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = _roots.keep(_Vector([value_246, value_248, value_252, value_254, value_258], 5))
                                    local_t2p_l67_c324e1f797_259 = _roots.bind(_Cell(value_259))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_261 = _roots.keep(local_t2p_l67_c324e1f797_259)
                                value_262 = value_261
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            value_264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_239, value_241, value_243, value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = value_264
                    except (_Return, _Thrown) as _stmt_error:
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
                value_266 = local_t2p_l46_1d7e83e9bb_15
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_268 = local_t2p_l44_98e87f3811_7
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269)
                        _stmt_stack[-1].append(value_270)
                        local_t2p_l68_7c1e8a52bd_270 = value_270
                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_270)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_272 = local_t2p_l68_7c1e8a52bd_270
                    value_273 = value_272.tag
                    value_274 = value_273 == 0
                    value_275 = value_274
                    if not value_274:
                        value_276 = local_t2p_l68_7c1e8a52bd_270
                        value_277 = value_276.tag
                        value_278 = value_277 == 1
                        value_275 = value_278
                    if value_275:
                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_280)
                        value_279 = value_280
                    else:
                        value_281 = local_t2p_l68_7c1e8a52bd_270
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell("Context")
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell("Context")
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_284, value_285, value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("filter")
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_288, value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_282, value_291)
                        _stmt_stack[-1].append(value_292)
                        value_279 = value_292
                    value_293 = _roots.keep(value_279)
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_267, value_294)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_296 = local_t2p_l47_e24738c294_19
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_298 = local_t2p_l41_2e65edf862_1.get()
                                _stmt_stack[-1].append(value_298)
                                value_299 = _Cell(value_298)
                                _stmt_stack[-1].append(value_299)
                                value_300 = _Cell("_hooks")
                                _stmt_stack[-1].append(value_300)
                                value_301 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_299, value_300)
                                _stmt_stack[-1].append(value_301)
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = local_t2p_l45_43479e4ff3_11
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_304)
                                _stmt_stack[-1].append(value_305)
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_302, value_306)
                                _stmt_stack[-1].append(value_307)
                                local_t2p_l69_b7c6e616fa_307 = value_307
                                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_307)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_309 = local_t2p_l69_b7c6e616fa_307
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_310)
                            if value_311:
                                value_313 = local_t2p_l69_b7c6e616fa_307
                                value_312 = value_313
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_314 = _Vector([], 0)
                                        local_t2p_l70_df915044d4_314 = _roots.bind(_Cell(value_314))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_316 = _roots.keep(local_t2p_l70_df915044d4_314)
                                    value_317 = value_316
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_318)
                                _stmt_stack[-1].append(value_319)
                                value_312 = value_319
                            value_320 = _roots.keep(value_312)
                        local_t2p_l71_410ee583b3_320 = value_320
                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_320)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_322 = local_t2p_l71_410ee583b3_320
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = "filter"
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_323, value_326)
                        _stmt_stack[-1].append(value_327)
                        local_t2p_l72_8a8b358134_327 = value_327
                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_327)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_329 = local_t2p_l71_410ee583b3_320
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = local_t2p_l72_8a8b358134_327
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_330, value_332)
                        _stmt_stack[-1].append(value_333)
                        local_t2p_l73_0c46b7f83c_333 = value_333
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_333)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_335 = local_t2p_l73_0c46b7f83c_333
                    value_336 = _Cell(value_335)
                    _stmt_stack[-1].append(value_336)
                    value_337 = local_t2p_l71_410ee583b3_320
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l72_8a8b358134_327
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_341 = _Cell("")
                            _stmt_stack[-1].append(value_341)
                            value_342 = _Cell(1.0)
                            _stmt_stack[-1].append(value_342)
                            value_343 = _Cell("")
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(False)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell(True)
                            _stmt_stack[-1].append(value_345)
                            value_346 = local_t2p_l40_8779ef86a9_0.get()
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            value_348 = local_t2p_l44_98e87f3811_7
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l46_1d7e83e9bb_15
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            def value_352(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_353 = capture0.get()
                                    value_354 = _Cell(value_353)
                                    value_355 = capture1.get()
                                    value_356 = _Cell(value_355)
                                    value_357 = capture2.get()
                                    value_358 = _Cell(value_357)
                                    return value_352(value_354, value_356, value_358)
                                return _Function(fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_call_871_7a5d5db981), (state, capture0, capture1, capture2,))
                            value_359 = _roots.keep(value_352(value_347, value_349, value_351))
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_341, value_342, value_343, value_344, value_345, value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = _Cell(value_361)
                            _stmt_stack[-1].append(value_362)
                            value_363 = _roots.keep(_Vector([value_362], 1))
                            local_t2p_l74_dfd2936577_363 = _roots.bind(_Cell(value_363))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_365 = _roots.keep(local_t2p_l74_dfd2936577_363)
                        value_366 = value_365
                    value_367 = _Cell(value_366)
                    _stmt_stack[-1].append(value_367)
                    value_368 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_336, value_338, value_340, value_367)
                    _stmt_stack[-1].append(value_368)
                    value_369 = value_368
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_297, value_370)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_372 = local_t2p_l44_98e87f3811_7
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = local_t2p_l47_e24738c294_19
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = local_t2p_l45_43479e4ff3_11
                        value_381 = _Cell(value_380)
                        _stmt_stack[-1].append(value_381)
                        value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = _roots.keep(_Vector([value_375, value_379, value_383], 3))
                        local_t2p_l75_8904cfc5f1_384 = _roots.bind(_Cell(value_384))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_386 = _roots.keep(local_t2p_l75_8904cfc5f1_384)
                    value_387 = value_386
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_388)
                _stmt_stack[-1].append(value_389)
                _roots.operands[0].append(value_389)
                return value_389
            except (_Return, _Thrown) as _stmt_error:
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
                value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_390)
                return value_390
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_9453__f85ad938db = False
def fn_vendor_cordis_src_events_ts_t2p_fn_9453__f85ad938db(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3, local_t2p_l83_8862fa430a_4, local_t2p_l84_b80febd6a6_5, local_t2p_l85_d19e62c43f_6, local_t2p_l86_e42fdd540d_7):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_9453__f85ad938db"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9453__f85ad938db, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9453__f85ad938db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9453__f85ad938db = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3, local_t2p_l83_8862fa430a_4, local_t2p_l84_b80febd6a6_5, local_t2p_l85_d19e62c43f_6, local_t2p_l86_e42fdd540d_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l82_620cd159b2_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("removed")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l80_57d75c6e32_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "waterfall"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_16, value_19)
                        value_21 = value_20
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                        if value_24:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_25 = local_t2p_l86_e42fdd540d_7.get()
                                        local_t2p_l87_b8501ed3b0_25 = value_25
                                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_25)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_27 = local_t2p_l87_b8501ed3b0_25
                                        value_28 = _Cell(value_27)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = "at"
                                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                                        _stmt_stack[-1].append(value_32)
                                        local_t2p_l88_53a4f681e3_32 = value_32
                                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_32)
                                    with _roots.heap.statement_context:
                                        value_34 = local_t2p_l87_b8501ed3b0_25
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l88_53a4f681e3_32
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        local_t2p_l89_8ab40717a2_38 = value_38
                                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_38)
                                    value_40 = local_t2p_l89_8ab40717a2_38
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l87_b8501ed3b0_25
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l88_53a4f681e3_32
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_46 = 1.0
                                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _roots.keep(_Vector([value_50], 1))
                                            local_t2p_l90_7eadb0def4_51 = _roots.bind(_Cell(value_51))
                                        value_53 = _roots.keep(local_t2p_l90_7eadb0def4_51)
                                        value_54 = value_53
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = value_56
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                with _roots.heap.scope_context:
                                    try:
                                        value_61 = _Vector([], 0)
                                        local_t2p_l91_73f9084c56_61 = _roots.bind(_Cell(value_61))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_63 = _roots.keep(local_t2p_l91_73f9084c56_61)
                                    value_64 = value_63
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell("")
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(False)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_58, value_60, value_65, value_66, value_67)
                                _stmt_stack[-1].append(value_68)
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
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_69)
                        return value_69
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
                        value_70 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(True)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_70, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l92_887e886a3b_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l92_887e886a3b_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l92_887e886a3b_72
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = "apply"
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l93_bae8f70828_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l92_887e886a3b_72
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l93_bae8f70828_79
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l94_457d2acd90_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_87 = local_t2p_l94_457d2acd90_85
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = local_t2p_l92_887e886a3b_72
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l93_bae8f70828_79
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_93 = local_t2p_l82_620cd159b2_3.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell("callback")
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_94, value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = local_t2p_l81_ac80d6242e_2.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l86_e42fdd540d_7.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _roots.keep(_Vector([value_97, value_101, value_103], 3))
                            local_t2p_l95_83189293b8_104 = _roots.bind(_Cell(value_104))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_106 = _roots.keep(local_t2p_l95_83189293b8_104)
                        value_107 = value_106
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = value_109
                _roots.operands[0].append(value_110)
                return value_110
            except (_Return, _Thrown) as _stmt_error:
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
                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_111)
                return value_111
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_10162_097e493bc5 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_10162_097e493bc5(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_10162_097e493bc5"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_10162_097e493bc5, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_10162_097e493bc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_10162_097e493bc5 = True
    with state._heap.frame(state, (local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l173_06567c6827_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("status")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "rejected"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f = False
def fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f, unit_930ccb153bdb, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_3710ce0a4f = True
    with state._heap.frame(state, (local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l249_fdaedc4341_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l249_fdaedc4341_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:9914:9936:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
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
                value_14 = local_t2p_l249_fdaedc4341_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l248_babe08786a_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_98_11154e5961(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_98_11154e5961, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_98_11154e5961), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_98_293a608d88 = False
def fn_vendor_cordis_src_events_ts_t2p_async_98_293a608d88(state, local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_98_293a608d88"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_293a608d88, unit_97e3fc1394c8, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_293a608d88:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_293a608d88 = True
    with state._heap.frame(state, (local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l271_bf8de92c10_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l271_bf8de92c10_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:9886:9900:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l271_bf8de92c10_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l270_e75ef8568a_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_98_a1c4c87990(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_98_a1c4c87990, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_98_a1c4c87990), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_339b1295be = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_339b1295be(state, local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_339b1295be"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_339b1295be, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_97e3fc1394c8, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d52fb743b474, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_339b1295be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_339b1295be = True
    with state._heap.frame(state, (local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2,)) as _roots:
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
                local_t2p_l296_e9b6d1fa5b_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l297_2848b409cc_10 = value_10
                _roots.scopes[-1].append(local_t2p_l297_2848b409cc_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("name")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l298_485020c907_14 = value_14
                _roots.scopes[-1].append(local_t2p_l298_485020c907_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("errors")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l299_75376850f1_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = local_t2p_l294_45012bf809_1.get()
                        local_t2p_l300_5837fcac6d_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_20)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l300_5837fcac6d_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "_resolve"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l301_ffbfeb1fe0_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l300_5837fcac6d_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l301_ffbfeb1fe0_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l302_10e8864d93_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l302_10e8864d93_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l302_10e8864d93_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l300_5837fcac6d_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l301_ffbfeb1fe0_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        try:
                            value_41 = "emit"
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                            value_43 = _Cell(value_42)
                            value_44 = local_t2p_l295_2000fa4f39_2.get()
                            value_45 = _Cell(value_44)
                            value_46 = _Vector([value_43, value_45], 2)
                            local_t2p_l303_3e82642130_46 = _roots.bind(_Cell(value_46))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l303_3e82642130_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l304_f7bf752b09_54 = _roots.bind(_Cell(value_54))
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l296_e9b6d1fa5b_6.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l305_b60955803d_57 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_59 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l304_f7bf752b09_54.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_62, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    local_t2p_l305_b60955803d_57.value = value_64
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_60:
                                if value_60.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l306_e215249c92_64 = _roots.bind(_Cell(value_60.value))
                                        with _roots.heap.statement_context:
                                            value_66 = None
                                            try:
                                                try:
                                                    def value_68():
                                                        with _roots.heap.statement_context:
                                                            value_69 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_71 = local_t2p_l304_f7bf752b09_54.get()
                                                                        _stmt_stack[-1].append(value_71)
                                                                        value_72 = _Cell(value_71)
                                                                        _stmt_stack[-1].append(value_72)
                                                                        value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_72)
                                                                except _Thrown as value_70:
                                                                    if value_70.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l307_165bfd6498_73 = _roots.bind(_Cell(value_70.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_70:
                                                                value_69 = value_70
                                                            if not isinstance(value_69, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_69):
                                                                        pass
                                                                except BaseException as value_70:
                                                                    value_69 = value_70
                                                            if value_69 is not None:
                                                                raise value_69
                                                    value_68()
                                                except _Thrown as value_67:
                                                    if value_67.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l308_3e54626ab3_74 = _roots.bind(_Cell(value_67.value))
                                                    else:
                                                        raise
                                            except BaseException as value_67:
                                                value_66 = value_67
                                            if not isinstance(value_66, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_66):
                                                        pass
                                                except BaseException as value_67:
                                                    value_66 = value_67
                                            if value_66 is not None:
                                                raise value_66
                                        _stmt_stack.append([])
                                        try:
                                            value_76 = local_t2p_l306_e215249c92_64.get()
                                            _stmt_stack[-1].append(value_76)
                                            raise _Thrown("_exception_e18b50ad06c684", value_76, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_60:
                            value_59 = value_60
                        if not isinstance(value_59, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_59):
                                    pass
                            except BaseException as value_60:
                                value_59 = value_60
                        if value_59 is not None:
                            raise value_59
                    value_77 = local_t2p_l305_b60955803d_57.get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_79)
            with _roots.heap.statement_context:
                value_81 = local_t2p_l297_2848b409cc_10
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l309_1a90556cb8_82 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_84 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l304_f7bf752b09_54.get()
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_87, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l309_1a90556cb8_82.value = value_89
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_85:
                                if value_85.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l310_3975a271aa_89 = _roots.bind(_Cell(value_85.value))
                                        with _roots.heap.statement_context:
                                            value_91 = None
                                            try:
                                                try:
                                                    def value_93():
                                                        with _roots.heap.statement_context:
                                                            value_94 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_96 = local_t2p_l304_f7bf752b09_54.get()
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = _Cell(value_96)
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_97)
                                                                except _Thrown as value_95:
                                                                    if value_95.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l311_53ad2dc0e0_98 = _roots.bind(_Cell(value_95.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_95:
                                                                value_94 = value_95
                                                            if not isinstance(value_94, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_94):
                                                                        pass
                                                                except BaseException as value_95:
                                                                    value_94 = value_95
                                                            if value_94 is not None:
                                                                raise value_94
                                                    value_93()
                                                except _Thrown as value_92:
                                                    if value_92.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l312_ab6f8b126c_99 = _roots.bind(_Cell(value_92.value))
                                                    else:
                                                        raise
                                            except BaseException as value_92:
                                                value_91 = value_92
                                            if not isinstance(value_91, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_91):
                                                        pass
                                                except BaseException as value_92:
                                                    value_91 = value_92
                                            if value_91 is not None:
                                                raise value_91
                                        _stmt_stack.append([])
                                        try:
                                            value_101 = local_t2p_l310_3975a271aa_89.get()
                                            _stmt_stack[-1].append(value_101)
                                            raise _Thrown("_exception_e18b50ad06c684", value_101, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_85:
                            value_84 = value_85
                        if not isinstance(value_84, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_84):
                                    pass
                            except BaseException as value_85:
                                value_84 = value_85
                        if value_84 is not None:
                            raise value_84
                    value_102 = local_t2p_l309_1a90556cb8_82.get()
                    _stmt_stack[-1].append(value_102)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_104)
            with _roots.heap.statement_context:
                value_106 = local_t2p_l298_485020c907_14
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l313_f74b5ddcdd_107 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_109 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l304_f7bf752b09_54.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_112, value_113)
                                    _stmt_stack[-1].append(value_114)
                                    local_t2p_l313_f74b5ddcdd_107.value = value_114
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_110:
                                if value_110.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l314_1c638b37ab_114 = _roots.bind(_Cell(value_110.value))
                                        with _roots.heap.statement_context:
                                            value_116 = None
                                            try:
                                                try:
                                                    def value_118():
                                                        with _roots.heap.statement_context:
                                                            value_119 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_121 = local_t2p_l304_f7bf752b09_54.get()
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = _Cell(value_121)
                                                                        _stmt_stack[-1].append(value_122)
                                                                        value_123 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_122)
                                                                except _Thrown as value_120:
                                                                    if value_120.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l315_124c45f2b1_123 = _roots.bind(_Cell(value_120.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_120:
                                                                value_119 = value_120
                                                            if not isinstance(value_119, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_119):
                                                                        pass
                                                                except BaseException as value_120:
                                                                    value_119 = value_120
                                                            if value_119 is not None:
                                                                raise value_119
                                                    value_118()
                                                except _Thrown as value_117:
                                                    if value_117.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l316_152145f1e3_124 = _roots.bind(_Cell(value_117.value))
                                                    else:
                                                        raise
                                            except BaseException as value_117:
                                                value_116 = value_117
                                            if not isinstance(value_116, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_116):
                                                        pass
                                                except BaseException as value_117:
                                                    value_116 = value_117
                                            if value_116 is not None:
                                                raise value_116
                                        _stmt_stack.append([])
                                        try:
                                            value_126 = local_t2p_l314_1c638b37ab_114.get()
                                            _stmt_stack[-1].append(value_126)
                                            raise _Thrown("_exception_e18b50ad06c684", value_126, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_110:
                            value_109 = value_110
                        if not isinstance(value_109, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_109):
                                    pass
                            except BaseException as value_110:
                                value_109 = value_110
                        if value_109 is not None:
                            raise value_109
                    value_127 = local_t2p_l313_f74b5ddcdd_107.get()
                    _stmt_stack[-1].append(value_127)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_129)
            _stmt_stack.append([])
            try:
                value_131 = local_t2p_l304_f7bf752b09_54.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(3.0)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_132, value_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l299_75376850f1_18.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                with _roots.heap.scope_context:
                    try:
                        value_137 = _Vector([], 0)
                        local_t2p_l317_421895d534_137 = _roots.bind(_Cell(value_137))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = _roots.keep(local_t2p_l317_421895d534_137)
                    value_140 = value_139
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_143)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_145 = local_t2p_l297_2848b409cc_10
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l318_9016ab678c_149 = _roots.bind(_Cell(value_149))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l318_9016ab678c_149.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(0.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_152, value_153)
                        local_t2p_l319_55f9447d0a_154 = value_154
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_156 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_158 = local_t2p_l319_55f9447d0a_154
                                            value_159 = value_158 >= 0.0
                                            value_160 = value_159
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_160:
                                            break
                                        try:
                                            def value_161():
                                                nonlocal local_t2p_l319_55f9447d0a_154
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_162 = local_t2p_l318_9016ab678c_149.get()
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = _Cell(value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = local_t2p_l319_55f9447d0a_154
                                                        value_165 = _Cell(value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_163, value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        local_t2p_l320_011cf9de93_166 = value_166
                                                        _roots.scopes[-1].append(local_t2p_l320_011cf9de93_166)
                                                    with _roots.heap.statement_context:
                                                        value_168 = local_t2p_l320_011cf9de93_166
                                                        value_169 = _Cell(value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = _Cell("removed")
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                                                        if value_173:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_174 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_176 = _Cell("result")
                                                                        _stmt_stack[-1].append(value_176)
                                                                        value_177 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_177)
                                                                        value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_176, value_177)
                                                                        _stmt_stack[-1].append(value_178)
                                                                        local_t2p_l321_fbd27d887b_178 = _roots.bind(_Cell(value_178))
                                                                    with _roots.heap.statement_context:
                                                                        value_180 = local_t2p_l321_fbd27d887b_178.get()
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = _Cell(value_180)
                                                                        _stmt_stack[-1].append(value_181)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_182 = _Cell("Reflect")
                                                                                _stmt_stack[-1].append(value_182)
                                                                                value_183 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_183)
                                                                                value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_182, value_183)
                                                                                _stmt_stack[-1].append(value_184)
                                                                                local_t2p_l322_de35ee4485_184 = value_184
                                                                                _roots.scopes[-1].append(local_t2p_l322_de35ee4485_184)
                                                                            with _roots.heap.statement_context:
                                                                                value_186 = local_t2p_l322_de35ee4485_184
                                                                                value_187 = _Cell(value_186)
                                                                                _stmt_stack[-1].append(value_187)
                                                                                value_188 = "apply"
                                                                                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
                                                                                _stmt_stack[-1].append(value_189)
                                                                                value_190 = _Cell(value_189)
                                                                                _stmt_stack[-1].append(value_190)
                                                                                value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_187, value_190)
                                                                                _stmt_stack[-1].append(value_191)
                                                                                local_t2p_l323_ed570822ba_191 = value_191
                                                                                _roots.scopes[-1].append(local_t2p_l323_ed570822ba_191)
                                                                            with _roots.heap.statement_context:
                                                                                value_193 = local_t2p_l322_de35ee4485_184
                                                                                value_194 = _Cell(value_193)
                                                                                _stmt_stack[-1].append(value_194)
                                                                                value_195 = local_t2p_l323_ed570822ba_191
                                                                                value_196 = _Cell(value_195)
                                                                                _stmt_stack[-1].append(value_196)
                                                                                value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_194, value_196)
                                                                                _stmt_stack[-1].append(value_197)
                                                                                local_t2p_l324_b4cf9a5979_197 = value_197
                                                                                _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_197)
                                                                            value_199 = local_t2p_l324_b4cf9a5979_197
                                                                            value_200 = _Cell(value_199)
                                                                            _stmt_stack[-1].append(value_200)
                                                                            value_201 = local_t2p_l322_de35ee4485_184
                                                                            value_202 = _Cell(value_201)
                                                                            _stmt_stack[-1].append(value_202)
                                                                            value_203 = local_t2p_l323_ed570822ba_191
                                                                            value_204 = _Cell(value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_205 = local_t2p_l320_011cf9de93_166
                                                                                    value_206 = _Cell(value_205)
                                                                                    _stmt_stack[-1].append(value_206)
                                                                                    value_207 = _Cell("callback")
                                                                                    _stmt_stack[-1].append(value_207)
                                                                                    value_208 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_206, value_207)
                                                                                    _stmt_stack[-1].append(value_208)
                                                                                    value_209 = _Cell(value_208)
                                                                                    _stmt_stack[-1].append(value_209)
                                                                                    value_210 = local_t2p_l296_e9b6d1fa5b_6.get()
                                                                                    _stmt_stack[-1].append(value_210)
                                                                                    value_211 = _Cell(value_210)
                                                                                    _stmt_stack[-1].append(value_211)
                                                                                    value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211)
                                                                                    _stmt_stack[-1].append(value_212)
                                                                                    value_213 = _Cell(value_212)
                                                                                    _stmt_stack[-1].append(value_213)
                                                                                    value_214 = local_t2p_l295_2000fa4f39_2.get()
                                                                                    _stmt_stack[-1].append(value_214)
                                                                                    value_215 = _Cell(value_214)
                                                                                    _stmt_stack[-1].append(value_215)
                                                                                    value_216 = _roots.keep(_Vector([value_209, value_213, value_215], 3))
                                                                                    local_t2p_l325_70cef00322_216 = _roots.bind(_Cell(value_216))
                                                                                value_218 = _roots.keep(local_t2p_l325_70cef00322_216)
                                                                                value_219 = value_218
                                                                            value_220 = _Cell(value_219)
                                                                            _stmt_stack[-1].append(value_220)
                                                                            value_221 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_200, value_202, value_204, value_220)
                                                                            _stmt_stack[-1].append(value_221)
                                                                            value_222 = value_221
                                                                        value_223 = _Cell(value_222)
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_223)
                                                                    with _roots.heap.statement_context:
                                                                        value_225 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                        _stmt_stack[-1].append(value_225)
                                                                        value_226 = _Cell(value_225)
                                                                        _stmt_stack[-1].append(value_226)
                                                                        value_227 = _Cell("isObject")
                                                                        _stmt_stack[-1].append(value_227)
                                                                        value_228 = _Cell("isObject")
                                                                        _stmt_stack[-1].append(value_228)
                                                                        value_229 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_226, value_227, value_228)
                                                                        _stmt_stack[-1].append(value_229)
                                                                        value_230 = _Cell(value_229)
                                                                        _stmt_stack[-1].append(value_230)
                                                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_231)
                                                                        value_232 = _Cell(value_231)
                                                                        _stmt_stack[-1].append(value_232)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_233 = local_t2p_l321_fbd27d887b_178.get()
                                                                                _stmt_stack[-1].append(value_233)
                                                                                value_234 = _Cell(value_233)
                                                                                _stmt_stack[-1].append(value_234)
                                                                                value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_234)
                                                                                _stmt_stack[-1].append(value_235)
                                                                                value_236 = _Cell(value_235)
                                                                                _stmt_stack[-1].append(value_236)
                                                                                value_237 = _roots.keep(_Vector([value_236], 1))
                                                                                local_t2p_l326_c078a6d1d4_237 = _roots.bind(_Cell(value_237))
                                                                            value_239 = _roots.keep(local_t2p_l326_c078a6d1d4_237)
                                                                            value_240 = value_239
                                                                        value_241 = _Cell(value_240)
                                                                        _stmt_stack[-1].append(value_241)
                                                                        value_242 = _Cell("isObject")
                                                                        _stmt_stack[-1].append(value_242)
                                                                        value_243 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_243)
                                                                        value_244 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_230, value_232, value_241, value_242, value_243)
                                                                        _stmt_stack[-1].append(value_244)
                                                                        value_245 = _Cell(value_244)
                                                                        _stmt_stack[-1].append(value_245)
                                                                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_245)
                                                                        if value_246:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_247():
                                                                                            nonlocal local_t2p_l319_55f9447d0a_154
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_248 = _Cell("Promise")
                                                                                                    _stmt_stack[-1].append(value_248)
                                                                                                    value_249 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_249)
                                                                                                    value_250 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_248, value_249)
                                                                                                    _stmt_stack[-1].append(value_250)
                                                                                                    local_t2p_l327_e6eb69a503_250 = value_250
                                                                                                    _roots.scopes[-1].append(local_t2p_l327_e6eb69a503_250)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_252 = local_t2p_l327_e6eb69a503_250
                                                                                                    value_253 = _Cell(value_252)
                                                                                                    _stmt_stack[-1].append(value_253)
                                                                                                    value_254 = "resolve"
                                                                                                    value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                                                                                                    _stmt_stack[-1].append(value_255)
                                                                                                    value_256 = _Cell(value_255)
                                                                                                    _stmt_stack[-1].append(value_256)
                                                                                                    value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_253, value_256)
                                                                                                    _stmt_stack[-1].append(value_257)
                                                                                                    local_t2p_l328_670452ffce_257 = value_257
                                                                                                    _roots.scopes[-1].append(local_t2p_l328_670452ffce_257)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_259 = local_t2p_l327_e6eb69a503_250
                                                                                                    value_260 = _Cell(value_259)
                                                                                                    _stmt_stack[-1].append(value_260)
                                                                                                    value_261 = local_t2p_l328_670452ffce_257
                                                                                                    value_262 = _Cell(value_261)
                                                                                                    _stmt_stack[-1].append(value_262)
                                                                                                    value_263 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_260, value_262)
                                                                                                    _stmt_stack[-1].append(value_263)
                                                                                                    local_t2p_l329_66e44cccec_263 = value_263
                                                                                                    _roots.scopes[-1].append(local_t2p_l329_66e44cccec_263)
                                                                                                value_265 = local_t2p_l329_66e44cccec_263
                                                                                                value_266 = _Cell(value_265)
                                                                                                _stmt_stack[-1].append(value_266)
                                                                                                value_267 = local_t2p_l327_e6eb69a503_250
                                                                                                value_268 = _Cell(value_267)
                                                                                                _stmt_stack[-1].append(value_268)
                                                                                                value_269 = local_t2p_l328_670452ffce_257
                                                                                                value_270 = _Cell(value_269)
                                                                                                _stmt_stack[-1].append(value_270)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_271 = local_t2p_l321_fbd27d887b_178.get()
                                                                                                        _stmt_stack[-1].append(value_271)
                                                                                                        value_272 = _Cell(value_271)
                                                                                                        _stmt_stack[-1].append(value_272)
                                                                                                        value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                                                                                                        _stmt_stack[-1].append(value_273)
                                                                                                        value_274 = _Cell(value_273)
                                                                                                        _stmt_stack[-1].append(value_274)
                                                                                                        value_275 = _roots.keep(_Vector([value_274], 1))
                                                                                                        local_t2p_l330_a7a556d2e6_275 = _roots.bind(_Cell(value_275))
                                                                                                    value_277 = _roots.keep(local_t2p_l330_a7a556d2e6_275)
                                                                                                    value_278 = value_277
                                                                                                value_279 = _Cell(value_278)
                                                                                                _stmt_stack[-1].append(value_279)
                                                                                                value_280 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_266, value_268, value_270, value_279)
                                                                                                _stmt_stack[-1].append(value_280)
                                                                                                value_281 = value_280
                                                                                            return value_281
                                                                                        value_282 = _roots.keep(value_247())
                                                                                        local_t2p_l331_04a0b96ad3_282 = value_282
                                                                                        _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_282)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_284 = local_t2p_l331_04a0b96ad3_282
                                                                                        value_285 = _Cell(value_284)
                                                                                        _stmt_stack[-1].append(value_285)
                                                                                        value_286 = "catch"
                                                                                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                                                                                        _stmt_stack[-1].append(value_287)
                                                                                        value_288 = _Cell(value_287)
                                                                                        _stmt_stack[-1].append(value_288)
                                                                                        value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_285, value_288)
                                                                                        _stmt_stack[-1].append(value_289)
                                                                                        local_t2p_l332_2e8e5cea2c_289 = value_289
                                                                                        _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_289)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_291 = local_t2p_l331_04a0b96ad3_282
                                                                                        value_292 = _Cell(value_291)
                                                                                        _stmt_stack[-1].append(value_292)
                                                                                        value_293 = local_t2p_l332_2e8e5cea2c_289
                                                                                        value_294 = _Cell(value_293)
                                                                                        _stmt_stack[-1].append(value_294)
                                                                                        value_295 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_292, value_294)
                                                                                        _stmt_stack[-1].append(value_295)
                                                                                        local_t2p_l333_c4a0bbdee7_295 = value_295
                                                                                        _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_295)
                                                                                    value_297 = local_t2p_l333_c4a0bbdee7_295
                                                                                    value_298 = _Cell(value_297)
                                                                                    _stmt_stack[-1].append(value_298)
                                                                                    value_299 = local_t2p_l331_04a0b96ad3_282
                                                                                    value_300 = _Cell(value_299)
                                                                                    _stmt_stack[-1].append(value_300)
                                                                                    value_301 = local_t2p_l332_2e8e5cea2c_289
                                                                                    value_302 = _Cell(value_301)
                                                                                    _stmt_stack[-1].append(value_302)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_303 = _Cell("")
                                                                                            _stmt_stack[-1].append(value_303)
                                                                                            value_304 = _Cell(1.0)
                                                                                            _stmt_stack[-1].append(value_304)
                                                                                            value_305 = _Cell("")
                                                                                            _stmt_stack[-1].append(value_305)
                                                                                            value_306 = _Cell(False)
                                                                                            _stmt_stack[-1].append(value_306)
                                                                                            value_307 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_307)
                                                                                            value_308 = local_t2p_l293_f687b2b006_0.get()
                                                                                            _stmt_stack[-1].append(value_308)
                                                                                            value_309 = _Cell(value_308)
                                                                                            _stmt_stack[-1].append(value_309)
                                                                                            value_310 = local_t2p_l320_011cf9de93_166
                                                                                            value_311 = _Cell(value_310)
                                                                                            _stmt_stack[-1].append(value_311)
                                                                                            def value_312(capture0, capture1):
                                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                                    return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                                def clone():
                                                                                                    value_313 = capture0.get()
                                                                                                    value_314 = _Cell(value_313)
                                                                                                    value_315 = capture1.get()
                                                                                                    value_316 = _storage._copy_e18b50ad06c684(value_315, True)
                                                                                                    value_317 = _Cell(value_316)
                                                                                                    return value_312(value_314, value_317)
                                                                                                return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465), (state, capture0, capture1,))
                                                                                            value_318 = _roots.keep(value_312(value_309, value_311))
                                                                                            value_319 = _Cell(value_318)
                                                                                            _stmt_stack[-1].append(value_319)
                                                                                            value_320 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_303, value_304, value_305, value_306, value_307, value_319)
                                                                                            _stmt_stack[-1].append(value_320)
                                                                                            value_321 = _Cell(value_320)
                                                                                            _stmt_stack[-1].append(value_321)
                                                                                            value_322 = _roots.keep(_Vector([value_321], 1))
                                                                                            local_t2p_l334_b526001ead_322 = _roots.bind(_Cell(value_322))
                                                                                        value_324 = _roots.keep(local_t2p_l334_b526001ead_322)
                                                                                        value_325 = value_324
                                                                                    value_326 = _Cell(value_325)
                                                                                    _stmt_stack[-1].append(value_326)
                                                                                    value_327 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_298, value_300, value_302, value_326)
                                                                                    _stmt_stack[-1].append(value_327)
                                                                                    value_328 = value_327
                                                                        else:
                                                                            pass
                                                            except _Thrown as value_175:
                                                                if value_175.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l335_a902c26e78_328 = _roots.bind(_Cell(value_175.value))
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_330 = local_t2p_l299_75376850f1_18.get()
                                                                                    _stmt_stack[-1].append(value_330)
                                                                                    value_331 = _Cell(value_330)
                                                                                    _stmt_stack[-1].append(value_331)
                                                                                    value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331)
                                                                                    _stmt_stack[-1].append(value_332)
                                                                                    local_t2p_l336_38fbb941ca_332 = value_332
                                                                                    _roots.scopes[-1].append(local_t2p_l336_38fbb941ca_332)
                                                                                with _roots.heap.statement_context:
                                                                                    value_334 = local_t2p_l336_38fbb941ca_332
                                                                                    value_335 = _Cell(value_334)
                                                                                    _stmt_stack[-1].append(value_335)
                                                                                    value_336 = "push"
                                                                                    value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_336,))
                                                                                    _stmt_stack[-1].append(value_337)
                                                                                    value_338 = _Cell(value_337)
                                                                                    _stmt_stack[-1].append(value_338)
                                                                                    value_339 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_335, value_338)
                                                                                    _stmt_stack[-1].append(value_339)
                                                                                    local_t2p_l337_e2a8cb9c5b_339 = value_339
                                                                                    _roots.scopes[-1].append(local_t2p_l337_e2a8cb9c5b_339)
                                                                                with _roots.heap.statement_context:
                                                                                    value_341 = local_t2p_l336_38fbb941ca_332
                                                                                    value_342 = _Cell(value_341)
                                                                                    _stmt_stack[-1].append(value_342)
                                                                                    value_343 = local_t2p_l337_e2a8cb9c5b_339
                                                                                    value_344 = _Cell(value_343)
                                                                                    _stmt_stack[-1].append(value_344)
                                                                                    value_345 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_342, value_344)
                                                                                    _stmt_stack[-1].append(value_345)
                                                                                    local_t2p_l338_73e917c1d2_345 = value_345
                                                                                    _roots.scopes[-1].append(local_t2p_l338_73e917c1d2_345)
                                                                                value_347 = local_t2p_l338_73e917c1d2_345
                                                                                value_348 = _Cell(value_347)
                                                                                _stmt_stack[-1].append(value_348)
                                                                                value_349 = local_t2p_l336_38fbb941ca_332
                                                                                value_350 = _Cell(value_349)
                                                                                _stmt_stack[-1].append(value_350)
                                                                                value_351 = local_t2p_l337_e2a8cb9c5b_339
                                                                                value_352 = _Cell(value_351)
                                                                                _stmt_stack[-1].append(value_352)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_353 = local_t2p_l335_a902c26e78_328.get()
                                                                                        value_354 = _Cell(value_353)
                                                                                        value_355 = _Vector([value_354], 1)
                                                                                        local_t2p_l339_697156627f_355 = _roots.bind(_Cell(value_355))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_357 = _roots.keep(local_t2p_l339_697156627f_355)
                                                                                    value_358 = value_357
                                                                                value_359 = _Cell(value_358)
                                                                                _stmt_stack[-1].append(value_359)
                                                                                value_360 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_348, value_350, value_352, value_359)
                                                                                _stmt_stack[-1].append(value_360)
                                                                                value_361 = value_360
                                                                else:
                                                                    raise
                                                        except BaseException as value_175:
                                                            value_174 = value_175
                                                        if not isinstance(value_174, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_174):
                                                                    pass
                                                            except BaseException as value_175:
                                                                value_174 = value_175
                                                        if value_174 is not None:
                                                            raise value_174
                                            value_161()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_362():
                                                nonlocal local_t2p_l319_55f9447d0a_154
                                                _stmt_stack.append([])
                                                try:
                                                    value_363 = local_t2p_l318_9016ab678c_149.get()
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = _Cell(value_363)
                                                    _stmt_stack[-1].append(value_364)
                                                    value_365 = local_t2p_l319_55f9447d0a_154
                                                    value_366 = value_365 + 1.0
                                                    value_367 = _Cell(value_366)
                                                    _stmt_stack[-1].append(value_367)
                                                    value_368 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_364, value_367)
                                                    local_t2p_l319_55f9447d0a_154 = value_368
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_362()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_157:
                                if value_157.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l340_8671252379_368 = _roots.bind(_Cell(value_157.value))
                                        with _roots.heap.statement_context:
                                            value_370 = None
                                            try:
                                                try:
                                                    def value_372():
                                                        nonlocal local_t2p_l319_55f9447d0a_154
                                                        with _roots.heap.statement_context:
                                                            value_373 = local_t2p_l318_9016ab678c_149.get()
                                                            _stmt_stack[-1].append(value_373)
                                                            value_374 = _Cell(value_373)
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_374)
                                                    value_372()
                                                except _Thrown as value_371:
                                                    if value_371.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l341_e05c5baa67_375 = _roots.bind(_Cell(value_371.value))
                                                    else:
                                                        raise
                                            except BaseException as value_371:
                                                value_370 = value_371
                                            if not isinstance(value_370, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_370):
                                                        pass
                                                except BaseException as value_371:
                                                    value_370 = value_371
                                            if value_370 is not None:
                                                raise value_370
                                        _stmt_stack.append([])
                                        try:
                                            value_377 = local_t2p_l340_8671252379_368.get()
                                            _stmt_stack[-1].append(value_377)
                                            raise _Thrown("_exception_e18b50ad06c684", value_377, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_157:
                            value_156 = value_157
                        if not isinstance(value_156, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_156):
                                    _stmt_stack.append([])
                                    try:
                                        value_378 = local_t2p_l318_9016ab678c_149.get()
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = _Cell(value_378)
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_379)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_157:
                                value_156 = value_157
                        if value_156 is not None:
                            raise value_156
            _stmt_stack.append([])
            try:
                value_381 = _Cell("vendor_cordis_src_events_ts:566")
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell("aggregate")
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell(2.0)
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell("")
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(True)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(True)
                _stmt_stack[-1].append(value_386)
                def value_387():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_ven_f159de8bbe(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_387()
                    return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_ven_f159de8bbe, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_ven_f159de8bbe), (state, ))
                value_388 = _roots.keep(value_387())
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_381, value_382, value_383, value_384, value_385, value_386, value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell(value_390)
                _stmt_stack[-1].append(value_391)
                value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_394 = local_t2p_l298_485020c907_14
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        value_396 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = local_t2p_l299_75376850f1_18.get()
                        _stmt_stack[-1].append(value_398)
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = _roots.keep(_Vector([value_397, value_401], 2))
                        local_t2p_l342_b343c6b969_402 = _roots.bind(_Cell(value_402))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_404 = _roots.keep(local_t2p_l342_b343c6b969_402)
                    value_405 = value_404
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell("aggregate")
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell(True)
                _stmt_stack[-1].append(value_408)
                value_409 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_391, value_393, value_406, value_407, value_408)
                _stmt_stack[-1].append(value_409)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_410)
                raise _Return(value_410)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd(state, local_t2p_l352_a99d0414e6_0, local_t2p_l353_e7ab0aad91_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd, unit_1b02ac5f846c, unit_978244ecfe9e, unit_98b689c1db8d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c5c859d1cd = True
    with state._heap.frame(state, (local_t2p_l352_a99d0414e6_0, local_t2p_l353_e7ab0aad91_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l353_e7ab0aad91_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l353_e7ab0aad91_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l352_a99d0414e6_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_74cefa4db8(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_74cefa4db8, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_74cefa4db8), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l353_e7ab0aad91_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l352_a99d0414e6_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_11_2f18e8904b(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_11_2f18e8904b, invoke, clone, state._function_code(unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_async_11_2f18e8904b), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272(state, local_t2p_l387_4172b1a838_0, local_t2p_l388_6f31287587_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272, unit_930ccb153bdb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_185d499272 = True
    with state._heap.frame(state, (local_t2p_l387_4172b1a838_0, local_t2p_l388_6f31287587_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l388_6f31287587_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l388_6f31287587_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("hooks_11477")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l388_6f31287587_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l387_4172b1a838_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_11_db272961ec(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_11_db272961ec, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_11_db272961ec), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_fcfcb0dbc4 = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_fcfcb0dbc4(state, local_t2p_l422_e0d8907585_0, local_t2p_l423_fc274b76e1_1, local_t2p_l424_7b20a309d4_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_fcfcb0dbc4"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_fcfcb0dbc4, unit_232313f05355, unit_2ae09099f07c, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_fcfcb0dbc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_fcfcb0dbc4 = True
    with state._heap.frame(state, (local_t2p_l422_e0d8907585_0, local_t2p_l423_fc274b76e1_1, local_t2p_l424_7b20a309d4_2,)) as _roots:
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
                local_t2p_l425_ecf64a3b95_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l426_7af04a8f4d_10 = value_10
                _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = local_t2p_l423_fc274b76e1_1.get()
                        local_t2p_l427_7597dba74e_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l427_7597dba74e_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l427_7597dba74e_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "_resolve"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l428_bb839307d8_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l428_bb839307d8_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l427_7597dba74e_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l428_bb839307d8_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l429_566fb868c4_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l429_566fb868c4_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l429_566fb868c4_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l427_7597dba74e_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l428_bb839307d8_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = "bail"
                            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l424_7b20a309d4_2.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l430_688a88d892_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l430_688a88d892_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l431_a3c7a6ae7b_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l425_ecf64a3b95_6.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l432_a407c87dff_49 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_51 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l431_a3c7a6ae7b_46.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_54, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l432_a407c87dff_49.value = value_56
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_52:
                                if value_52.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l433_9754cc4ce1_56 = _roots.bind(_Cell(value_52.value))
                                        with _roots.heap.statement_context:
                                            value_58 = None
                                            try:
                                                try:
                                                    def value_60():
                                                        with _roots.heap.statement_context:
                                                            value_61 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_63 = local_t2p_l431_a3c7a6ae7b_46.get()
                                                                        _stmt_stack[-1].append(value_63)
                                                                        value_64 = _Cell(value_63)
                                                                        _stmt_stack[-1].append(value_64)
                                                                        value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_64)
                                                                except _Thrown as value_62:
                                                                    if value_62.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l434_82ee72bd7a_65 = _roots.bind(_Cell(value_62.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_62:
                                                                value_61 = value_62
                                                            if not isinstance(value_61, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_61):
                                                                        pass
                                                                except BaseException as value_62:
                                                                    value_61 = value_62
                                                            if value_61 is not None:
                                                                raise value_61
                                                    value_60()
                                                except _Thrown as value_59:
                                                    if value_59.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l435_db9aa165d2_66 = _roots.bind(_Cell(value_59.value))
                                                    else:
                                                        raise
                                            except BaseException as value_59:
                                                value_58 = value_59
                                            if not isinstance(value_58, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_58):
                                                        pass
                                                except BaseException as value_59:
                                                    value_58 = value_59
                                            if value_58 is not None:
                                                raise value_58
                                        _stmt_stack.append([])
                                        try:
                                            value_68 = local_t2p_l433_9754cc4ce1_56.get()
                                            _stmt_stack[-1].append(value_68)
                                            raise _Thrown("_exception_e18b50ad06c684", value_68, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_52:
                            value_51 = value_52
                        if not isinstance(value_51, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_51):
                                    pass
                            except BaseException as value_52:
                                value_51 = value_52
                        if value_51 is not None:
                            raise value_51
                    value_69 = local_t2p_l432_a407c87dff_49.get()
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_71)
            with _roots.heap.statement_context:
                value_73 = local_t2p_l426_7af04a8f4d_10
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l436_f9299e6a57_74 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_76 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l431_a3c7a6ae7b_46.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_79, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    local_t2p_l436_f9299e6a57_74.value = value_81
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_77:
                                if value_77.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l437_889804e607_81 = _roots.bind(_Cell(value_77.value))
                                        with _roots.heap.statement_context:
                                            value_83 = None
                                            try:
                                                try:
                                                    def value_85():
                                                        with _roots.heap.statement_context:
                                                            value_86 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_88 = local_t2p_l431_a3c7a6ae7b_46.get()
                                                                        _stmt_stack[-1].append(value_88)
                                                                        value_89 = _Cell(value_88)
                                                                        _stmt_stack[-1].append(value_89)
                                                                        value_90 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_89)
                                                                except _Thrown as value_87:
                                                                    if value_87.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l438_aa2616c465_90 = _roots.bind(_Cell(value_87.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_87:
                                                                value_86 = value_87
                                                            if not isinstance(value_86, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_86):
                                                                        pass
                                                                except BaseException as value_87:
                                                                    value_86 = value_87
                                                            if value_86 is not None:
                                                                raise value_86
                                                    value_85()
                                                except _Thrown as value_84:
                                                    if value_84.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l439_3c123da189_91 = _roots.bind(_Cell(value_84.value))
                                                    else:
                                                        raise
                                            except BaseException as value_84:
                                                value_83 = value_84
                                            if not isinstance(value_83, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_83):
                                                        pass
                                                except BaseException as value_84:
                                                    value_83 = value_84
                                            if value_83 is not None:
                                                raise value_83
                                        _stmt_stack.append([])
                                        try:
                                            value_93 = local_t2p_l437_889804e607_81.get()
                                            _stmt_stack[-1].append(value_93)
                                            raise _Thrown("_exception_e18b50ad06c684", value_93, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_77:
                            value_76 = value_77
                        if not isinstance(value_76, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_76):
                                    pass
                            except BaseException as value_77:
                                value_76 = value_77
                        if value_76 is not None:
                            raise value_76
                    value_94 = local_t2p_l436_f9299e6a57_74.get()
                    _stmt_stack[-1].append(value_94)
                    value_95 = value_94
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_96)
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l431_a3c7a6ae7b_46.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(2.0)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_99, value_100)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_102 = local_t2p_l426_7af04a8f4d_10
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l440_8d797c0d3a_106 = _roots.bind(_Cell(value_106))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l440_8d797c0d3a_106.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(0.0)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_109, value_110)
                        local_t2p_l441_8510a59661_111 = value_111
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_113 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_115 = local_t2p_l441_8510a59661_111
                                            value_116 = value_115 >= 0.0
                                            value_117 = value_116
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_117:
                                            break
                                        try:
                                            def value_118():
                                                nonlocal local_t2p_l441_8510a59661_111
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_119 = local_t2p_l440_8d797c0d3a_106.get()
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = local_t2p_l441_8510a59661_111
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_120, value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        local_t2p_l442_981916214f_123 = value_123
                                                        _roots.scopes[-1].append(local_t2p_l442_981916214f_123)
                                                    with _roots.heap.statement_context:
                                                        value_125 = _Cell("result")
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _Cell(False)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_125, value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        local_t2p_l443_7cdff1acde_127 = value_127
                                                        _roots.scopes[-1].append(local_t2p_l443_7cdff1acde_127)
                                                    with _roots.heap.statement_context:
                                                        value_129 = local_t2p_l442_981916214f_123
                                                        value_130 = _Cell(value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = _Cell("removed")
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_130, value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_133)
                                                        if value_134:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_135 = local_t2p_l443_7cdff1acde_127
                                                        value_136 = _Cell(value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_137 = _Cell("Reflect")
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = _Cell(True)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_139 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_137, value_138)
                                                                _stmt_stack[-1].append(value_139)
                                                                local_t2p_l444_0c7325cf67_139 = value_139
                                                                _roots.scopes[-1].append(local_t2p_l444_0c7325cf67_139)
                                                            with _roots.heap.statement_context:
                                                                value_141 = local_t2p_l444_0c7325cf67_139
                                                                value_142 = _Cell(value_141)
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = "apply"
                                                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                                                _stmt_stack[-1].append(value_144)
                                                                value_145 = _Cell(value_144)
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_142, value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                local_t2p_l445_8af2c7bced_146 = value_146
                                                                _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_146)
                                                            with _roots.heap.statement_context:
                                                                value_148 = local_t2p_l444_0c7325cf67_139
                                                                value_149 = _Cell(value_148)
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = local_t2p_l445_8af2c7bced_146
                                                                value_151 = _Cell(value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_149, value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                local_t2p_l446_a340583acc_152 = value_152
                                                                _roots.scopes[-1].append(local_t2p_l446_a340583acc_152)
                                                            value_154 = local_t2p_l446_a340583acc_152
                                                            value_155 = _Cell(value_154)
                                                            _stmt_stack[-1].append(value_155)
                                                            value_156 = local_t2p_l444_0c7325cf67_139
                                                            value_157 = _Cell(value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = local_t2p_l445_8af2c7bced_146
                                                            value_159 = _Cell(value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_160 = local_t2p_l442_981916214f_123
                                                                    value_161 = _Cell(value_160)
                                                                    _stmt_stack[-1].append(value_161)
                                                                    value_162 = _Cell("callback")
                                                                    _stmt_stack[-1].append(value_162)
                                                                    value_163 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_161, value_162)
                                                                    _stmt_stack[-1].append(value_163)
                                                                    value_164 = _Cell(value_163)
                                                                    _stmt_stack[-1].append(value_164)
                                                                    value_165 = local_t2p_l425_ecf64a3b95_6.get()
                                                                    _stmt_stack[-1].append(value_165)
                                                                    value_166 = _Cell(value_165)
                                                                    _stmt_stack[-1].append(value_166)
                                                                    value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166)
                                                                    _stmt_stack[-1].append(value_167)
                                                                    value_168 = _Cell(value_167)
                                                                    _stmt_stack[-1].append(value_168)
                                                                    value_169 = local_t2p_l424_7b20a309d4_2.get()
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = _Cell(value_169)
                                                                    _stmt_stack[-1].append(value_170)
                                                                    value_171 = _roots.keep(_Vector([value_164, value_168, value_170], 3))
                                                                    local_t2p_l447_55e12650b7_171 = _roots.bind(_Cell(value_171))
                                                                value_173 = _roots.keep(local_t2p_l447_55e12650b7_171)
                                                                value_174 = value_173
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_155, value_157, value_159, value_175)
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = value_176
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_178)
                                                    with _roots.heap.statement_context:
                                                        value_180 = _Cell("vendor_cordis_src_events_ts:465")
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = _Cell("isBailed")
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell("")
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _Cell(True)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = _Cell(True)
                                                        _stmt_stack[-1].append(value_185)
                                                        def value_186():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_ven_42f933fab1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_186()
                                                            return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_ven_42f933fab1, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_ven_42f933fab1), (state, ))
                                                        value_187 = _roots.keep(value_186())
                                                        value_188 = _Cell(value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_180, value_181, value_182, value_183, value_184, value_185, value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = _Cell(value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_193 = local_t2p_l443_7cdff1acde_127
                                                                value_194 = _Cell(value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = _Cell(value_195)
                                                                _stmt_stack[-1].append(value_196)
                                                                value_197 = _roots.keep(_Vector([value_196], 1))
                                                                local_t2p_l448_5962b1b3fa_197 = _roots.bind(_Cell(value_197))
                                                            value_199 = _roots.keep(local_t2p_l448_5962b1b3fa_197)
                                                            value_200 = value_199
                                                        value_201 = _Cell(value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = _Cell("isBailed")
                                                        _stmt_stack[-1].append(value_202)
                                                        value_203 = _Cell(True)
                                                        _stmt_stack[-1].append(value_203)
                                                        value_204 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_190, value_192, value_201, value_202, value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                                                        if value_206:
                                                            with _roots.heap.statement_context:
                                                                value_207 = local_t2p_l443_7cdff1acde_127
                                                                value_208 = _Cell(value_207)
                                                                _stmt_stack[-1].append(value_208)
                                                                value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                                                                _stmt_stack[-1].append(value_209)
                                                                raise _Return(value_209)
                                                        else:
                                                            pass
                                            value_118()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_210():
                                                nonlocal local_t2p_l441_8510a59661_111
                                                _stmt_stack.append([])
                                                try:
                                                    value_211 = local_t2p_l440_8d797c0d3a_106.get()
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = _Cell(value_211)
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = local_t2p_l441_8510a59661_111
                                                    value_214 = value_213 + 1.0
                                                    value_215 = _Cell(value_214)
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_212, value_215)
                                                    local_t2p_l441_8510a59661_111 = value_216
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_210()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_114:
                                if value_114.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l449_a4336b834a_216 = _roots.bind(_Cell(value_114.value))
                                        with _roots.heap.statement_context:
                                            value_218 = None
                                            try:
                                                try:
                                                    def value_220():
                                                        nonlocal local_t2p_l441_8510a59661_111
                                                        with _roots.heap.statement_context:
                                                            value_221 = local_t2p_l440_8d797c0d3a_106.get()
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = _Cell(value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_222)
                                                    value_220()
                                                except _Thrown as value_219:
                                                    if value_219.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l450_ac16e4845a_223 = _roots.bind(_Cell(value_219.value))
                                                    else:
                                                        raise
                                            except BaseException as value_219:
                                                value_218 = value_219
                                            if not isinstance(value_218, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_218):
                                                        pass
                                                except BaseException as value_219:
                                                    value_218 = value_219
                                            if value_218 is not None:
                                                raise value_218
                                        _stmt_stack.append([])
                                        try:
                                            value_225 = local_t2p_l449_a4336b834a_216.get()
                                            _stmt_stack[-1].append(value_225)
                                            raise _Thrown("_exception_e18b50ad06c684", value_225, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_114:
                            value_113 = value_114
                        if not isinstance(value_113, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_113):
                                    _stmt_stack.append([])
                                    try:
                                        value_226 = local_t2p_l440_8d797c0d3a_106.get()
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = _Cell(value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_227)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_114:
                                value_113 = value_114
                        if value_113 is not None:
                            raise value_113
            _stmt_stack.append([])
            try:
                value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_229)
                raise _Return(value_229)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa = False
def fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa(state, local_t2p_l494_ab787e6efb_0, local_t2p_l495_67f356c5ec_1, local_t2p_l496_5b2a6fdfe1_2, local_t2p_l497_ae6655a79d_3, local_t2p_l498_469f77a78e_4, local_t2p_l499_e1383f4d52_5, local_t2p_l500_93817ce5d7_6, local_t2p_l501_1fb8749e80_7, local_t2p_l502_99e128b1e4_8, local_t2p_l503_ed16e6bea3_9, local_t2p_l504_6040cb87d3_10):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa, unit_98b689c1db8d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_127_a0220ea8aa = True
    with state._heap.frame(state, (local_t2p_l494_ab787e6efb_0, local_t2p_l495_67f356c5ec_1, local_t2p_l496_5b2a6fdfe1_2, local_t2p_l497_ae6655a79d_3, local_t2p_l498_469f77a78e_4, local_t2p_l499_e1383f4d52_5, local_t2p_l500_93817ce5d7_6, local_t2p_l501_1fb8749e80_7, local_t2p_l502_99e128b1e4_8, local_t2p_l503_ed16e6bea3_9, local_t2p_l504_6040cb87d3_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l494_ab787e6efb_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l495_67f356c5ec_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l496_5b2a6fdfe1_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l497_ae6655a79d_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l498_469f77a78e_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l499_e1383f4d52_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l500_93817ce5d7_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l504_6040cb87d3_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l501_1fb8749e80_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l502_99e128b1e4_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_fn_12788_4286d586ba(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31)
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
            return None
        except _Return as returned:
            return returned.value
