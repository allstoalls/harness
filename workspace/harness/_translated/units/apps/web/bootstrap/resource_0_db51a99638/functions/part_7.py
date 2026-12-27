# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_resource_0_mjs_t2p_module_dependencies___82af5ab52f(state):
    "Generated function: fn_resource_0_mjs_t2p_module_dependencies___82af5ab52f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l8_73d7c64049_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l8_73d7c64049_1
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

def fn_resource_0_mjs_t2p_module_imports____55c36af38f(state):
    "Generated function: fn_resource_0_mjs_t2p_module_imports____55c36af38f"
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

_linked_fn_resource_0_mjs_t2p_call_13041____f799b211f7 = False
def fn_resource_0_mjs_t2p_call_13041____f799b211f7(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3):
    "Generated function: fn_resource_0_mjs_t2p_call_13041____f799b211f7"
    global _linked_fn_resource_0_mjs_t2p_call_13041____f799b211f7, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_13041____f799b211f7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_13041____f799b211f7 = True
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l61_2f58a2b6a6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l58_6c79e4146d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l59_1390630493_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l60_9f8a8b22eb_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_13041____91fba17252(state, value_6, value_8, value_10, value_12)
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

_linked_fn_resource_0_mjs_t2p_construct_326____ba9ca29f69 = False
def fn_resource_0_mjs_t2p_construct_326____ba9ca29f69(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2, local_t2p_l70_df915044d4_3, local_t2p_l71_410ee583b3_4):
    "Generated function: fn_resource_0_mjs_t2p_construct_326____ba9ca29f69"
    global _linked_fn_resource_0_mjs_t2p_construct_326____ba9ca29f69, unit_0f7ae018257e
    if not _linked_fn_resource_0_mjs_t2p_construct_326____ba9ca29f69:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        _linked_fn_resource_0_mjs_t2p_construct_326____ba9ca29f69 = True
    with state._heap.frame(state, (local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2, local_t2p_l70_df915044d4_3, local_t2p_l71_410ee583b3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l67_c324e1f797_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69_b7c6e616fa_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l68_7c1e8a52bd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l70_df915044d4_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l71_410ee583b3_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_ctor_326____d6fd6c937a(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_resource_0_mjs_t2p_class_expression_326__feb1d3ee52 = False
def fn_resource_0_mjs_t2p_class_expression_326__feb1d3ee52(state):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_326__feb1d3ee52"
    global _linked_fn_resource_0_mjs_t2p_class_expression_326__feb1d3ee52, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_326__feb1d3ee52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_326__feb1d3ee52 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("StaleAuthorizationError")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(False)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l72_8a8b358134_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_3)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Error")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l73_0c46b7f83c_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("StaleAuthorizationError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l72_8a8b358134_3
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l73_0c46b7f83c_7
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        def value_14(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return fn_resource_0_mjs_t2p_construct_326____ba9ca29f69(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_15 = capture0.get()
                                value_16 = _Cell(value_15)
                                value_17 = capture1.get()
                                value_18 = _storage._copy_1aae260824799b(value_17, True)
                                value_19 = _Cell(value_18)
                                return value_14(value_16, value_19)
                            return _Function(fn_resource_0_mjs_t2p_construct_326____ba9ca29f69, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_construct_326____ba9ca29f69), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_14(value_11, value_13))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l73_0c46b7f83c_7
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_9, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l74_dfd2936577_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l74_dfd2936577_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l74_dfd2936577_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("prototype")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l75_8904cfc5f1_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l72_8a8b358134_3
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l74_dfd2936577_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l74_dfd2936577_24
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_7058____66c448821f = False
def fn_resource_0_mjs_t2p_fn_7058____66c448821f(state, local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1, local_t2p_l465_674f3ec0aa_2, local_t2p_l466_b2a921a891_3, local_t2p_l467_77efe3b9a4_4, local_t2p_l468_2160f67ed6_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_7058____66c448821f"
    global _linked_fn_resource_0_mjs_t2p_fn_7058____66c448821f, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_7058____66c448821f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_7058____66c448821f = True
    with state._heap.frame(state, (local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1, local_t2p_l465_674f3ec0aa_2, local_t2p_l466_b2a921a891_3, local_t2p_l467_77efe3b9a4_4, local_t2p_l468_2160f67ed6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l467_77efe3b9a4_4.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("options")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("priority")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l469_aa49a37ac2_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l469_aa49a37ac2_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l469_aa49a37ac2_13
                    value_16 = value_15.tag
                    value_17 = value_16 == 0
                    value_18 = value_17
                    if not value_17:
                        value_19 = local_t2p_l469_aa49a37ac2_13
                        value_20 = value_19.tag
                        value_21 = value_20 == 1
                        value_18 = value_21
                    if value_18:
                        value_23 = 0.0
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_22 = value_24
                    else:
                        value_25 = local_t2p_l469_aa49a37ac2_13
                        value_22 = value_25
                    value_26 = _roots.keep(value_22)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l468_2160f67ed6_5.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("options")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("priority")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l470_0dc2b312c2_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l470_0dc2b312c2_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l470_0dc2b312c2_34
                    value_37 = value_36.tag
                    value_38 = value_37 == 0
                    value_39 = value_38
                    if not value_38:
                        value_40 = local_t2p_l470_0dc2b312c2_34
                        value_41 = value_40.tag
                        value_42 = value_41 == 1
                        value_39 = value_42
                    if value_39:
                        value_44 = 0.0
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_44,))
                        _stmt_stack[-1].append(value_45)
                        value_43 = value_45
                    else:
                        value_46 = local_t2p_l470_0dc2b312c2_34
                        value_43 = value_46
                    value_47 = _roots.keep(value_43)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSubtract_356315____6f70862c4f(state, value_27, value_48)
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

_linked_fn_resource_0_mjs_t2p_call_7835____95ae8d90d1 = False
def fn_resource_0_mjs_t2p_call_7835____95ae8d90d1(state, local_t2p_l752_f592c34038_0, local_t2p_l753_373fe7cb50_1, local_t2p_l754_13cbea76dc_2, local_t2p_l755_ee96717f92_3, local_t2p_l756_af3588b420_4):
    "Generated function: fn_resource_0_mjs_t2p_call_7835____95ae8d90d1"
    global _linked_fn_resource_0_mjs_t2p_call_7835____95ae8d90d1, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_7835____95ae8d90d1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_7835____95ae8d90d1 = True
    with state._heap.frame(state, (local_t2p_l752_f592c34038_0, local_t2p_l753_373fe7cb50_1, local_t2p_l754_13cbea76dc_2, local_t2p_l755_ee96717f92_3, local_t2p_l756_af3588b420_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l752_f592c34038_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l753_373fe7cb50_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l754_13cbea76dc_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l755_ee96717f92_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l756_af3588b420_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_method_7835____8652ade48b(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_8828____74c10aaec9 = False
def fn_resource_0_mjs_t2p_fn_8828____74c10aaec9(state, local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1, local_t2p_l849_f06c4e3c00_2, local_t2p_l850_0b696ecda2_3, local_t2p_l851_e0ba5d4a20_4, local_t2p_l852_424eb2d74c_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_8828____74c10aaec9"
    global _linked_fn_resource_0_mjs_t2p_fn_8828____74c10aaec9, unit_3d0c4d3b503e, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_8828____74c10aaec9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_8828____74c10aaec9 = True
    with state._heap.frame(state, (local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1, local_t2p_l849_f06c4e3c00_2, local_t2p_l850_0b696ecda2_3, local_t2p_l851_e0ba5d4a20_4, local_t2p_l852_424eb2d74c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l852_424eb2d74c_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l853_a16b08583d_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l854_15d1a88b43_10 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_12 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l853_a16b08583d_9.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l854_15d1a88b43_10.value = value_17
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_13:
                                if value_13.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l855_9448e4b991_17 = _roots.bind(_Cell(value_13.value))
                                        with _roots.heap.statement_context:
                                            value_19 = None
                                            try:
                                                try:
                                                    def value_21():
                                                        with _roots.heap.statement_context:
                                                            value_22 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_24 = local_t2p_l853_a16b08583d_9.get()
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = _Cell(value_24)
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_25)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l856_5b0935ece8_26 = _roots.bind(_Cell(value_23.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_23:
                                                                value_22 = value_23
                                                            if not isinstance(value_22, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_22):
                                                                        pass
                                                                except BaseException as value_23:
                                                                    value_22 = value_23
                                                            if value_22 is not None:
                                                                raise value_22
                                                    value_21()
                                                except _Thrown as value_20:
                                                    if value_20.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l857_d26d744a14_27 = _roots.bind(_Cell(value_20.value))
                                                    else:
                                                        raise
                                            except BaseException as value_20:
                                                value_19 = value_20
                                            if not isinstance(value_19, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_19):
                                                        pass
                                                except BaseException as value_20:
                                                    value_19 = value_20
                                            if value_19 is not None:
                                                raise value_19
                                        _stmt_stack.append([])
                                        try:
                                            value_29 = local_t2p_l855_9448e4b991_17.get()
                                            _stmt_stack[-1].append(value_29)
                                            raise _Thrown("_exception_1aae260824799b", value_29, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_13:
                            value_12 = value_13
                        if not isinstance(value_12, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_12):
                                    pass
                            except BaseException as value_13:
                                value_12 = value_13
                        if value_12 is not None:
                            raise value_12
                    value_30 = local_t2p_l854_15d1a88b43_10.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30
                local_t2p_l858_b94bc366e1_31 = value_31
                _roots.scopes[-1].append(local_t2p_l858_b94bc366e1_31)
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l853_a16b08583d_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_37 = local_t2p_l858_b94bc366e1_31
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("spec")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        with _roots.heap.scope_context:
                            try:
                                value_42 = 0.0
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_42,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_44)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_41, value_46)
                        value_48 = not (value_47)
                        value_49 = value_48
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l859_766004e18a_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l859_766004e18a_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l859_766004e18a_50
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_53)
                    if value_54:
                        value_56 = local_t2p_l858_b94bc366e1_31
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("parent")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l848_a567c30fd7_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_60, value_62)
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_55 = value_65
                    else:
                        value_66 = local_t2p_l859_766004e18a_50
                        value_55 = value_66
                    value_67 = _roots.keep(value_55)
                raise _Return(value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_9664____b34f339b5a = False
def fn_resource_0_mjs_t2p_fn_9664____b34f339b5a(state, local_t2p_l975_343ca477a0_0, local_t2p_l976_f1addb610b_1, local_t2p_l977_5ddcbbd744_2, local_t2p_l978_83591d0c96_3, local_t2p_l979_34bd622c05_4, local_t2p_l980_a8ab78fe8b_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_9664____b34f339b5a"
    global _linked_fn_resource_0_mjs_t2p_fn_9664____b34f339b5a, unit_3d0c4d3b503e, unit_51fda80c043a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_9664____b34f339b5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_9664____b34f339b5a = True
    with state._heap.frame(state, (local_t2p_l975_343ca477a0_0, local_t2p_l976_f1addb610b_1, local_t2p_l977_5ddcbbd744_2, local_t2p_l978_83591d0c96_3, local_t2p_l979_34bd622c05_4, local_t2p_l980_a8ab78fe8b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l980_a8ab78fe8b_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l981_fdcc19d9fb_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l982_9f3ce3e41f_10 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_12 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l981_fdcc19d9fb_9.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l982_9f3ce3e41f_10.value = value_17
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_13:
                                if value_13.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l983_a39571ced0_17 = _roots.bind(_Cell(value_13.value))
                                        with _roots.heap.statement_context:
                                            value_19 = None
                                            try:
                                                try:
                                                    def value_21():
                                                        with _roots.heap.statement_context:
                                                            value_22 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_24 = local_t2p_l981_fdcc19d9fb_9.get()
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = _Cell(value_24)
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_25)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l984_4cbc439eff_26 = _roots.bind(_Cell(value_23.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_23:
                                                                value_22 = value_23
                                                            if not isinstance(value_22, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_22):
                                                                        pass
                                                                except BaseException as value_23:
                                                                    value_22 = value_23
                                                            if value_22 is not None:
                                                                raise value_22
                                                    value_21()
                                                except _Thrown as value_20:
                                                    if value_20.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l985_b7ab385b8e_27 = _roots.bind(_Cell(value_20.value))
                                                    else:
                                                        raise
                                            except BaseException as value_20:
                                                value_19 = value_20
                                            if not isinstance(value_19, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_19):
                                                        pass
                                                except BaseException as value_20:
                                                    value_19 = value_20
                                            if value_19 is not None:
                                                raise value_19
                                        _stmt_stack.append([])
                                        try:
                                            value_29 = local_t2p_l983_a39571ced0_17.get()
                                            _stmt_stack[-1].append(value_29)
                                            raise _Thrown("_exception_1aae260824799b", value_29, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_13:
                            value_12 = value_13
                        if not isinstance(value_12, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_12):
                                    pass
                            except BaseException as value_13:
                                value_12 = value_13
                        if value_12 is not None:
                            raise value_12
                    value_30 = local_t2p_l982_9f3ce3e41f_10.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30
                local_t2p_l986_7abf4359b2_31 = value_31
                _roots.scopes[-1].append(local_t2p_l986_7abf4359b2_31)
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l981_fdcc19d9fb_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_37 = local_t2p_l986_7abf4359b2_31
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("spec")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        with _roots.heap.scope_context:
                            try:
                                value_42 = 0.0
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_42,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_44)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_41, value_46)
                        value_48 = not (value_47)
                        value_49 = value_48
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l987_128bf4d0e4_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l987_128bf4d0e4_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l987_128bf4d0e4_50
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_53)
                    if value_54:
                        value_56 = local_t2p_l986_7abf4359b2_31
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("parent")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l976_f1addb610b_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_60, value_64)
                        value_66 = value_65
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_55 = value_67
                    else:
                        value_68 = local_t2p_l987_128bf4d0e4_50
                        value_55 = value_68
                    value_69 = _roots.keep(value_55)
                raise _Return(value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_11338____4a13944b9b = False
def fn_resource_0_mjs_t2p_call_11338____4a13944b9b(state, local_t2p_l1386_3afbee3b07_0, local_t2p_l1387_105cce1737_1, local_t2p_l1388_4c3a0f93fa_2, local_t2p_l1389_9c7da1fcaa_3, local_t2p_l1390_68d6b882e2_4):
    "Generated function: fn_resource_0_mjs_t2p_call_11338____4a13944b9b"
    global _linked_fn_resource_0_mjs_t2p_call_11338____4a13944b9b, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_11338____4a13944b9b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_11338____4a13944b9b = True
    with state._heap.frame(state, (local_t2p_l1386_3afbee3b07_0, local_t2p_l1387_105cce1737_1, local_t2p_l1388_4c3a0f93fa_2, local_t2p_l1389_9c7da1fcaa_3, local_t2p_l1390_68d6b882e2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1386_3afbee3b07_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1387_105cce1737_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1388_4c3a0f93fa_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1389_9c7da1fcaa_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1390_68d6b882e2_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_method_11338____f7c7d03c42(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs__initialization_cell____i_7809260fd4 = False
def fn_resource_0_mjs__initialization_cell____i_7809260fd4(state) -> None:
    "Generated function: fn_resource_0_mjs__initialization_cell____i_7809260fd4"
    global _linked_fn_resource_0_mjs__initialization_cell____i_7809260fd4, unit_36522bb3f655
    if not _linked_fn_resource_0_mjs__initialization_cell____i_7809260fd4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        _linked_fn_resource_0_mjs__initialization_cell____i_7809260fd4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_36522bb3f655.fn_resource_0_mjs__initialization_____4a2eb0fa73(state)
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
