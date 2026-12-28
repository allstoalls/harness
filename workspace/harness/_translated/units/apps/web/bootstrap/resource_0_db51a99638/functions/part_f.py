# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_resource_0_mjs_t2p_top_7353____953ef00a1c(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_7353____953ef00a1c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7 = False
def fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7"
    global _linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7, unit_0f7ae018257e, unit_2a4ff9200202, unit_2d3b924127bd, unit_4c2ce7d21b60, unit_508c2b477129, unit_6f581fc356f0, unit_891d62c5f64a, unit_e8a5ae1c6959, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_508c2b477129.fn_resource_0_mjs_t2p_top_1____edaf39b20c(state)
                local_t2p_l28_fa5f01525c_1 = value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_top_1543____a0ad5e0193(state)
                local_t2p_l29_4c5d1997b2_3 = value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_top_1546____894ce31126(state)
                local_t2p_l30_f4b3324412_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_top_6619____babe2c2e9a(state)
                local_t2p_l31_c45a39a612_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_top_6622____c27b858388(state)
                local_t2p_l32_adacdc6612_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = fn_resource_0_mjs_t2p_top_7353____953ef00a1c(state)
                local_t2p_l33_2273933e52_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_top_7356____b246778f40(state)
                local_t2p_l34_ff37ecc8ca_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_top_20680____cb458ae40a(state)
                local_t2p_l35_b2aa569bbd_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_top_20683____314597bf29(state)
                local_t2p_l36_817f2a98e4_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_top_87227____e473e4cd00(state)
                local_t2p_l37_91a9f6584d_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_class_expression_315__24c8327950 = False
def fn_resource_0_mjs_t2p_class_expression_315__24c8327950(state):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_315__24c8327950"
    global _linked_fn_resource_0_mjs_t2p_class_expression_315__24c8327950, unit_2a4ff9200202, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_315__24c8327950:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_315__24c8327950 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("ScriptRealmError")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(False)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l65_f9c133897b_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_3)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l66_5e235f308e_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("ScriptRealmError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l65_f9c133897b_3
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l66_5e235f308e_7
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        def value_14(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_315____924893ad91(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_15 = capture0.get()
                                value_16 = _Cell(value_15)
                                value_17 = capture1.get()
                                value_18 = _storage._copy_1aae260824799b(value_17, True)
                                value_19 = _Cell(value_18)
                                return value_14(value_16, value_19)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_315____924893ad91, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_315____924893ad91), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_14(value_11, value_13))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l66_5e235f308e_7
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_9, value_21, value_23)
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
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l67_c324e1f797_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("prototype")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l68_7c1e8a52bd_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l65_f9c133897b_3
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l67_c324e1f797_24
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
                    value_36 = local_t2p_l67_c324e1f797_24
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

_linked_fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa = False
def fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa = True
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l158_d72a5b5a82_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("options_1112")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("signal")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l159_6525af1b89_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l159_6525af1b89_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l159_6525af1b89_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "throwIfAborted"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l160_dba3228c45_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l160_dba3228c45_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l159_6525af1b89_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l160_dba3228c45_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l161_56399994a4_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l161_56399994a4_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l161_56399994a4_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l159_6525af1b89_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l160_dba3228c45_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l162_8080691cd2_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l162_8080691cd2_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l158_d72a5b5a82_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l155_a896252f35_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l156_cfe87aebb9_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l157_50fb04dc1b_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        return value_47(value_49, value_51, value_53)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_1100_1365_1388__1e89d1d2a6), (state, capture0, capture1, capture2,))
                value_54 = _roots.keep(value_47(value_42, value_44, value_46))
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f = False
def fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f = True
    with state._heap.frame(state, (local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l166_17780fbaaa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l166_17780fbaaa_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c = False
def fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c(state, local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c, unit_36522bb3f655, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c = True
    with state._heap.frame(state, (local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l200_41909c15b8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("factory_1127")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("factory")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l200_41909c15b8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l198_da5bf2b888_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l199_7c77063e68_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_19(value_14, value_16, value_18))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_81____5bec739c79 = False
def fn_resource_0_mjs_t2p_fn_81____5bec739c79(state, local_t2p_l274_814c01004e_0, local_t2p_l275_13f950b6f8_1, local_t2p_l276_55f02fefb6_2, local_t2p_l277_0aa4415d08_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_81____5bec739c79"
    global _linked_fn_resource_0_mjs_t2p_fn_81____5bec739c79, unit_2d3b924127bd, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_81____5bec739c79:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_81____5bec739c79 = True
    with state._heap.frame(state, (local_t2p_l274_814c01004e_0, local_t2p_l275_13f950b6f8_1, local_t2p_l276_55f02fefb6_2, local_t2p_l277_0aa4415d08_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("module")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l278_ed361bf816_7 = value_7
                _roots.scopes[-1].append(local_t2p_l278_ed361bf816_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l278_ed361bf816_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
                value_14 = _Cell("exports")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l279_6d31a1df08_16 = value_16
                _roots.scopes[-1].append(local_t2p_l279_6d31a1df08_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l279_6d31a1df08_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
                value_23 = _Cell("_deepseek_ai_cordis")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l280_ccb2842d97_25 = value_25
                _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("ScriptRealmError")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l281_864fd093f5_29 = value_29
                _roots.scopes[-1].append(local_t2p_l281_864fd093f5_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l281_864fd093f5_29
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_33)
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
            _stmt_stack.append([])
            try:
                value_36 = _Cell("ScriptRealmRegistry")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l282_eccd916f33_38 = value_38
                _roots.scopes[-1].append(local_t2p_l282_eccd916f33_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l282_eccd916f33_38
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l278_ed361bf816_7
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l283_a60f7df81f_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l283_a60f7df81f_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("exports")
                        _stmt_stack[-1].append(value_51)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_52)
                                local_t2p_l284_dfa7d30a39_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_54 = local_t2p_l284_dfa7d30a39_52
                            value_55 = value_54
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_50, value_51, value_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = local_t2p_l283_a60f7df81f_47
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_46, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l279_6d31a1df08_16
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l278_ed361bf816_7
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("exports")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_63, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_72 = _Cell("Object")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(True)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l285_2425caa580_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l285_2425caa580_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l285_2425caa580_74
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = "defineProperties"
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_78,))
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_77, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l286_8dc26dbca8_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l285_2425caa580_74
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l286_8dc26dbca8_81
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_84, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l287_01dde00aec_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l287_01dde00aec_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = local_t2p_l287_01dde00aec_87
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l285_2425caa580_74
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l286_8dc26dbca8_81
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l279_6d31a1df08_16
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_99)
                                    local_t2p_l288_8122bdc4d3_99 = value_99
                                    _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l288_8122bdc4d3_99
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("__esModule")
                                    _stmt_stack[-1].append(value_103)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_104)
                                            local_t2p_l289_4cb4af9464_104 = value_104
                                            _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_104)
                                        with _roots.heap.statement_context:
                                            value_106 = local_t2p_l289_4cb4af9464_104
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell("value")
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = True
                                            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_109,))
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_107, value_108, value_111)
                                        value_113 = local_t2p_l289_4cb4af9464_104
                                        value_114 = value_113
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_102, value_103, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l288_8122bdc4d3_99
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("Symbol")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(True)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_119, value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell("toStringTag")
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_122, value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToOwnKey_122280____5a4ffd26f1(state, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_128)
                                            local_t2p_l290_3751000242_128 = value_128
                                            _roots.scopes[-1].append(local_t2p_l290_3751000242_128)
                                        with _roots.heap.statement_context:
                                            value_130 = local_t2p_l290_3751000242_128
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = _Cell("value")
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = "Module"
                                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_133,))
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_131, value_132, value_135)
                                        value_137 = local_t2p_l290_3751000242_128
                                        value_138 = value_137
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineKeyValue_123560___fe1f9e5b95(state, value_118, value_127, value_139)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_141 = local_t2p_l288_8122bdc4d3_99
                                value_142 = value_141
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _roots.keep(_Vector([value_98, value_143], 2))
                            local_t2p_l291_5809a249c8_144 = _roots.bind(_Cell(value_144))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_146 = _roots.keep(local_t2p_l291_5809a249c8_144)
                        value_147 = value_146
                    value_148 = _Cell(value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_90, value_92, value_94, value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = value_149
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_151 = local_t2p_l280_ccb2842d97_25
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l277_0aa4415d08_3.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                with _roots.heap.scope_context:
                    try:
                        value_157 = "@deepseek-ai/cordis"
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_157,))
                        value_159 = _Cell(value_158)
                        value_160 = _Vector([value_159], 1)
                        local_t2p_l292_88a9b18506_160 = _roots.bind(_Cell(value_160))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_162 = _roots.keep(local_t2p_l292_88a9b18506_160)
                    value_163 = value_162
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("require")
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(True)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_154, value_156, value_164, value_165, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_152, value_168)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l281_864fd093f5_29
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = fn_resource_0_mjs_t2p_class_expression_315__24c8327950(state)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_171, value_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_175 = local_t2p_l282_eccd916f33_38
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l280_ccb2842d97_25
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l281_864fd093f5_29
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_class_expression_573__5b333cdb3a(state, value_178, value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_176, value_182)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_184 = local_t2p_l279_6d31a1df08_16
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                        _stmt_stack[-1].append(value_186)
                        local_t2p_l293_f687b2b006_186 = value_186
                        _roots.scopes[-1].append(local_t2p_l293_f687b2b006_186)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_188 = "ScriptRealmError"
                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_188,))
                        local_t2p_l294_45012bf809_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l294_45012bf809_189)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_191 = local_t2p_l281_864fd093f5_29
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                            _stmt_stack[-1].append(value_193)
                            local_t2p_l295_2000fa4f39_193 = value_193
                            _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_193)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l293_f687b2b006_186
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = local_t2p_l294_45012bf809_189
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l295_2000fa4f39_193
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(True)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_196, value_198, value_200, value_201)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_203 = local_t2p_l295_2000fa4f39_193
                        value_204 = value_203
                    value_205 = _roots.keep(value_204)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_206 = local_t2p_l279_6d31a1df08_16
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                        _stmt_stack[-1].append(value_208)
                        local_t2p_l296_e9b6d1fa5b_208 = value_208
                        _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_208)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_210 = "ScriptRealmRegistry"
                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_210,))
                        local_t2p_l297_2848b409cc_211 = value_211
                        _roots.scopes[-1].append(local_t2p_l297_2848b409cc_211)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_213 = local_t2p_l282_eccd916f33_38
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                            _stmt_stack[-1].append(value_215)
                            local_t2p_l298_485020c907_215 = value_215
                            _roots.scopes[-1].append(local_t2p_l298_485020c907_215)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_217 = local_t2p_l296_e9b6d1fa5b_208
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = local_t2p_l297_2848b409cc_211
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = local_t2p_l298_485020c907_215
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = _Cell(True)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_218, value_220, value_222, value_223)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_225 = local_t2p_l298_485020c907_215
                        value_226 = value_225
                    value_227 = _roots.keep(value_226)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_228 = local_t2p_l279_6d31a1df08_16
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                        _stmt_stack[-1].append(value_230)
                        local_t2p_l299_75376850f1_230 = value_230
                        _roots.scopes[-1].append(local_t2p_l299_75376850f1_230)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_232 = "default"
                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_232,))
                        local_t2p_l300_5837fcac6d_233 = value_233
                        _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_233)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_235 = local_t2p_l282_eccd916f33_38
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                            _stmt_stack[-1].append(value_237)
                            local_t2p_l301_ffbfeb1fe0_237 = value_237
                            _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_237)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_239 = local_t2p_l299_75376850f1_230
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = local_t2p_l300_5837fcac6d_233
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = local_t2p_l301_ffbfeb1fe0_237
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(True)
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_240, value_242, value_244, value_245)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_247 = local_t2p_l301_ffbfeb1fe0_237
                        value_248 = value_247
                    value_249 = _roots.keep(value_248)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_250 = local_t2p_l278_ed361bf816_7
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell("exports")
                _stmt_stack[-1].append(value_254)
                value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_253, value_254)
                _stmt_stack[-1].append(value_255)
                _roots.operands[0].append(value_255)
                return value_255
            except (_Return, _Thrown) as _stmt_error:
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
                value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_256)
                return value_256
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440 = False
def fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440(state, local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2, local_t2p_l447_55e12650b7_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440, unit_51fda80c043a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440 = True
    with state._heap.frame(state, (local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2, local_t2p_l447_55e12650b7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l447_55e12650b7_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("frame_5523")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l448_5962b1b3fa_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l448_5962b1b3fa_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = "tabIndex"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        local_t2p_l449_a4336b834a_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l449_a4336b834a_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = 1.0
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_13,))
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsNegate_152509____7f0ac344cf(state, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l450_ac16e4845a_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l450_ac16e4845a_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l448_5962b1b3fa_8
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l449_a4336b834a_11
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l450_ac16e4845a_16
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_19, value_21, value_23, value_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_26 = local_t2p_l450_ac16e4845a_16
                        value_27 = value_26
                    value_28 = _roots.keep(value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l447_55e12650b7_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l444_0c7325cf67_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l445_8af2c7bced_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l446_a340583acc_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_5650_5691__a8048c2c91(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        return value_37(value_39, value_41, value_43)
                    return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_5650_5691__a8048c2c91, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_5650_5691__a8048c2c91), (state, capture0, capture1, capture2,))
                value_44 = _roots.keep(value_37(value_32, value_34, value_36))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc = False
def fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc(state, local_t2p_l487_b0a398fc1c_0, local_t2p_l488_78b76163f2_1, local_t2p_l489_42336b02b8_2, local_t2p_l490_58e23165ad_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc = True
    with state._heap.frame(state, (local_t2p_l487_b0a398fc1c_0, local_t2p_l488_78b76163f2_1, local_t2p_l489_42336b02b8_2, local_t2p_l490_58e23165ad_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l490_58e23165ad_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("frame_5523")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("frame")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l490_58e23165ad_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l487_b0a398fc1c_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l488_78b76163f2_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l489_42336b02b8_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5523_5528__0d1ff10c23), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_19(value_14, value_16, value_18))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_6434____496da42951 = False
def fn_resource_0_mjs_t2p_call_6434____496da42951(state, local_t2p_l533_ecda6dd5e5_0, local_t2p_l534_4bfc2a95c8_1, local_t2p_l535_ce7ac7303c_2, local_t2p_l536_9efe786c56_3, local_t2p_l537_b6bbef3564_4):
    "Generated function: fn_resource_0_mjs_t2p_call_6434____496da42951"
    global _linked_fn_resource_0_mjs_t2p_call_6434____496da42951, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_6434____496da42951:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_6434____496da42951 = True
    with state._heap.frame(state, (local_t2p_l533_ecda6dd5e5_0, local_t2p_l534_4bfc2a95c8_1, local_t2p_l535_ce7ac7303c_2, local_t2p_l536_9efe786c56_3, local_t2p_l537_b6bbef3564_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l533_ecda6dd5e5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l537_b6bbef3564_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l534_4bfc2a95c8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l535_ce7ac7303c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l536_9efe786c56_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l537_b6bbef3564_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_6434____817290d213(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_resource_0_mjs_t2p_fn_3965____6efa299b99 = False
def fn_resource_0_mjs_t2p_fn_3965____6efa299b99(state, local_t2p_l867_d5f4830ac0_0, local_t2p_l868_2819ecb2dc_1, local_t2p_l869_068c6b426f_2, local_t2p_l870_1c97df3b8c_3, local_t2p_l871_93477ab4a2_4, local_t2p_l872_b37558516d_5, local_t2p_l873_0f0d041dcc_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_3965____6efa299b99"
    global _linked_fn_resource_0_mjs_t2p_fn_3965____6efa299b99, unit_4d89f1d7a209, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_3965____6efa299b99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_3965____6efa299b99 = True
    with state._heap.frame(state, (local_t2p_l867_d5f4830ac0_0, local_t2p_l868_2819ecb2dc_1, local_t2p_l869_068c6b426f_2, local_t2p_l870_1c97df3b8c_3, local_t2p_l871_93477ab4a2_4, local_t2p_l872_b37558516d_5, local_t2p_l873_0f0d041dcc_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l870_1c97df3b8c_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_14 = local_t2p_l868_2819ecb2dc_1.get()
                                local_t2p_l874_6b05b47c9c_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l874_6b05b47c9c_14)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l874_6b05b47c9c_14
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = "executionError"
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_18,))
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_17, value_20)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l875_a1e9e482e6_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l875_a1e9e482e6_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l874_6b05b47c9c_14
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l875_a1e9e482e6_21
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_24, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l876_47a0f54ff9_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l876_47a0f54ff9_27)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = local_t2p_l876_47a0f54ff9_27
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l874_6b05b47c9c_14
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l875_a1e9e482e6_21
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_35 = local_t2p_l869_068c6b426f_2.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_39 = local_t2p_l868_2819ecb2dc_1.get()
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _Cell("options")
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_40, value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell("signal")
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_43, value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell("reason")
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_46, value_47)
                                            _stmt_stack[-1].append(value_48)
                                            local_t2p_l877_419d30831f_48 = value_48
                                            _roots.scopes[-1].append(local_t2p_l877_419d30831f_48)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_50 = local_t2p_l877_419d30831f_48
                                        value_51 = value_50.tag
                                        value_52 = value_51 == 0
                                        value_53 = value_52
                                        if not value_52:
                                            value_54 = local_t2p_l877_419d30831f_48
                                            value_55 = value_54.tag
                                            value_56 = value_55 == 1
                                            value_53 = value_56
                                        if value_53:
                                            value_58 = _Cell("Error")
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = _Cell(True)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            def value_62():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_63 = "ScriptRealm disposed"
                                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_63,))
                                                        value_65 = _Cell(value_64)
                                                        value_66 = _Vector([value_65], 1)
                                                        local_t2p_l878_8a378dbd45_66 = _roots.bind(_Cell(value_66))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_68 = _roots.keep(local_t2p_l878_8a378dbd45_66)
                                                    value_69 = value_68
                                                return value_69
                                            value_70 = _roots.keep(value_62())
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_61, value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_57 = value_72
                                        else:
                                            value_73 = local_t2p_l877_419d30831f_48
                                            value_57 = value_73
                                        value_74 = _roots.keep(value_57)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _roots.keep(_Vector([value_38, value_75], 2))
                                    local_t2p_l879_00509f165a_76 = _roots.bind(_Cell(value_76))
                                value_78 = _roots.keep(local_t2p_l879_00509f165a_76)
                                value_79 = value_78
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_30, value_32, value_34, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _roots.keep(_Vector([value_83], 1))
                        local_t2p_l880_52670afae0_84 = _roots.bind(_Cell(value_84))
                    value_86 = _roots.keep(local_t2p_l880_52670afae0_84)
                    value_87 = value_86
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("finish")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(True)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_11, value_13, value_88, value_89, value_90)
                _stmt_stack[-1].append(value_91)
            try:
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_92)
                return value_92
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a = False
def fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a(state, local_t2p_l949_8b2ab5495f_0, local_t2p_l950_7de07bd2bf_1, local_t2p_l951_11288e5c97_2, local_t2p_l952_472874aa9d_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a, unit_05b0e11c6767, unit_2a4ff9200202, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a = True
    with state._heap.frame(state, (local_t2p_l949_8b2ab5495f_0, local_t2p_l950_7de07bd2bf_1, local_t2p_l951_11288e5c97_2, local_t2p_l952_472874aa9d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l952_472874aa9d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Promise")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(2.0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("(resolve,reject)=>{const element=this.document.createElement(`script`);element.async=true;element.src=url;let settled=false;const finish=error=>{if(settled)return;settled=true;this.pending.delete(cancel);element.removeEventListener(`load`,onLoad);element.removeEventListener(`error`,onError);this.window.removeEventListener(`error`,onExecutionError);element.remove();if(error===void 0)resolve();else reject(error)};const onLoad=()=>{finish()};const onError=event=>{finish(this.executionError(url,event))};const onExecutionError=event=>{if(event.filename===url)finish(this.executionError(url,event.error??event.message))};const cancel=()=>{finish(this.executionError(url,this.options.signal.reason??new Error(`ScriptRealm disposed`)))};element.addEventListener(`load`,onLoad,{once:true});element.addEventListener(`error`,onError,{once:true});this.window.addEventListener(`error`,onExecutionError);this.pending.add(cancel);try{this.document.head.append(element)}catch(cause){finish(this.executionError(url,cause))}}")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l949_8b2ab5495f_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l952_472874aa9d_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l952_472874aa9d_3.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("url_3192")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_3331____fbad64745d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_28 = capture0.get()
                                value_29 = _Cell(value_28)
                                value_30 = capture1.get()
                                value_31 = _storage._copy_1aae260824799b(value_30, True)
                                value_32 = _Cell(value_31)
                                value_33 = capture2.get()
                                value_34 = _Cell(value_33)
                                return value_27(value_29, value_32, value_34)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_3331____fbad64745d, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_3331____fbad64745d), (state, capture0, capture1, capture2,))
                        value_35 = _roots.keep(value_27(value_17, value_21, value_26))
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_11, value_12, value_13, value_14, value_15, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _roots.keep(_Vector([value_38], 1))
                        local_t2p_l953_200146000a_39 = _roots.bind(_Cell(value_39))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l953_200146000a_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_10, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l952_472874aa9d_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l949_8b2ab5495f_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l950_7de07bd2bf_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l951_11288e5c97_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        return value_55(value_57, value_59, value_61)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94), (state, capture0, capture1, capture2,))
                value_62 = _roots.keep(value_55(value_50, value_52, value_54))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_63)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4 = False
def fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4(state, local_t2p_l1020_1030a3f7bd_0, local_t2p_l1021_4bcb4f8976_1, local_t2p_l1022_a0269abee9_2, local_t2p_l1023_c295018892_3, local_t2p_l1024_b77f686448_4):
    "Generated function: fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4"
    global _linked_fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4, unit_36522bb3f655, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4 = True
    with state._heap.frame(state, (local_t2p_l1020_1030a3f7bd_0, local_t2p_l1021_4bcb4f8976_1, local_t2p_l1022_a0269abee9_2, local_t2p_l1023_c295018892_3, local_t2p_l1024_b77f686448_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1023_c295018892_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1024_b77f686448_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1025_d9659c70bd_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1025_d9659c70bd_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1025_d9659c70bd_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("@t2:async:3142:3148:parameterInput")
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1024_b77f686448_4.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_15, value_16, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l1025_d9659c70bd_10
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("script_3142")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell("script")
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, value_25, value_26, value_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l1025_d9659c70bd_10
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l1020_1030a3f7bd_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1021_4bcb4f8976_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1022_a0269abee9_2.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            def value_37(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_38 = capture0.get()
                                    value_39 = _Cell(value_38)
                                    value_40 = capture1.get()
                                    value_41 = _Cell(value_40)
                                    value_42 = capture2.get()
                                    value_43 = _Cell(value_42)
                                    return value_37(value_39, value_41, value_43)
                                return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123), (state, capture0, capture1, capture2,))
                            value_44 = _roots.keep(value_37(value_32, value_34, value_36))
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_30, value_45)
                            _stmt_stack[-1].append(value_46)
                            raise _Return(value_46)
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l1026_e9986fd524_46 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l1025_d9659c70bd_10
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l1026_e9986fd524_46.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_49, value_51)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l1025_d9659c70bd_10
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    raise _Return(value_55)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_7303____3369fd1234 = False
def fn_resource_0_mjs_t2p_fn_7303____3369fd1234(state, local_t2p_l1299_edf5fcfe9a_0, local_t2p_l1300_e1827f414e_1, local_t2p_l1301_92099740ff_2, local_t2p_l1302_fa0bc6be84_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_7303____3369fd1234"
    global _linked_fn_resource_0_mjs_t2p_fn_7303____3369fd1234, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_7303____3369fd1234:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_7303____3369fd1234 = True
    with state._heap.frame(state, (local_t2p_l1299_edf5fcfe9a_0, local_t2p_l1300_e1827f414e_1, local_t2p_l1301_92099740ff_2, local_t2p_l1302_fa0bc6be84_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1302_fa0bc6be84_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = "./client.react-virtual.js"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_11], 1)
                        local_t2p_l1303_885e366366_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l1303_885e366366_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("require")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_6, value_8, value_16, value_17, value_18)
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

_linked_fn_resource_0_mjs_t2p_construct_7681____a53a71178f = False
def fn_resource_0_mjs_t2p_construct_7681____a53a71178f(state, local_t2p_l1364_02d590daf2_0, local_t2p_l1365_b7974e2deb_1, local_t2p_l1366_2ccc6e7158_2, local_t2p_l1367_ce48224e42_3, local_t2p_l1368_9f37d3b063_4):
    "Generated function: fn_resource_0_mjs_t2p_construct_7681____a53a71178f"
    global _linked_fn_resource_0_mjs_t2p_construct_7681____a53a71178f, unit_0f7ae018257e
    if not _linked_fn_resource_0_mjs_t2p_construct_7681____a53a71178f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        _linked_fn_resource_0_mjs_t2p_construct_7681____a53a71178f = True
    with state._heap.frame(state, (local_t2p_l1364_02d590daf2_0, local_t2p_l1365_b7974e2deb_1, local_t2p_l1366_2ccc6e7158_2, local_t2p_l1367_ce48224e42_3, local_t2p_l1368_9f37d3b063_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1364_02d590daf2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1366_2ccc6e7158_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1365_b7974e2deb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1367_ce48224e42_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1368_9f37d3b063_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_ctor_7681____ecb9a71b58(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_resource_0_mjs_t2p_method_10632____a01b95041a = False
def fn_resource_0_mjs_t2p_method_10632____a01b95041a(state, local_t2p_l1588_00f54d98b5_0, local_t2p_l1589_cb5f17c588_1, local_t2p_l1590_bf43ab69f7_2, local_t2p_l1591_6a01b3a610_3, local_t2p_l1592_e56ce52d78_4):
    "Generated function: fn_resource_0_mjs_t2p_method_10632____a01b95041a"
    global _linked_fn_resource_0_mjs_t2p_method_10632____a01b95041a, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_10632____a01b95041a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_10632____a01b95041a = True
    with state._heap.frame(state, (local_t2p_l1588_00f54d98b5_0, local_t2p_l1589_cb5f17c588_1, local_t2p_l1590_bf43ab69f7_2, local_t2p_l1591_6a01b3a610_3, local_t2p_l1592_e56ce52d78_4,)) as _roots:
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
                                value_6 = local_t2p_l1591_6a01b3a610_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("factories")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l1593_28a1848bf9_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l1593_28a1848bf9_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l1593_28a1848bf9_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l1594_3dcc330c67_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l1594_3dcc330c67_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l1593_28a1848bf9_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1594_3dcc330c67_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l1595_1da9b876fe_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l1595_1da9b876fe_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l1595_1da9b876fe_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1593_28a1848bf9_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1594_3dcc330c67_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l1592_e56ce52d78_4.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l1596_c4e2ed7e59_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l1596_c4e2ed7e59_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l1597_81ec187a82_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l1597_81ec187a82_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l1597_81ec187a82_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l1597_81ec187a82_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_47 = value_48
                    else:
                        value_49 = local_t2p_l1597_81ec187a82_38
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("definition")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_47 = value_52
                    value_53 = _roots.keep(value_47)
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_10690____659a5cd6cc = False
def fn_resource_0_mjs_t2p_method_10690____659a5cd6cc(state, local_t2p_l1603_f1dcd035a8_0, local_t2p_l1604_f70011fe1b_1, local_t2p_l1605_60750d9a57_2, local_t2p_l1606_9baef8b129_3, local_t2p_l1607_c66fa577de_4):
    "Generated function: fn_resource_0_mjs_t2p_method_10690____659a5cd6cc"
    global _linked_fn_resource_0_mjs_t2p_method_10690____659a5cd6cc, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_10690____659a5cd6cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_10690____659a5cd6cc = True
    with state._heap.frame(state, (local_t2p_l1603_f1dcd035a8_0, local_t2p_l1604_f70011fe1b_1, local_t2p_l1605_60750d9a57_2, local_t2p_l1606_9baef8b129_3, local_t2p_l1607_c66fa577de_4,)) as _roots:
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_6 = local_t2p_l1606_9baef8b129_3.get()
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = _Cell(value_6)
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell("factories")
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                        _stmt_stack[-1].append(value_9)
                                        local_t2p_l1608_e83a8139ff_9 = value_9
                                        _roots.scopes[-1].append(local_t2p_l1608_e83a8139ff_9)
                                    with _roots.heap.statement_context:
                                        value_11 = local_t2p_l1608_e83a8139ff_9
                                        value_12 = _Cell(value_11)
                                        _stmt_stack[-1].append(value_12)
                                        value_13 = "get"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                        _stmt_stack[-1].append(value_16)
                                        local_t2p_l1609_1393d963e2_16 = value_16
                                        _roots.scopes[-1].append(local_t2p_l1609_1393d963e2_16)
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l1608_e83a8139ff_9
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l1609_1393d963e2_16
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l1610_c5bb484954_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l1610_c5bb484954_22)
                                    value_24 = local_t2p_l1610_c5bb484954_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l1608_e83a8139ff_9
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l1609_1393d963e2_16
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l1607_c66fa577de_4.get()
                                            value_31 = _Cell(value_30)
                                            value_32 = _Vector([value_31], 1)
                                            local_t2p_l1611_a7bad2e2da_32 = _roots.bind(_Cell(value_32))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_34 = _roots.keep(local_t2p_l1611_a7bad2e2da_32)
                                        value_35 = value_34
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                local_t2p_l1612_1332455529_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l1612_1332455529_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l1612_1332455529_38
                            value_41 = value_40.tag
                            value_42 = value_41 == 0
                            value_43 = value_42
                            if not value_42:
                                value_44 = local_t2p_l1612_1332455529_38
                                value_45 = value_44.tag
                                value_46 = value_45 == 1
                                value_43 = value_46
                            if value_43:
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_48)
                                value_47 = value_48
                            else:
                                value_49 = local_t2p_l1612_1332455529_38
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("version")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_47 = value_52
                            value_53 = _roots.keep(value_47)
                        local_t2p_l1613_74a1aac59d_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1613_74a1aac59d_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l1613_74a1aac59d_53
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    value_58 = value_57
                    if not value_57:
                        value_59 = local_t2p_l1613_74a1aac59d_53
                        value_60 = value_59.tag
                        value_61 = value_60 == 1
                        value_58 = value_61
                    if value_58:
                        value_63 = 0.0
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_62 = value_64
                    else:
                        value_65 = local_t2p_l1613_74a1aac59d_53
                        value_62 = value_65
                    value_66 = _roots.keep(value_62)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_resource_0_mjs_t2p_call_15190____856d9ab3f2 = False
def fn_resource_0_mjs_t2p_call_15190____856d9ab3f2(state, local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1, local_t2p_l2051_e7ca4a2013_2, local_t2p_l2052_3fc2f58468_3, local_t2p_l2053_417bc2a860_4):
    "Generated function: fn_resource_0_mjs_t2p_call_15190____856d9ab3f2"
    global _linked_fn_resource_0_mjs_t2p_call_15190____856d9ab3f2, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_15190____856d9ab3f2:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_15190____856d9ab3f2 = True
    with state._heap.frame(state, (local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1, local_t2p_l2051_e7ca4a2013_2, local_t2p_l2052_3fc2f58468_3, local_t2p_l2053_417bc2a860_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2049_64bdd6372b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2050_4153e5699b_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2051_e7ca4a2013_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2052_3fc2f58468_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2053_417bc2a860_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_method_15190____9033a44f61(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_15809____b885762363 = False
def fn_resource_0_mjs_t2p_method_15809____b885762363(state, local_t2p_l2114_3c49b0c4ba_0, local_t2p_l2115_20f3613a15_1, local_t2p_l2116_a66c5806b9_2, local_t2p_l2117_42f2b061dc_3, local_t2p_l2118_3a811a72ad_4):
    "Generated function: fn_resource_0_mjs_t2p_method_15809____b885762363"
    global _linked_fn_resource_0_mjs_t2p_method_15809____b885762363, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_15809____b885762363:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_15809____b885762363 = True
    with state._heap.frame(state, (local_t2p_l2114_3c49b0c4ba_0, local_t2p_l2115_20f3613a15_1, local_t2p_l2116_a66c5806b9_2, local_t2p_l2117_42f2b061dc_3, local_t2p_l2118_3a811a72ad_4,)) as _roots:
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
                                value_6 = local_t2p_l2117_42f2b061dc_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("records")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l2119_d25c22f72e_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l2119_d25c22f72e_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l2119_d25c22f72e_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l2120_0c71126b93_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l2120_0c71126b93_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l2119_d25c22f72e_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l2120_0c71126b93_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l2121_c76f1d3870_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2121_c76f1d3870_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l2121_c76f1d3870_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l2119_d25c22f72e_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l2120_0c71126b93_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l2118_3a811a72ad_4.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l2122_6c96736bc2_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l2122_6c96736bc2_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l2123_8a9aa65f75_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l2123_8a9aa65f75_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l2123_8a9aa65f75_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l2123_8a9aa65f75_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_47 = value_48
                    else:
                        value_49 = local_t2p_l2123_8a9aa65f75_38
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("spec")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_47 = value_52
                    value_53 = _roots.keep(value_47)
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_16500____57f6b12aac = False
def fn_resource_0_mjs_t2p_call_16500____57f6b12aac(state, local_t2p_l2207_7e6b794f58_0, local_t2p_l2208_2e513eded3_1, local_t2p_l2209_153e489c1a_2, local_t2p_l2210_b4a30a906c_3, local_t2p_l2211_88f19e068a_4, local_t2p_l2212_cbd54913f3_5):
    "Generated function: fn_resource_0_mjs_t2p_call_16500____57f6b12aac"
    global _linked_fn_resource_0_mjs_t2p_call_16500____57f6b12aac, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_16500____57f6b12aac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_16500____57f6b12aac = True
    with state._heap.frame(state, (local_t2p_l2207_7e6b794f58_0, local_t2p_l2208_2e513eded3_1, local_t2p_l2209_153e489c1a_2, local_t2p_l2210_b4a30a906c_3, local_t2p_l2211_88f19e068a_4, local_t2p_l2212_cbd54913f3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2207_7e6b794f58_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2208_2e513eded3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2212_cbd54913f3_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2209_153e489c1a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2210_b4a30a906c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2212_cbd54913f3_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_16500____eca18ee6dc(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_method_18545____3c152b33b6 = False
def fn_resource_0_mjs_t2p_method_18545____3c152b33b6(state, local_t2p_l2637_e1b25702c3_0, local_t2p_l2638_aeecc47dc1_1, local_t2p_l2639_5ac30c922b_2, local_t2p_l2640_114ba95d4a_3, local_t2p_l2641_2af6a898cf_4, local_t2p_l2642_8807389f7f_5, local_t2p_l2643_b630276fe1_6):
    "Generated function: fn_resource_0_mjs_t2p_method_18545____3c152b33b6"
    global _linked_fn_resource_0_mjs_t2p_method_18545____3c152b33b6, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_18545____3c152b33b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_18545____3c152b33b6 = True
    with state._heap.frame(state, (local_t2p_l2637_e1b25702c3_0, local_t2p_l2638_aeecc47dc1_1, local_t2p_l2639_5ac30c922b_2, local_t2p_l2640_114ba95d4a_3, local_t2p_l2641_2af6a898cf_4, local_t2p_l2642_8807389f7f_5, local_t2p_l2643_b630276fe1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l2644_0ead6f4b59_8 = _roots.bind(_Cell(value_8))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_10 = _roots.keep(local_t2p_l2644_0ead6f4b59_8)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = local_t2p_l2640_114ba95d4a_3.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell("entryErrorListeners")
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_11, value_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l2644_0ead6f4b59_8)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2645_da16324bab_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2645_da16324bab_23.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(0.0)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_26, value_27)
                        local_t2p_l2646_8ecc23b773_28 = value_28
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_32 = local_t2p_l2646_8ecc23b773_28
                                            value_33 = value_32 >= 0.0
                                            value_34 = value_33
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_34:
                                            break
                                        try:
                                            def value_35():
                                                nonlocal local_t2p_l2646_8ecc23b773_28
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_36 = local_t2p_l2645_da16324bab_23.get()
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = local_t2p_l2646_8ecc23b773_28
                                                        value_39 = _Cell(value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_37, value_39)
                                                        _stmt_stack[-1].append(value_40)
                                                        local_t2p_l2647_a934dd05c8_40 = value_40
                                                        _roots.scopes[-1].append(local_t2p_l2647_a934dd05c8_40)
                                                    with _roots.heap.statement_context:
                                                        value_42 = local_t2p_l2647_a934dd05c8_40
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = _Cell(value_44)
                                                        _stmt_stack[-1].append(value_45)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_46 = local_t2p_l2641_2af6a898cf_4.get()
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = _Cell(value_46)
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_47)
                                                                value_49 = value_48 + ""
                                                                value_50 = "factory:" + value_49
                                                                value_51 = value_50
                                                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_51,))
                                                                _stmt_stack[-1].append(value_52)
                                                                value_53 = _Cell(value_52)
                                                                _stmt_stack[-1].append(value_53)
                                                                value_54 = local_t2p_l2642_8807389f7f_5.get()
                                                                _stmt_stack[-1].append(value_54)
                                                                value_55 = _Cell(value_54)
                                                                _stmt_stack[-1].append(value_55)
                                                                value_56 = local_t2p_l2643_b630276fe1_6.get()
                                                                _stmt_stack[-1].append(value_56)
                                                                value_57 = _Cell(value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                        _stmt_stack[-1].append(value_58)
                                                                        local_t2p_l2648_5156f2e91c_58 = value_58
                                                                        _roots.scopes[-1].append(local_t2p_l2648_5156f2e91c_58)
                                                                    with _roots.heap.statement_context:
                                                                        value_60 = local_t2p_l2648_5156f2e91c_58
                                                                        value_61 = _Cell(value_60)
                                                                        _stmt_stack[-1].append(value_61)
                                                                        value_62 = _Cell("abdicated")
                                                                        _stmt_stack[-1].append(value_62)
                                                                        value_63 = False
                                                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_63,))
                                                                        _stmt_stack[-1].append(value_64)
                                                                        value_65 = _Cell(value_64)
                                                                        _stmt_stack[-1].append(value_65)
                                                                        value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_61, value_62, value_65)
                                                                    value_67 = local_t2p_l2648_5156f2e91c_58
                                                                    value_68 = value_67
                                                                value_69 = _Cell(value_68)
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = _roots.keep(_Vector([value_53, value_55, value_57, value_69], 4))
                                                                local_t2p_l2649_3240fbff18_70 = _roots.bind(_Cell(value_70))
                                                            value_72 = _roots.keep(local_t2p_l2649_3240fbff18_70)
                                                            value_73 = value_72
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(True)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_43, value_45, value_74, value_75, value_76)
                                                        _stmt_stack[-1].append(value_77)
                                            value_35()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_78():
                                                nonlocal local_t2p_l2646_8ecc23b773_28
                                                _stmt_stack.append([])
                                                try:
                                                    value_79 = local_t2p_l2645_da16324bab_23.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = local_t2p_l2646_8ecc23b773_28
                                                    value_82 = value_81 + 1.0
                                                    value_83 = _Cell(value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_80, value_83)
                                                    local_t2p_l2646_8ecc23b773_28 = value_84
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_78()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_31:
                                if value_31.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2650_281953fed8_84 = _roots.bind(_Cell(value_31.value))
                                        with _roots.heap.statement_context:
                                            value_86 = None
                                            try:
                                                try:
                                                    def value_88():
                                                        nonlocal local_t2p_l2646_8ecc23b773_28
                                                        with _roots.heap.statement_context:
                                                            value_89 = local_t2p_l2645_da16324bab_23.get()
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = _Cell(value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_90)
                                                    value_88()
                                                except _Thrown as value_87:
                                                    if value_87.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2651_f2b469e316_91 = _roots.bind(_Cell(value_87.value))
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
                                        _stmt_stack.append([])
                                        try:
                                            value_93 = local_t2p_l2650_281953fed8_84.get()
                                            _stmt_stack[-1].append(value_93)
                                            raise _Thrown("_exception_1aae260824799b", value_93, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_31:
                            value_30 = value_31
                        if not isinstance(value_30, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_30):
                                    _stmt_stack.append([])
                                    try:
                                        value_94 = local_t2p_l2645_da16324bab_23.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_95)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_31:
                                value_30 = value_31
                        if value_30 is not None:
                            raise value_30
            _stmt_stack.append([])
            try:
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_97)
                raise _Return(value_97)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_19870____27c8dde3ae = False
def fn_resource_0_mjs_t2p_method_19870____27c8dde3ae(state, local_t2p_l2838_670635f262_0, local_t2p_l2839_c79ffa820d_1, local_t2p_l2840_81ff64ef66_2, local_t2p_l2841_db0f8ef34d_3, local_t2p_l2842_8fdfd07cf8_4):
    "Generated function: fn_resource_0_mjs_t2p_method_19870____27c8dde3ae"
    global _linked_fn_resource_0_mjs_t2p_method_19870____27c8dde3ae, unit_3d0c4d3b503e, unit_4c2ce7d21b60, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_resource_0_mjs_t2p_method_19870____27c8dde3ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_resource_0_mjs_t2p_method_19870____27c8dde3ae = True
    with state._heap.frame(state, (local_t2p_l2838_670635f262_0, local_t2p_l2839_c79ffa820d_1, local_t2p_l2840_81ff64ef66_2, local_t2p_l2841_db0f8ef34d_3, local_t2p_l2842_8fdfd07cf8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2842_8fdfd07cf8_4.get()
                        local_t2p_l2843_3e13e3fdcc_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2843_3e13e3fdcc_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "version"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_8,))
                        local_t2p_l2844_52f5119ac8_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2844_52f5119ac8_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2843_3e13e3fdcc_6
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l2844_52f5119ac8_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_12, value_14)
                            _stmt_stack[-1].append(value_15)
                            local_t2p_l2845_44f7e27253_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l2845_44f7e27253_15)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_17 = local_t2p_l2845_44f7e27253_15
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = 1.0
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_18, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l2846_5d05969dbe_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2846_5d05969dbe_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l2843_3e13e3fdcc_6
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l2844_52f5119ac8_9
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l2846_5d05969dbe_22
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(True)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_25, value_27, value_29, value_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = local_t2p_l2846_5d05969dbe_22
                            value_33 = value_32
                        value_34 = _roots.keep(value_33)
                    value_35 = _roots.keep(value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("queueMicrotask")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_42 = _Cell("")
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(0.0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("()=>{for(const listener of[...record.listeners])listener()}")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(False)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(True)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l2838_670635f262_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l2842_8fdfd07cf8_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        def value_51(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19928____7d96cbda79(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_52 = capture0.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture1.get()
                                value_55 = _storage._copy_1aae260824799b(value_54, True)
                                value_56 = _Cell(value_55)
                                return value_51(value_53, value_56)
                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19928____7d96cbda79, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19928____7d96cbda79), (state, capture0, capture1,))
                        value_57 = _roots.keep(value_51(value_48, value_50))
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_42, value_43, value_44, value_45, value_46, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _roots.keep(_Vector([value_60], 1))
                        local_t2p_l2847_1a874daf27_61 = _roots.bind(_Cell(value_61))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l2847_1a874daf27_61)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("queueMicrotask")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_39, value_41, value_65, value_66, value_67)
                _stmt_stack[-1].append(value_68)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_resource_0_mjs_t2p_call_19989____b93abf9ded = False
def fn_resource_0_mjs_t2p_call_19989____b93abf9ded(state, local_t2p_l2893_68e7608564_0, local_t2p_l2894_69d91519a4_1, local_t2p_l2895_343d458a8a_2, local_t2p_l2896_f91db88369_3, local_t2p_l2897_7dd120dcba_4):
    "Generated function: fn_resource_0_mjs_t2p_call_19989____b93abf9ded"
    global _linked_fn_resource_0_mjs_t2p_call_19989____b93abf9ded, unit_891d62c5f64a, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_19989____b93abf9ded:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_19989____b93abf9ded = True
    with state._heap.frame(state, (local_t2p_l2893_68e7608564_0, local_t2p_l2894_69d91519a4_1, local_t2p_l2895_343d458a8a_2, local_t2p_l2896_f91db88369_3, local_t2p_l2897_7dd120dcba_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2893_68e7608564_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2894_69d91519a4_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2895_343d458a8a_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2896_f91db88369_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2897_7dd120dcba_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2897_7dd120dcba_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_method_19989____fda88e94a8(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_fn_28126____d86dc70488 = False
def fn_resource_0_mjs_t2p_fn_28126____d86dc70488(state, local_t2p_l3322_67e6dba040_0, local_t2p_l3323_94f13788cc_1, local_t2p_l3324_37eb72f12d_2, local_t2p_l3325_9e6930b6bb_3, local_t2p_l3326_d331f9726f_4, local_t2p_l3327_91aa1147b3_5, local_t2p_l3328_9ad2bfd0f0_6, local_t2p_l3329_6352c0c9cb_7, local_t2p_l3330_5e325d9e76_8):
    "Generated function: fn_resource_0_mjs_t2p_fn_28126____d86dc70488"
    global _linked_fn_resource_0_mjs_t2p_fn_28126____d86dc70488, unit_05b0e11c6767, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_28126____d86dc70488:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_28126____d86dc70488 = True
    with state._heap.frame(state, (local_t2p_l3322_67e6dba040_0, local_t2p_l3323_94f13788cc_1, local_t2p_l3324_37eb72f12d_2, local_t2p_l3325_9e6930b6bb_3, local_t2p_l3326_d331f9726f_4, local_t2p_l3327_91aa1147b3_5, local_t2p_l3328_9ad2bfd0f0_6, local_t2p_l3329_6352c0c9cb_7, local_t2p_l3330_5e325d9e76_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3330_5e325d9e76_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3331_e95f03ea3f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3331_e95f03ea3f_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3331_e95f03ea3f_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("children")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l3332_52e6bf1c59_17 = value_17
                _roots.scopes[-1].append(local_t2p_l3332_52e6bf1c59_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("binding")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l3333_71fb1aca8e_21 = value_21
                _roots.scopes[-1].append(local_t2p_l3333_71fb1aca8e_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l3333_71fb1aca8e_21
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3325_9e6930b6bb_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l3323_94f13788cc_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            try:
                                value_37 = _Vector([], 0)
                                local_t2p_l3334_6023e9d619_37 = _roots.bind(_Cell(value_37))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = _roots.keep(local_t2p_l3334_6023e9d619_37)
                            value_40 = value_39
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell("useHost")
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_34, value_36, value_41, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("root")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _roots.keep(_Vector([value_48], 1))
                        local_t2p_l3335_fc2ee58157_49 = _roots.bind(_Cell(value_49))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l3335_fc2ee58157_49)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("observableHook")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(True)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_28, value_30, value_53, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_60 = _Cell("")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(1.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("value=>value")
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(True)
                        _stmt_stack[-1].append(value_64)
                        def value_65():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_28213____48f4f32db3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_65()
                            return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_28213____48f4f32db3, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_28213____48f4f32db3), (state, ))
                        value_66 = _roots.keep(value_65())
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_60, value_61, value_62, value_63, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _roots.keep(_Vector([value_69], 1))
                        local_t2p_l3336_39d487ea1c_70 = _roots.bind(_Cell(value_70))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l3336_39d487ea1c_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("observableHook(...)")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(True)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_57, value_59, value_74, value_75, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_80 = 0.0
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_80,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l3322_67e6dba040_0.get()
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell("jsx")
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_85, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l3324_37eb72f12d_2.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("Provider")
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_95, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l3337_33c6651242_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l3337_33c6651242_99)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l3337_33c6651242_99
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell("value")
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l3333_71fb1aca8e_21
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_102, value_103, value_107)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l3337_33c6651242_99
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell("children")
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l3332_52e6bf1c59_17
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_110, value_111, value_113)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_115 = local_t2p_l3337_33c6651242_99
                            value_116 = value_115
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _roots.keep(_Vector([value_98, value_117], 2))
                        local_t2p_l3338_42aff3d467_118 = _roots.bind(_Cell(value_118))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_120 = _roots.keep(local_t2p_l3338_42aff3d467_118)
                    value_121 = value_120
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(False)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_89, value_91, value_122, value_123, value_124)
                _stmt_stack[-1].append(value_125)
                _roots.operands[0].append(value_125)
                return value_125
            except (_Return, _Thrown) as _stmt_error:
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
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_126)
                return value_126
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_29942____3a48c8d155 = False
def fn_resource_0_mjs_t2p_call_29942____3a48c8d155(state, local_t2p_l3557_9f20ba3c7f_0, local_t2p_l3558_f02ceb81fd_1, local_t2p_l3559_ac8d23812e_2, local_t2p_l3560_2dabadeb34_3, local_t2p_l3561_a47e64c0b1_4, local_t2p_l3562_9e34bd2753_5, local_t2p_l3563_01dfb641a8_6, local_t2p_l3564_6062cf8774_7):
    "Generated function: fn_resource_0_mjs_t2p_call_29942____3a48c8d155"
    global _linked_fn_resource_0_mjs_t2p_call_29942____3a48c8d155, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_29942____3a48c8d155:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_29942____3a48c8d155 = True
    with state._heap.frame(state, (local_t2p_l3557_9f20ba3c7f_0, local_t2p_l3558_f02ceb81fd_1, local_t2p_l3559_ac8d23812e_2, local_t2p_l3560_2dabadeb34_3, local_t2p_l3561_a47e64c0b1_4, local_t2p_l3562_9e34bd2753_5, local_t2p_l3563_01dfb641a8_6, local_t2p_l3564_6062cf8774_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3557_9f20ba3c7f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3558_f02ceb81fd_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3559_ac8d23812e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3560_2dabadeb34_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3564_6062cf8774_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3561_a47e64c0b1_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3562_9e34bd2753_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3563_01dfb641a8_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3564_6062cf8774_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3564_6062cf8774_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_29942____9ffc86908d(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29, value_34)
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

_linked_fn_resource_0_mjs_t2p_fn_31260____66c908006c = False
def fn_resource_0_mjs_t2p_fn_31260____66c908006c(state, local_t2p_l3573_88326ceb44_0, local_t2p_l3574_14e620f517_1, local_t2p_l3575_3c3b1571fb_2, local_t2p_l3576_49738b6733_3, local_t2p_l3577_d234fabb1c_4, local_t2p_l3578_65c3bac1b9_5, local_t2p_l3579_bbf169cd2e_6, local_t2p_l3580_bc63e2169a_7, local_t2p_l3581_711811e5e0_8, local_t2p_l3582_87688dc10b_9, local_t2p_l3583_f4c84553e2_10, local_t2p_l3584_2ca8b0ef2b_11, local_t2p_l3585_0b5c79c602_12):
    "Generated function: fn_resource_0_mjs_t2p_fn_31260____66c908006c"
    global _linked_fn_resource_0_mjs_t2p_fn_31260____66c908006c, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_31260____66c908006c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_31260____66c908006c = True
    with state._heap.frame(state, (local_t2p_l3573_88326ceb44_0, local_t2p_l3574_14e620f517_1, local_t2p_l3575_3c3b1571fb_2, local_t2p_l3576_49738b6733_3, local_t2p_l3577_d234fabb1c_4, local_t2p_l3578_65c3bac1b9_5, local_t2p_l3579_bbf169cd2e_6, local_t2p_l3580_bc63e2169a_7, local_t2p_l3581_711811e5e0_8, local_t2p_l3582_87688dc10b_9, local_t2p_l3583_f4c84553e2_10, local_t2p_l3584_2ca8b0ef2b_11, local_t2p_l3585_0b5c79c602_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = _Cell("declared")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l3586_cedf7f0c83_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3586_cedf7f0c83_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_18 = local_t2p_l3575_3c3b1571fb_2.get()
                        local_t2p_l3587_3558b08da3_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3587_3558b08da3_18)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l3587_3558b08da3_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "isFactoryLive"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l3588_342bdf429a_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l3588_342bdf429a_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3587_3558b08da3_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3588_342bdf429a_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l3589_705636df02_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l3589_705636df02_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l3589_705636df02_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l3587_3558b08da3_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l3588_342bdf429a_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        try:
                            value_39 = local_t2p_l3576_49738b6733_3.get()
                            value_40 = _Cell(value_39)
                            value_41 = _Vector([value_40], 1)
                            local_t2p_l3590_a41735fff0_41 = _roots.bind(_Cell(value_41))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l3590_a41735fff0_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_34, value_36, value_38, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_48)
                value_50 = not (value_49)
                value_51 = value_50
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_51,))
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_53)
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l3573_88326ceb44_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("StaleAuthorizationError")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l3583_f4c84553e2_10.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_63)
                                value_65 = value_64 + "') from a disposed Factory"
                                value_66 = "renderSlot('" + value_65
                                value_67 = value_66
                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_67,))
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = _roots.keep(_Vector([value_69], 1))
                                local_t2p_l3591_6edc6adfc7_70 = _roots.bind(_Cell(value_70))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_72 = _roots.keep(local_t2p_l3591_6edc6adfc7_70)
                            value_73 = value_72
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_61, value_74)
                        _stmt_stack[-1].append(value_75)
                        raise _Thrown("_exception_1aae260824799b", value_75, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l3586_cedf7f0c83_16
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l3577_d234fabb1c_4.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l3583_f4c84553e2_10.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_81, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l3586_cedf7f0c83_16
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                with _roots.heap.scope_context:
                    try:
                        value_91 = 0.0
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_91,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_93)
                    value_94 = value_93
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_90, value_95)
                value_97 = value_96
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_97,))
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_99)
                if value_100:
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l3573_88326ceb44_0.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_108 = local_t2p_l3583_f4c84553e2_10.get()
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_109)
                                value_111 = value_110 + "' is not declared by this Factory"
                                value_112 = "slot '" + value_111
                                value_113 = value_112
                                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_113,))
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _roots.keep(_Vector([value_115], 1))
                                local_t2p_l3592_c1b0930991_116 = _roots.bind(_Cell(value_116))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l3592_c1b0930991_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_107, value_120)
                        _stmt_stack[-1].append(value_121)
                        raise _Thrown("_exception_1aae260824799b", value_121, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_122 = local_t2p_l3586_cedf7f0c83_16
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell("kind")
                _stmt_stack[-1].append(value_126)
                value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_125, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = "chain"
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_129,))
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_128, value_131)
                value_133 = value_132
                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_133,))
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_135)
                if value_136:
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l3573_88326ceb44_0.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_140, value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_144 = local_t2p_l3583_f4c84553e2_10.get()
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_145)
                                value_147 = value_146 + "' is declared 'chain' — use renderSlotChain"
                                value_148 = "slot '" + value_147
                                value_149 = value_148
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_149,))
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _roots.keep(_Vector([value_151], 1))
                                local_t2p_l3593_4711776dfb_152 = _roots.bind(_Cell(value_152))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_154 = _roots.keep(local_t2p_l3593_4711776dfb_152)
                            value_155 = value_154
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_143, value_156)
                        _stmt_stack[-1].append(value_157)
                        raise _Thrown("_exception_1aae260824799b", value_157, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_158 = 0.0
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_158,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_160 = local_t2p_l3574_14e620f517_1.get()
                    _stmt_stack[-1].append(value_160)
                    value_161 = _Cell(value_160)
                    _stmt_stack[-1].append(value_161)
                    value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell("jsx")
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_163, value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = value_165
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_170 = local_t2p_l3579_bbf169cd2e_6.get()
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_174 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_174)
                                local_t2p_l3594_412c319140_174 = value_174
                                _roots.scopes[-1].append(local_t2p_l3594_412c319140_174)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_176 = local_t2p_l3594_412c319140_174
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell("slotKey")
                                _stmt_stack[-1].append(value_178)
                                value_179 = local_t2p_l3583_f4c84553e2_10.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_177, value_178, value_180)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_182 = local_t2p_l3594_412c319140_174
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = _Cell("ownerProps")
                                _stmt_stack[-1].append(value_184)
                                value_185 = local_t2p_l3584_2ca8b0ef2b_11.get()
                                _stmt_stack[-1].append(value_185)
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_183, value_184, value_186)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_188 = local_t2p_l3594_412c319140_174
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = _Cell("opts")
                                _stmt_stack[-1].append(value_190)
                                value_191 = local_t2p_l3585_0b5c79c602_12.get()
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_189, value_190, value_192)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_194 = local_t2p_l3594_412c319140_174
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell("declaredInline")
                                _stmt_stack[-1].append(value_196)
                                value_197 = local_t2p_l3586_cedf7f0c83_16
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell("inline")
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_200, value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = True
                                value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_204,))
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_203, value_206)
                                value_208 = value_207
                                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_208,))
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_195, value_196, value_210)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_212 = local_t2p_l3594_412c319140_174
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = _Cell("moduleName")
                                _stmt_stack[-1].append(value_214)
                                value_215 = local_t2p_l3578_65c3bac1b9_5.get()
                                _stmt_stack[-1].append(value_215)
                                value_216 = _Cell(value_215)
                                _stmt_stack[-1].append(value_216)
                                value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_213, value_214, value_218)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_220 = local_t2p_l3594_412c319140_174
                            value_221 = value_220
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _roots.keep(_Vector([value_173, value_222], 2))
                        local_t2p_l3595_342de6727a_223 = _roots.bind(_Cell(value_223))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_225 = _roots.keep(local_t2p_l3595_342de6727a_223)
                    value_226 = value_225
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell("")
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(False)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_167, value_169, value_227, value_228, value_229)
                _stmt_stack[-1].append(value_230)
                raise _Return(value_230)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_231)
                raise _Return(value_231)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_30821____b2db67706e = False
def fn_resource_0_mjs_t2p_fn_30821____b2db67706e(state, local_t2p_l3641_2218f13ef3_0, local_t2p_l3642_382eb4bc2c_1, local_t2p_l3643_507f0858b8_2, local_t2p_l3644_6c97c1463e_3, local_t2p_l3645_6f77e07672_4, local_t2p_l3646_44624b2281_5, local_t2p_l3647_1bed75e947_6, local_t2p_l3648_a174e131e7_7, local_t2p_l3649_ec9a710ef4_8, local_t2p_l3650_c51fcd0a87_9, local_t2p_l3651_f4f1aec9b2_10):
    "Generated function: fn_resource_0_mjs_t2p_fn_30821____b2db67706e"
    global _linked_fn_resource_0_mjs_t2p_fn_30821____b2db67706e, unit_0f7ae018257e, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_ea6b3ecffbf5, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_30821____b2db67706e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_30821____b2db67706e = True
    with state._heap.frame(state, (local_t2p_l3641_2218f13ef3_0, local_t2p_l3642_382eb4bc2c_1, local_t2p_l3643_507f0858b8_2, local_t2p_l3644_6c97c1463e_3, local_t2p_l3645_6f77e07672_4, local_t2p_l3646_44624b2281_5, local_t2p_l3647_1bed75e947_6, local_t2p_l3648_a174e131e7_7, local_t2p_l3649_ec9a710ef4_8, local_t2p_l3650_c51fcd0a87_9, local_t2p_l3651_f4f1aec9b2_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("children")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l3652_5680101a34_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("cached")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l3653_2b8f7e346e_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3653_2b8f7e346e_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("kit")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3654_2f1269a62e_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3654_2f1269a62e_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("moduleName")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l3655_68ca2845a2_26 = value_26
                _roots.scopes[-1].append(local_t2p_l3655_68ca2845a2_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l3652_5680101a34_14.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3650_c51fcd0a87_9.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("children")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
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
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l3652_5680101a34_14.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = 0.0
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_40,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_39, value_44)
                value_46 = value_45
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_46,))
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_48)
                if value_49:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_50 = 0.0
                                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_50,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_52)
                            value_53 = value_52
                        _roots.operands[0].append(value_53)
                        return value_53
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l3653_2b8f7e346e_18
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l3643_507f0858b8_2.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l3656_2b9d6fabb8_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l3656_2b9d6fabb8_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l3656_2b9d6fabb8_58
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = "get"
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_61, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l3657_ea21d5970f_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l3657_ea21d5970f_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l3656_2b9d6fabb8_58
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l3657_ea21d5970f_65
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_68, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l3658_b1abc3f158_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l3658_b1abc3f158_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = local_t2p_l3658_b1abc3f158_71
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = local_t2p_l3656_2b9d6fabb8_58
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l3657_ea21d5970f_65
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    with _roots.heap.scope_context:
                        try:
                            value_79 = local_t2p_l3650_c51fcd0a87_9.get()
                            value_80 = _Cell(value_79)
                            value_81 = _Vector([value_80], 1)
                            local_t2p_l3659_0fe7a21bfe_81 = _roots.bind(_Cell(value_81))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_83 = _roots.keep(local_t2p_l3659_0fe7a21bfe_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_74, value_76, value_78, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = value_86
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_88)
            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l3653_2b8f7e346e_18
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                with _roots.heap.scope_context:
                    try:
                        value_94 = 0.0
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_94,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_96)
                    value_97 = value_96
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_93, value_98)
                value_100 = value_99
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_100,))
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_102)
                if value_103:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_104)
                                            local_t2p_l3660_1d5d4ce995_104 = value_104
                                            _roots.scopes[-1].append(local_t2p_l3660_1d5d4ce995_104)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_106 = local_t2p_l3660_1d5d4ce995_104
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell("chain")
                                            _stmt_stack[-1].append(value_108)
                                            def value_109():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_110 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = _Cell(True)
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_110, value_111)
                                                                _stmt_stack[-1].append(value_112)
                                                                local_t2p_l3661_4dc90b18b4_112 = value_112
                                                                _roots.scopes[-1].append(local_t2p_l3661_4dc90b18b4_112)
                                                            with _roots.heap.statement_context:
                                                                value_114 = local_t2p_l3661_4dc90b18b4_112
                                                                value_115 = _Cell(value_114)
                                                                _stmt_stack[-1].append(value_115)
                                                                value_116 = "values"
                                                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_116,))
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = _Cell(value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_115, value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                local_t2p_l3662_61f7a59b07_119 = value_119
                                                                _roots.scopes[-1].append(local_t2p_l3662_61f7a59b07_119)
                                                            with _roots.heap.statement_context:
                                                                value_121 = local_t2p_l3661_4dc90b18b4_112
                                                                value_122 = _Cell(value_121)
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = local_t2p_l3662_61f7a59b07_119
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_122, value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                local_t2p_l3663_d4fa74798b_125 = value_125
                                                                _roots.scopes[-1].append(local_t2p_l3663_d4fa74798b_125)
                                                            value_127 = local_t2p_l3663_d4fa74798b_125
                                                            value_128 = _Cell(value_127)
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = local_t2p_l3661_4dc90b18b4_112
                                                            value_130 = _Cell(value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = local_t2p_l3662_61f7a59b07_119
                                                            value_132 = _Cell(value_131)
                                                            _stmt_stack[-1].append(value_132)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_133 = local_t2p_l3652_5680101a34_14.get()
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = _Cell(value_133)
                                                                    _stmt_stack[-1].append(value_134)
                                                                    value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                                                                    _stmt_stack[-1].append(value_135)
                                                                    value_136 = _Cell(value_135)
                                                                    _stmt_stack[-1].append(value_136)
                                                                    value_137 = _roots.keep(_Vector([value_136], 1))
                                                                    local_t2p_l3664_a724dc8c4a_137 = _roots.bind(_Cell(value_137))
                                                                value_139 = _roots.keep(local_t2p_l3664_a724dc8c4a_137)
                                                                value_140 = value_139
                                                            value_141 = _Cell(value_140)
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_128, value_130, value_132, value_141)
                                                            _stmt_stack[-1].append(value_142)
                                                            value_143 = value_142
                                                        local_t2p_l3665_f8ee80272b_143 = value_143
                                                        _roots.scopes[-1].append(local_t2p_l3665_f8ee80272b_143)
                                                    with _roots.heap.statement_context:
                                                        value_145 = local_t2p_l3665_f8ee80272b_143
                                                        value_146 = _Cell(value_145)
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = "some"
                                                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_147,))
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = _Cell(value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_146, value_149)
                                                        _stmt_stack[-1].append(value_150)
                                                        local_t2p_l3666_d766a83b77_150 = value_150
                                                        _roots.scopes[-1].append(local_t2p_l3666_d766a83b77_150)
                                                    with _roots.heap.statement_context:
                                                        value_152 = local_t2p_l3665_f8ee80272b_143
                                                        value_153 = _Cell(value_152)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = local_t2p_l3666_d766a83b77_150
                                                        value_155 = _Cell(value_154)
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_153, value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        local_t2p_l3667_cfeaf7a61b_156 = value_156
                                                        _roots.scopes[-1].append(local_t2p_l3667_cfeaf7a61b_156)
                                                    value_158 = local_t2p_l3667_cfeaf7a61b_156
                                                    value_159 = _Cell(value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = local_t2p_l3665_f8ee80272b_143
                                                    value_161 = _Cell(value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = local_t2p_l3666_d766a83b77_150
                                                    value_163 = _Cell(value_162)
                                                    _stmt_stack[-1].append(value_163)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_164 = _Cell("")
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = _Cell("spec=>spec.kind===`chain`")
                                                            _stmt_stack[-1].append(value_166)
                                                            value_167 = _Cell(False)
                                                            _stmt_stack[-1].append(value_167)
                                                            value_168 = _Cell(True)
                                                            _stmt_stack[-1].append(value_168)
                                                            def value_169():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_31049____2279620cab(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_169()
                                                                return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_31049____2279620cab, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_31049____2279620cab), (state, ))
                                                            value_170 = _roots.keep(value_169())
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_164, value_165, value_166, value_167, value_168, value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = _roots.keep(_Vector([value_173], 1))
                                                            local_t2p_l3668_17c4249efd_174 = _roots.bind(_Cell(value_174))
                                                        value_176 = _roots.keep(local_t2p_l3668_17c4249efd_174)
                                                        value_177 = value_176
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_159, value_161, value_163, value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = value_179
                                                return value_180
                                            value_181 = _roots.keep(value_109())
                                            value_182 = _Cell(value_181)
                                            _stmt_stack[-1].append(value_182)
                                            value_183 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_107, value_108, value_182)
                                        with _roots.heap.statement_context:
                                            value_184 = local_t2p_l3660_1d5d4ce995_104
                                            value_185 = _Cell(value_184)
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = _Cell("bySupplier")
                                            _stmt_stack[-1].append(value_186)
                                            value_187 = _Cell("WeakMap")
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = _Cell(True)
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_187, value_188)
                                            _stmt_stack[-1].append(value_189)
                                            value_190 = _Cell(value_189)
                                            _stmt_stack[-1].append(value_190)
                                            def value_191():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_192 = _Vector([], 0)
                                                        local_t2p_l3669_28d9a25999_192 = _roots.bind(_Cell(value_192))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_194 = _roots.keep(local_t2p_l3669_28d9a25999_192)
                                                    value_195 = value_194
                                                return value_195
                                            value_196 = _roots.keep(value_191())
                                            value_197 = _Cell(value_196)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_190, value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = _Cell(value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_185, value_186, value_199)
                                        value_201 = local_t2p_l3660_1d5d4ce995_104
                                        value_202 = value_201
                                    local_t2p_l3670_662bef432c_202 = value_202
                                    _roots.scopes[-1].append(local_t2p_l3670_662bef432c_202)
                                _stmt_stack.append([])
                                try:
                                    value_204 = local_t2p_l3653_2b8f7e346e_18
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = local_t2p_l3670_662bef432c_202
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_205, value_207)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_209 = local_t2p_l3670_662bef432c_202
                                value_210 = value_209
                            value_211 = _roots.keep(value_210)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_212 = local_t2p_l3643_507f0858b8_2.get()
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                                _stmt_stack[-1].append(value_214)
                                local_t2p_l3671_de64281709_214 = value_214
                                _roots.scopes[-1].append(local_t2p_l3671_de64281709_214)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_216 = local_t2p_l3671_de64281709_214
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = "set"
                                value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_218,))
                                _stmt_stack[-1].append(value_219)
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_217, value_220)
                                _stmt_stack[-1].append(value_221)
                                local_t2p_l3672_feb43a1c7b_221 = value_221
                                _roots.scopes[-1].append(local_t2p_l3672_feb43a1c7b_221)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_223 = local_t2p_l3671_de64281709_214
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = local_t2p_l3672_feb43a1c7b_221
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                value_227 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_224, value_226)
                                _stmt_stack[-1].append(value_227)
                                local_t2p_l3673_2db817e351_227 = value_227
                                _roots.scopes[-1].append(local_t2p_l3673_2db817e351_227)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_229 = local_t2p_l3673_2db817e351_227
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l3671_de64281709_214
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = local_t2p_l3672_feb43a1c7b_221
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_235 = local_t2p_l3650_c51fcd0a87_9.get()
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = local_t2p_l3653_2b8f7e346e_18
                                    value_238 = _Cell(value_237)
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _roots.keep(_Vector([value_236, value_240], 2))
                                    local_t2p_l3674_1a2dc82137_241 = _roots.bind(_Cell(value_241))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_243 = _roots.keep(local_t2p_l3674_1a2dc82137_241)
                                value_244 = value_243
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_230, value_232, value_234, value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = value_246
                    except (_Return, _Thrown) as _stmt_error:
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
                value_248 = local_t2p_l3654_2f1269a62e_22
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_250 = local_t2p_l3653_2b8f7e346e_18
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell("bySupplier")
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_253, value_254)
                        _stmt_stack[-1].append(value_255)
                        local_t2p_l3675_fade0ef370_255 = value_255
                        _roots.scopes[-1].append(local_t2p_l3675_fade0ef370_255)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_257 = local_t2p_l3675_fade0ef370_255
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = "get"
                        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_259,))
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_258, value_261)
                        _stmt_stack[-1].append(value_262)
                        local_t2p_l3676_b0de08b962_262 = value_262
                        _roots.scopes[-1].append(local_t2p_l3676_b0de08b962_262)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_264 = local_t2p_l3675_fade0ef370_255
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = local_t2p_l3676_b0de08b962_262
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_265, value_267)
                        _stmt_stack[-1].append(value_268)
                        local_t2p_l3677_cc2af31005_268 = value_268
                        _roots.scopes[-1].append(local_t2p_l3677_cc2af31005_268)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_270 = local_t2p_l3677_cc2af31005_268
                    value_271 = _Cell(value_270)
                    _stmt_stack[-1].append(value_271)
                    value_272 = local_t2p_l3675_fade0ef370_255
                    value_273 = _Cell(value_272)
                    _stmt_stack[-1].append(value_273)
                    value_274 = local_t2p_l3676_b0de08b962_262
                    value_275 = _Cell(value_274)
                    _stmt_stack[-1].append(value_275)
                    with _roots.heap.scope_context:
                        try:
                            value_276 = local_t2p_l3651_f4f1aec9b2_10.get()
                            value_277 = _Cell(value_276)
                            value_278 = _Vector([value_277], 1)
                            local_t2p_l3678_ef54f503e0_278 = _roots.bind(_Cell(value_278))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_280 = _roots.keep(local_t2p_l3678_ef54f503e0_278)
                        value_281 = value_280
                    value_282 = _Cell(value_281)
                    _stmt_stack[-1].append(value_282)
                    value_283 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_271, value_273, value_275, value_282)
                    _stmt_stack[-1].append(value_283)
                    value_284 = value_283
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_249, value_285)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_287 = local_t2p_l3654_2f1269a62e_22
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                with _roots.heap.scope_context:
                    try:
                        value_291 = 0.0
                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_291,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_293)
                    value_294 = value_293
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_290, value_295)
                value_297 = not (value_296)
                value_298 = value_297
                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_298,))
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_300)
                if value_301:
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l3654_2f1269a62e_22
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                        _stmt_stack[-1].append(value_304)
                        _roots.operands[0].append(value_304)
                        return value_304
                    except (_Return, _Thrown) as _stmt_error:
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
                value_305 = local_t2p_l3655_68ca2845a2_26
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_307 = local_t2p_l3651_f4f1aec9b2_10.get()
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell("module")
                        _stmt_stack[-1].append(value_309)
                        value_310 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_308, value_309)
                        _stmt_stack[-1].append(value_310)
                        local_t2p_l3679_fe9c90829c_310 = value_310
                        _roots.scopes[-1].append(local_t2p_l3679_fe9c90829c_310)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_312 = local_t2p_l3679_fe9c90829c_310
                    value_313 = value_312.tag
                    value_314 = value_313 == 0
                    value_315 = value_314
                    if not value_314:
                        value_316 = local_t2p_l3679_fe9c90829c_310
                        value_317 = value_316.tag
                        value_318 = value_317 == 1
                        value_315 = value_318
                    if value_315:
                        value_320 = ""
                        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_320,))
                        _stmt_stack[-1].append(value_321)
                        value_319 = value_321
                    else:
                        value_322 = local_t2p_l3679_fe9c90829c_310
                        value_319 = value_322
                    value_323 = _roots.keep(value_319)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_306, value_324)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_326 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_326)
                                    local_t2p_l3680_bf2fc2cf3b_326 = value_326
                                    _roots.scopes[-1].append(local_t2p_l3680_bf2fc2cf3b_326)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_328 = local_t2p_l3680_bf2fc2cf3b_326
                                    value_329 = _Cell(value_328)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell("renderSlot")
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = _Cell("renderSlot")
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = _Cell("(key,owner,opts)=>{if(!host.isFactoryLive(definition))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`renderSlot('${key}') from a disposed Factory`);const declared=children[key];if(declared===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is not declared by this Factory`);if(declared.kind===`chain`)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is declared 'chain' — use renderSlotChain`);return(0,react_jsx_runtime.jsx)(SlotOutlet,{slotKey:key,ownerProps:owner,opts,declaredInline:declared.inline===true,moduleName})}")
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(False)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = _Cell(True)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = local_t2p_l3641_2218f13ef3_0.get()
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = local_t2p_l3642_382eb4bc2c_1.get()
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = local_t2p_l3649_ec9a710ef4_8.get()
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _Cell(value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = local_t2p_l3650_c51fcd0a87_9.get()
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = local_t2p_l3652_5680101a34_14.get()
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = local_t2p_l3655_68ca2845a2_26
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = local_t2p_l3644_6c97c1463e_3.get()
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    def value_350(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                        def invoke(argument7, argument8, argument9, argument10):
                                            return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_31260____37105fdb98(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                                        def clone():
                                            value_351 = capture0.get()
                                            value_352 = _Cell(value_351)
                                            value_353 = capture1.get()
                                            value_354 = _Cell(value_353)
                                            value_355 = capture2.get()
                                            value_356 = _storage._copy_1aae260824799b(value_355, True)
                                            value_357 = _Cell(value_356)
                                            value_358 = capture3.get()
                                            value_359 = _storage._copy_1aae260824799b(value_358, True)
                                            value_360 = _Cell(value_359)
                                            value_361 = capture4.get()
                                            value_362 = _Cell(value_361)
                                            value_363 = capture5.get()
                                            value_364 = _Cell(value_363)
                                            value_365 = capture6.get()
                                            value_366 = _Cell(value_365)
                                            return value_350(value_352, value_354, value_357, value_360, value_362, value_364, value_366)
                                        return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_31260____37105fdb98, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_31260____37105fdb98), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                                    value_367 = _roots.keep(value_350(value_337, value_339, value_341, value_343, value_345, value_347, value_349))
                                    value_368 = _Cell(value_367)
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_331, value_332, value_333, value_334, value_335, value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_329, value_330, value_370)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_372 = local_t2p_l3680_bf2fc2cf3b_326
                                value_373 = value_372
                            local_t2p_l3681_bc52da312e_373 = value_373
                            _roots.scopes[-1].append(local_t2p_l3681_bc52da312e_373)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_375 = local_t2p_l3654_2f1269a62e_22
                            value_376 = _Cell(value_375)
                            _stmt_stack[-1].append(value_376)
                            value_377 = local_t2p_l3681_bc52da312e_373
                            value_378 = _Cell(value_377)
                            _stmt_stack[-1].append(value_378)
                            value_379 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_376, value_378)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_380 = local_t2p_l3681_bc52da312e_373
                        value_381 = value_380
                    value_382 = _roots.keep(value_381)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_383 = local_t2p_l3653_2b8f7e346e_18
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell("chain")
                _stmt_stack[-1].append(value_387)
                value_388 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_386, value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_389)
                if value_390:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_391 = local_t2p_l3654_2f1269a62e_22
                                value_392 = _Cell(value_391)
                                _stmt_stack[-1].append(value_392)
                                value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392)
                                _stmt_stack[-1].append(value_393)
                                local_t2p_l3682_8d0b11c933_393 = value_393
                                _roots.scopes[-1].append(local_t2p_l3682_8d0b11c933_393)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_395 = "renderSlotChain"
                                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_395,))
                                local_t2p_l3683_b82c385235_396 = value_396
                                _roots.scopes[-1].append(local_t2p_l3683_b82c385235_396)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_398 = _Cell("")
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = _Cell("(key,owner,opts)=>{if(!host.isFactoryLive(definition))throw new _deepseek_ai_dsh_client_ui_slots_client.StaleAuthorizationError(`renderSlotChain('${key}') from a disposed Factory`);const declared=children[key];if(declared===void 0)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is not declared by this Factory`);if(declared.kind!==`chain`)throw new _deepseek_ai_dsh_client_ui_slots_client.SlotOwnershipError(`slot '${key}' is declared '${declared.kind}', not 'chain' — use renderSlot`);return(0,react_jsx_runtime.jsx)(SlotOutlet,{slotKey:key,ownerProps:owner,opts,declaredInline:declared.inline===true,moduleName})}")
                                    _stmt_stack[-1].append(value_400)
                                    value_401 = _Cell(False)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = _Cell(True)
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = local_t2p_l3641_2218f13ef3_0.get()
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = local_t2p_l3642_382eb4bc2c_1.get()
                                    _stmt_stack[-1].append(value_405)
                                    value_406 = _Cell(value_405)
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = local_t2p_l3649_ec9a710ef4_8.get()
                                    _stmt_stack[-1].append(value_407)
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = local_t2p_l3650_c51fcd0a87_9.get()
                                    _stmt_stack[-1].append(value_409)
                                    value_410 = _Cell(value_409)
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = local_t2p_l3652_5680101a34_14.get()
                                    _stmt_stack[-1].append(value_411)
                                    value_412 = _Cell(value_411)
                                    _stmt_stack[-1].append(value_412)
                                    value_413 = local_t2p_l3655_68ca2845a2_26
                                    value_414 = _Cell(value_413)
                                    _stmt_stack[-1].append(value_414)
                                    value_415 = local_t2p_l3644_6c97c1463e_3.get()
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = _Cell(value_415)
                                    _stmt_stack[-1].append(value_416)
                                    def value_417(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                        def invoke(argument7, argument8, argument9, argument10):
                                            return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_31928____f40ce0d69e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                                        def clone():
                                            value_418 = capture0.get()
                                            value_419 = _Cell(value_418)
                                            value_420 = capture1.get()
                                            value_421 = _Cell(value_420)
                                            value_422 = capture2.get()
                                            value_423 = _storage._copy_1aae260824799b(value_422, True)
                                            value_424 = _Cell(value_423)
                                            value_425 = capture3.get()
                                            value_426 = _storage._copy_1aae260824799b(value_425, True)
                                            value_427 = _Cell(value_426)
                                            value_428 = capture4.get()
                                            value_429 = _Cell(value_428)
                                            value_430 = capture5.get()
                                            value_431 = _Cell(value_430)
                                            value_432 = capture6.get()
                                            value_433 = _Cell(value_432)
                                            return value_417(value_419, value_421, value_424, value_427, value_429, value_431, value_433)
                                        return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_31928____f40ce0d69e, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_31928____f40ce0d69e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                                    value_434 = _roots.keep(value_417(value_404, value_406, value_408, value_410, value_412, value_414, value_416))
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_398, value_399, value_400, value_401, value_402, value_435)
                                    _stmt_stack[-1].append(value_436)
                                    local_t2p_l3684_4cc038cb64_436 = value_436
                                    _roots.scopes[-1].append(local_t2p_l3684_4cc038cb64_436)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_438 = local_t2p_l3682_8d0b11c933_393
                                    value_439 = _Cell(value_438)
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = local_t2p_l3683_b82c385235_396
                                    value_441 = _Cell(value_440)
                                    _stmt_stack[-1].append(value_441)
                                    value_442 = local_t2p_l3684_4cc038cb64_436
                                    value_443 = _Cell(value_442)
                                    _stmt_stack[-1].append(value_443)
                                    value_444 = _Cell(True)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_439, value_441, value_443, value_444)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_446 = local_t2p_l3684_4cc038cb64_436
                                value_447 = value_446
                            value_448 = _roots.keep(value_447)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_449 = local_t2p_l3653_2b8f7e346e_18
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = _Cell(value_451)
                        _stmt_stack[-1].append(value_452)
                        value_453 = _Cell("bySupplier")
                        _stmt_stack[-1].append(value_453)
                        value_454 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_452, value_453)
                        _stmt_stack[-1].append(value_454)
                        local_t2p_l3685_ddfc131af5_454 = value_454
                        _roots.scopes[-1].append(local_t2p_l3685_ddfc131af5_454)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_456 = local_t2p_l3685_ddfc131af5_454
                        value_457 = _Cell(value_456)
                        _stmt_stack[-1].append(value_457)
                        value_458 = "set"
                        value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_458,))
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_457, value_460)
                        _stmt_stack[-1].append(value_461)
                        local_t2p_l3686_d5620d9a93_461 = value_461
                        _roots.scopes[-1].append(local_t2p_l3686_d5620d9a93_461)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_463 = local_t2p_l3685_ddfc131af5_454
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = local_t2p_l3686_d5620d9a93_461
                        value_466 = _Cell(value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_464, value_466)
                        _stmt_stack[-1].append(value_467)
                        local_t2p_l3687_2ba5ad0a65_467 = value_467
                        _roots.scopes[-1].append(local_t2p_l3687_2ba5ad0a65_467)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_469 = local_t2p_l3687_2ba5ad0a65_467
                    value_470 = _Cell(value_469)
                    _stmt_stack[-1].append(value_470)
                    value_471 = local_t2p_l3685_ddfc131af5_454
                    value_472 = _Cell(value_471)
                    _stmt_stack[-1].append(value_472)
                    value_473 = local_t2p_l3686_d5620d9a93_461
                    value_474 = _Cell(value_473)
                    _stmt_stack[-1].append(value_474)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_475 = local_t2p_l3651_f4f1aec9b2_10.get()
                            _stmt_stack[-1].append(value_475)
                            value_476 = _Cell(value_475)
                            _stmt_stack[-1].append(value_476)
                            value_477 = local_t2p_l3654_2f1269a62e_22
                            value_478 = _Cell(value_477)
                            _stmt_stack[-1].append(value_478)
                            value_479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_478)
                            _stmt_stack[-1].append(value_479)
                            value_480 = _Cell(value_479)
                            _stmt_stack[-1].append(value_480)
                            value_481 = _roots.keep(_Vector([value_476, value_480], 2))
                            local_t2p_l3688_073cd97c23_481 = _roots.bind(_Cell(value_481))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_483 = _roots.keep(local_t2p_l3688_073cd97c23_481)
                        value_484 = value_483
                    value_485 = _Cell(value_484)
                    _stmt_stack[-1].append(value_485)
                    value_486 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_470, value_472, value_474, value_485)
                    _stmt_stack[-1].append(value_486)
                    value_487 = value_486
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_488 = local_t2p_l3654_2f1269a62e_22
                value_489 = _Cell(value_488)
                _stmt_stack[-1].append(value_489)
                value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489)
                _stmt_stack[-1].append(value_490)
                _roots.operands[0].append(value_490)
                return value_490
            except (_Return, _Thrown) as _stmt_error:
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
                value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_491)
                return value_491
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_36083____2f32cddf65 = False
def fn_resource_0_mjs_t2p_fn_36083____2f32cddf65(state, local_t2p_l4072_bce473fbbd_0, local_t2p_l4073_a82ea8eb1b_1, local_t2p_l4074_2aca6689d0_2, local_t2p_l4075_9be48961d8_3, local_t2p_l4076_f7066646a1_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_36083____2f32cddf65"
    global _linked_fn_resource_0_mjs_t2p_fn_36083____2f32cddf65, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_36083____2f32cddf65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_36083____2f32cddf65 = True
    with state._heap.frame(state, (local_t2p_l4072_bce473fbbd_0, local_t2p_l4073_a82ea8eb1b_1, local_t2p_l4074_2aca6689d0_2, local_t2p_l4075_9be48961d8_3, local_t2p_l4076_f7066646a1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l4072_bce473fbbd_0.get()
                        local_t2p_l4077_db1cb06279_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l4077_db1cb06279_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l4077_db1cb06279_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "subscribe"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l4078_90c3bebfb9_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l4078_90c3bebfb9_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l4077_db1cb06279_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l4078_90c3bebfb9_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l4079_6e5bc323ff_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l4079_6e5bc323ff_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l4079_6e5bc323ff_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l4077_db1cb06279_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l4078_90c3bebfb9_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = local_t2p_l4076_f7066646a1_4.get()
                            value_28 = _Cell(value_27)
                            value_29 = _Vector([value_28], 1)
                            local_t2p_l4080_8e3b0506d0_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l4080_8e3b0506d0_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_22, value_24, value_26, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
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

_linked_fn_resource_0_mjs_t2p_call_40660____cf6ec7069f = False
def fn_resource_0_mjs_t2p_call_40660____cf6ec7069f(state, local_t2p_l4338_d51f62dc48_0, local_t2p_l4339_a76bcf148f_1, local_t2p_l4340_f1f0a701ad_2, local_t2p_l4341_10865d4261_3, local_t2p_l4342_5c002719ae_4):
    "Generated function: fn_resource_0_mjs_t2p_call_40660____cf6ec7069f"
    global _linked_fn_resource_0_mjs_t2p_call_40660____cf6ec7069f, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_40660____cf6ec7069f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_40660____cf6ec7069f = True
    with state._heap.frame(state, (local_t2p_l4338_d51f62dc48_0, local_t2p_l4339_a76bcf148f_1, local_t2p_l4340_f1f0a701ad_2, local_t2p_l4341_10865d4261_3, local_t2p_l4342_5c002719ae_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4338_d51f62dc48_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4342_5c002719ae_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4339_a76bcf148f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4340_f1f0a701ad_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4342_5c002719ae_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_40660____12ecf568a9(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_40722____2d548050fc = False
def fn_resource_0_mjs_t2p_call_40722____2d548050fc(state, local_t2p_l4364_4f27da44be_0, local_t2p_l4365_e0c37aaae7_1, local_t2p_l4366_c156d70470_2, local_t2p_l4367_2e028d1c01_3, local_t2p_l4368_ff458be6b8_4):
    "Generated function: fn_resource_0_mjs_t2p_call_40722____2d548050fc"
    global _linked_fn_resource_0_mjs_t2p_call_40722____2d548050fc, unit_891d62c5f64a
    if not _linked_fn_resource_0_mjs_t2p_call_40722____2d548050fc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        _linked_fn_resource_0_mjs_t2p_call_40722____2d548050fc = True
    with state._heap.frame(state, (local_t2p_l4364_4f27da44be_0, local_t2p_l4365_e0c37aaae7_1, local_t2p_l4366_c156d70470_2, local_t2p_l4367_2e028d1c01_3, local_t2p_l4368_ff458be6b8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4364_4f27da44be_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4368_ff458be6b8_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4365_e0c37aaae7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4366_c156d70470_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_40722____e6faeba85f(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_fn_41725____f82ebc2274 = False
def fn_resource_0_mjs_t2p_fn_41725____f82ebc2274(state, local_t2p_l4446_81ce12e2c7_0, local_t2p_l4447_a09d090b09_1, local_t2p_l4448_d10b84f774_2, local_t2p_l4449_4669a2e9bc_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_41725____f82ebc2274"
    global _linked_fn_resource_0_mjs_t2p_fn_41725____f82ebc2274, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_41725____f82ebc2274:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_41725____f82ebc2274 = True
    with state._heap.frame(state, (local_t2p_l4446_81ce12e2c7_0, local_t2p_l4447_a09d090b09_1, local_t2p_l4448_d10b84f774_2, local_t2p_l4449_4669a2e9bc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4449_4669a2e9bc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("kind")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "chain"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_9, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_41846____f616cc33ce = False
def fn_resource_0_mjs_t2p_call_41846____f616cc33ce(state, local_t2p_l4458_43e0632b4b_0, local_t2p_l4459_8ac8729edc_1, local_t2p_l4460_da3259dc5f_2, local_t2p_l4461_3a8ba8cc10_3):
    "Generated function: fn_resource_0_mjs_t2p_call_41846____f616cc33ce"
    global _linked_fn_resource_0_mjs_t2p_call_41846____f616cc33ce, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_41846____f616cc33ce:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_41846____f616cc33ce = True
    with state._heap.frame(state, (local_t2p_l4458_43e0632b4b_0, local_t2p_l4459_8ac8729edc_1, local_t2p_l4460_da3259dc5f_2, local_t2p_l4461_3a8ba8cc10_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4461_3a8ba8cc10_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4458_43e0632b4b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4459_8ac8729edc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4461_3a8ba8cc10_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_41846____124420665a(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_fn_42290____868e8561be = False
def fn_resource_0_mjs_t2p_fn_42290____868e8561be(state, local_t2p_l4552_d6094fb4fa_0, local_t2p_l4553_494f0a2641_1, local_t2p_l4554_5568f06666_2, local_t2p_l4555_dfb613ac53_3, local_t2p_l4556_bcd08b84a6_4, local_t2p_l4557_5b9507a0be_5, local_t2p_l4558_77eaa543f0_6, local_t2p_l4559_501bc7d8f3_7, local_t2p_l4560_8ea5ac3946_8, local_t2p_l4561_7d24960294_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_42290____868e8561be"
    global _linked_fn_resource_0_mjs_t2p_fn_42290____868e8561be, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_42290____868e8561be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_42290____868e8561be = True
    with state._heap.frame(state, (local_t2p_l4552_d6094fb4fa_0, local_t2p_l4553_494f0a2641_1, local_t2p_l4554_5568f06666_2, local_t2p_l4555_dfb613ac53_3, local_t2p_l4556_bcd08b84a6_4, local_t2p_l4557_5b9507a0be_5, local_t2p_l4558_77eaa543f0_6, local_t2p_l4559_501bc7d8f3_7, local_t2p_l4560_8ea5ac3946_8, local_t2p_l4561_7d24960294_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l4558_77eaa543f0_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l4552_d6094fb4fa_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l4554_5568f06666_2.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_24)
                                value_26 = value_25 + "' has contextual injected Hooks but no hookContext"
                                value_27 = "slot '" + value_26
                                value_28 = value_27
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _roots.keep(_Vector([value_30], 1))
                                local_t2p_l4562_ca8a54f03f_31 = _roots.bind(_Cell(value_31))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l4562_ca8a54f03f_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_22, value_35)
                        _stmt_stack[-1].append(value_36)
                        raise _Thrown("_exception_1aae260824799b", value_36, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l4553_494f0a2641_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l4556_bcd08b84a6_4.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("slotHookFactories")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l4555_dfb613ac53_3.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l4557_5b9507a0be_5.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _roots.keep(_Vector([value_47, value_49, value_51], 3))
                        local_t2p_l4563_65bb8caf38_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = _roots.keep(local_t2p_l4563_65bb8caf38_52)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("bindSlotHookFactories")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_40, value_42, value_56, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                raise _Return(value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_60)
                raise _Return(value_60)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_43963____4ebfb695ad = False
def fn_resource_0_mjs_t2p_call_43963____4ebfb695ad(state, local_t2p_l4737_4a0174d965_0, local_t2p_l4738_14baf4bf8f_1, local_t2p_l4739_af941952d0_2, local_t2p_l4740_3d84062337_3, local_t2p_l4741_d1f910d251_4, local_t2p_l4742_57f4cab4ff_5, local_t2p_l4743_4ea4556c09_6, local_t2p_l4744_39287170c7_7):
    "Generated function: fn_resource_0_mjs_t2p_call_43963____4ebfb695ad"
    global _linked_fn_resource_0_mjs_t2p_call_43963____4ebfb695ad, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_43963____4ebfb695ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_43963____4ebfb695ad = True
    with state._heap.frame(state, (local_t2p_l4737_4a0174d965_0, local_t2p_l4738_14baf4bf8f_1, local_t2p_l4739_af941952d0_2, local_t2p_l4740_3d84062337_3, local_t2p_l4741_d1f910d251_4, local_t2p_l4742_57f4cab4ff_5, local_t2p_l4743_4ea4556c09_6, local_t2p_l4744_39287170c7_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4737_4a0174d965_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4738_14baf4bf8f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4739_af941952d0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4740_3d84062337_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4744_39287170c7_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4741_d1f910d251_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4742_57f4cab4ff_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4743_4ea4556c09_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4744_39287170c7_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_43963____2255ca8632(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29)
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

_linked_fn_resource_0_mjs_t2p_fn_51174____5a6f4b72b6 = False
def fn_resource_0_mjs_t2p_fn_51174____5a6f4b72b6(state, local_t2p_l5236_4754f11e0e_0, local_t2p_l5237_2f2c920536_1, local_t2p_l5238_a1956e79b0_2, local_t2p_l5239_f35f3625e2_3, local_t2p_l5240_33fbf8f04d_4, local_t2p_l5241_6feecf31f7_5, local_t2p_l5242_d856c047f0_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_51174____5a6f4b72b6"
    global _linked_fn_resource_0_mjs_t2p_fn_51174____5a6f4b72b6, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_51174____5a6f4b72b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_51174____5a6f4b72b6 = True
    with state._heap.frame(state, (local_t2p_l5236_4754f11e0e_0, local_t2p_l5237_2f2c920536_1, local_t2p_l5238_a1956e79b0_2, local_t2p_l5239_f35f3625e2_3, local_t2p_l5240_33fbf8f04d_4, local_t2p_l5241_6feecf31f7_5, local_t2p_l5242_d856c047f0_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5236_4754f11e0e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l5237_2f2c920536_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l5238_a1956e79b0_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l5239_f35f3625e2_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_15, value_17, value_21], 3))
                        local_t2p_l5243_2078cbaa73_22 = _roots.bind(_Cell(value_22))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l5243_2078cbaa73_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("runInject")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_11, value_13, value_26, value_27, value_28)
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

_linked_fn_resource_0_mjs_t2p_call_51873____9c4beebdcb = False
def fn_resource_0_mjs_t2p_call_51873____9c4beebdcb(state, local_t2p_l5457_aafe951648_0, local_t2p_l5458_9b118e44c2_1, local_t2p_l5459_a217146d95_2, local_t2p_l5460_57f1446ca0_3, local_t2p_l5461_009145728c_4, local_t2p_l5462_7a254470fb_5, local_t2p_l5463_7171e24733_6, local_t2p_l5464_148431f1aa_7, local_t2p_l5465_e9a78afba3_8, local_t2p_l5466_ecf4f6f3d8_9, local_t2p_l5467_abb77cad23_10, local_t2p_l5468_bac19462ad_11, local_t2p_l5469_fe6a3aa1b2_12, local_t2p_l5470_2ec941ff85_13, local_t2p_l5471_b62c2be938_14):
    "Generated function: fn_resource_0_mjs_t2p_call_51873____9c4beebdcb"
    global _linked_fn_resource_0_mjs_t2p_call_51873____9c4beebdcb, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_51873____9c4beebdcb:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_51873____9c4beebdcb = True
    with state._heap.frame(state, (local_t2p_l5457_aafe951648_0, local_t2p_l5458_9b118e44c2_1, local_t2p_l5459_a217146d95_2, local_t2p_l5460_57f1446ca0_3, local_t2p_l5461_009145728c_4, local_t2p_l5462_7a254470fb_5, local_t2p_l5463_7171e24733_6, local_t2p_l5464_148431f1aa_7, local_t2p_l5465_e9a78afba3_8, local_t2p_l5466_ecf4f6f3d8_9, local_t2p_l5467_abb77cad23_10, local_t2p_l5468_bac19462ad_11, local_t2p_l5469_fe6a3aa1b2_12, local_t2p_l5470_2ec941ff85_13, local_t2p_l5471_b62c2be938_14,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l5457_aafe951648_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5458_9b118e44c2_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5459_a217146d95_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5460_57f1446ca0_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5461_009145728c_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5462_7a254470fb_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5463_7171e24733_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5464_148431f1aa_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5465_e9a78afba3_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5466_ecf4f6f3d8_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5467_abb77cad23_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5471_b62c2be938_14.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5468_bac19462ad_11.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5469_fe6a3aa1b2_12.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5470_2ec941ff85_13.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5471_b62c2be938_14.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(0.0)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_51873____4391bfbba4(state, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_50)
                _stmt_stack[-1].append(value_51)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_54551____f1f8371387 = False
def fn_resource_0_mjs_t2p_call_54551____f1f8371387(state, local_t2p_l5601_0a7e93b556_0, local_t2p_l5602_69bafbb84b_1, local_t2p_l5603_f731619a85_2, local_t2p_l5604_c6f9d2153c_3, local_t2p_l5605_b5b9f2ee9f_4):
    "Generated function: fn_resource_0_mjs_t2p_call_54551____f1f8371387"
    global _linked_fn_resource_0_mjs_t2p_call_54551____f1f8371387, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_54551____f1f8371387:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_54551____f1f8371387 = True
    with state._heap.frame(state, (local_t2p_l5601_0a7e93b556_0, local_t2p_l5602_69bafbb84b_1, local_t2p_l5603_f731619a85_2, local_t2p_l5604_c6f9d2153c_3, local_t2p_l5605_b5b9f2ee9f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5601_0a7e93b556_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5605_b5b9f2ee9f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5602_69bafbb84b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5603_f731619a85_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5604_c6f9d2153c_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5605_b5b9f2ee9f_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5605_b5b9f2ee9f_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5605_b5b9f2ee9f_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_54551____d635734279(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_56586____86006dd2f3 = False
def fn_resource_0_mjs_t2p_call_56586____86006dd2f3(state, local_t2p_l5874_6cbe9d484c_0, local_t2p_l5875_5d744c53c6_1, local_t2p_l5876_5554a05eec_2, local_t2p_l5877_6b78de0577_3, local_t2p_l5878_1b3ed7a252_4, local_t2p_l5879_25e3102f43_5, local_t2p_l5880_342b73d6e0_6, local_t2p_l5881_56a2804643_7, local_t2p_l5882_3a4bf48825_8, local_t2p_l5883_9028cb13bc_9, local_t2p_l5884_8d5b4c8380_10):
    "Generated function: fn_resource_0_mjs_t2p_call_56586____86006dd2f3"
    global _linked_fn_resource_0_mjs_t2p_call_56586____86006dd2f3, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_56586____86006dd2f3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_56586____86006dd2f3 = True
    with state._heap.frame(state, (local_t2p_l5874_6cbe9d484c_0, local_t2p_l5875_5d744c53c6_1, local_t2p_l5876_5554a05eec_2, local_t2p_l5877_6b78de0577_3, local_t2p_l5878_1b3ed7a252_4, local_t2p_l5879_25e3102f43_5, local_t2p_l5880_342b73d6e0_6, local_t2p_l5881_56a2804643_7, local_t2p_l5882_3a4bf48825_8, local_t2p_l5883_9028cb13bc_9, local_t2p_l5884_8d5b4c8380_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l5874_6cbe9d484c_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5875_5d744c53c6_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5876_5554a05eec_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5877_6b78de0577_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5878_1b3ed7a252_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5879_25e3102f43_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5880_342b73d6e0_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5884_8d5b4c8380_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5881_56a2804643_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5882_3a4bf48825_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5884_8d5b4c8380_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5884_8d5b4c8380_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5884_8d5b4c8380_10.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(2.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_56586____fa8e4611a4(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41, value_46)
                _stmt_stack[-1].append(value_47)
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_56470____4763676fa1 = False
def fn_resource_0_mjs_t2p_call_56470____4763676fa1(state, local_t2p_l5902_797153a108_0, local_t2p_l5903_510894c5d4_1, local_t2p_l5904_089dcb574a_2, local_t2p_l5905_fbb4c8c3cf_3, local_t2p_l5906_7367b76b3d_4, local_t2p_l5907_cb42007970_5, local_t2p_l5908_b4f55f0cb3_6, local_t2p_l5909_e185e422af_7):
    "Generated function: fn_resource_0_mjs_t2p_call_56470____4763676fa1"
    global _linked_fn_resource_0_mjs_t2p_call_56470____4763676fa1, unit_891d62c5f64a, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_56470____4763676fa1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_56470____4763676fa1 = True
    with state._heap.frame(state, (local_t2p_l5902_797153a108_0, local_t2p_l5903_510894c5d4_1, local_t2p_l5904_089dcb574a_2, local_t2p_l5905_fbb4c8c3cf_3, local_t2p_l5906_7367b76b3d_4, local_t2p_l5907_cb42007970_5, local_t2p_l5908_b4f55f0cb3_6, local_t2p_l5909_e185e422af_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l5902_797153a108_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5903_510894c5d4_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l5904_089dcb574a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5905_fbb4c8c3cf_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5909_e185e422af_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5906_7367b76b3d_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5907_cb42007970_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5908_b4f55f0cb3_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5909_e185e422af_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5909_e185e422af_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5909_e185e422af_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(2.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5909_e185e422af_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(3.0)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_56470____eb4f874edc(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29, value_34, value_39, value_44)
                _stmt_stack[-1].append(value_45)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8 = False
def fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8(state, local_t2p_l5916_0972da2804_0, local_t2p_l5917_399470c916_1, local_t2p_l5918_66da9bc703_2, local_t2p_l5919_c29014e95f_3, local_t2p_l5920_6e0e355ada_4):
    "Generated function: fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8"
    global _linked_fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8 = True
    with state._heap.frame(state, (local_t2p_l5916_0972da2804_0, local_t2p_l5917_399470c916_1, local_t2p_l5918_66da9bc703_2, local_t2p_l5919_c29014e95f_3, local_t2p_l5920_6e0e355ada_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5916_0972da2804_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5920_6e0e355ada_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5917_399470c916_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5918_66da9bc703_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5920_6e0e355ada_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5920_6e0e355ada_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_57018____99f9c70c4a(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_call_63186____f3b15fb950 = False
def fn_resource_0_mjs_t2p_call_63186____f3b15fb950(state, local_t2p_l6559_bf3118e9d6_0, local_t2p_l6560_a4404a44bf_1, local_t2p_l6561_8540b43738_2, local_t2p_l6562_21faeeacf8_3, local_t2p_l6563_25b9b16e88_4):
    "Generated function: fn_resource_0_mjs_t2p_call_63186____f3b15fb950"
    global _linked_fn_resource_0_mjs_t2p_call_63186____f3b15fb950, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_63186____f3b15fb950:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_63186____f3b15fb950 = True
    with state._heap.frame(state, (local_t2p_l6559_bf3118e9d6_0, local_t2p_l6560_a4404a44bf_1, local_t2p_l6561_8540b43738_2, local_t2p_l6562_21faeeacf8_3, local_t2p_l6563_25b9b16e88_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6559_bf3118e9d6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6563_25b9b16e88_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6560_a4404a44bf_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6561_8540b43738_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6563_25b9b16e88_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_63186____097cf069cf(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_64178____0fff40e259 = False
def fn_resource_0_mjs_t2p_fn_64178____0fff40e259(state, local_t2p_l6675_8c14fe4d6a_0, local_t2p_l6676_cfdf0cb69b_1, local_t2p_l6677_9cc688e88f_2, local_t2p_l6678_08548a8ba5_3, local_t2p_l6679_2aad9bf2a2_4, local_t2p_l6680_2439fa06cc_5, local_t2p_l6681_06bae5d152_6, local_t2p_l6682_aafc46307c_7, local_t2p_l6683_b152b96698_8, local_t2p_l6684_18d16735b1_9, local_t2p_l6685_7a15bd9b62_10):
    "Generated function: fn_resource_0_mjs_t2p_fn_64178____0fff40e259"
    global _linked_fn_resource_0_mjs_t2p_fn_64178____0fff40e259, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_64178____0fff40e259:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_64178____0fff40e259 = True
    with state._heap.frame(state, (local_t2p_l6675_8c14fe4d6a_0, local_t2p_l6676_cfdf0cb69b_1, local_t2p_l6677_9cc688e88f_2, local_t2p_l6678_08548a8ba5_3, local_t2p_l6679_2aad9bf2a2_4, local_t2p_l6680_2439fa06cc_5, local_t2p_l6681_06bae5d152_6, local_t2p_l6682_aafc46307c_7, local_t2p_l6683_b152b96698_8, local_t2p_l6684_18d16735b1_9, local_t2p_l6685_7a15bd9b62_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_12 = 0.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_12,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = local_t2p_l6675_8c14fe4d6a_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell("jsx")
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l6676_cfdf0cb69b_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("Provider")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l6686_fc7ea91523_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l6686_fc7ea91523_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l6686_fc7ea91523_31
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("value")
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l6684_18d16735b1_9.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_34, value_35, value_37)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_39 = local_t2p_l6686_fc7ea91523_31
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell("children")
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
                                    value_44 = local_t2p_l6675_8c14fe4d6a_0.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("jsx")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = value_49
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_54 = local_t2p_l6677_9cc688e88f_2.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        def value_58():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                    _stmt_stack[-1].append(value_59)
                                                    local_t2p_l6687_0688b68b63_59 = value_59
                                                    _roots.scopes[-1].append(local_t2p_l6687_0688b68b63_59)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_61 = local_t2p_l6687_0688b68b63_59
                                                    value_62 = _Cell(value_61)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell("children")
                                                    _stmt_stack[-1].append(value_63)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_64 = 0.0
                                                            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_64,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_66 = local_t2p_l6675_8c14fe4d6a_0.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell("jsx")
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_69, value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = value_71
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_76 = local_t2p_l6678_08548a8ba5_3.get()
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = _Cell(value_76)
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = _Cell(value_78)
                                                            _stmt_stack[-1].append(value_79)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                    _stmt_stack[-1].append(value_80)
                                                                    local_t2p_l6688_d77cc566c6_80 = value_80
                                                                    _roots.scopes[-1].append(local_t2p_l6688_d77cc566c6_80)
                                                                with _roots.heap.statement_context:
                                                                    value_82 = local_t2p_l6688_d77cc566c6_80
                                                                    value_83 = _Cell(value_82)
                                                                    _stmt_stack[-1].append(value_83)
                                                                    value_84 = _Cell("scope")
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = "session-maybe"
                                                                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_85,))
                                                                    _stmt_stack[-1].append(value_86)
                                                                    value_87 = _Cell(value_86)
                                                                    _stmt_stack[-1].append(value_87)
                                                                    value_88 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_83, value_84, value_87)
                                                                with _roots.heap.statement_context:
                                                                    value_89 = local_t2p_l6688_d77cc566c6_80
                                                                    value_90 = _Cell(value_89)
                                                                    _stmt_stack[-1].append(value_90)
                                                                    value_91 = _Cell("children")
                                                                    _stmt_stack[-1].append(value_91)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_92 = 0.0
                                                                            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_92,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_94 = local_t2p_l6675_8c14fe4d6a_0.get()
                                                                        _stmt_stack[-1].append(value_94)
                                                                        value_95 = _Cell(value_94)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = _Cell(value_96)
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = _Cell("jsx")
                                                                        _stmt_stack[-1].append(value_98)
                                                                        value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_97, value_98)
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_100 = value_99
                                                                    value_101 = _Cell(value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = _Cell(value_102)
                                                                    _stmt_stack[-1].append(value_103)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_104 = local_t2p_l6679_2aad9bf2a2_4.get()
                                                                            _stmt_stack[-1].append(value_104)
                                                                            value_105 = _Cell(value_104)
                                                                            _stmt_stack[-1].append(value_105)
                                                                            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                                                            _stmt_stack[-1].append(value_106)
                                                                            value_107 = _Cell(value_106)
                                                                            _stmt_stack[-1].append(value_107)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_108 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                                    _stmt_stack[-1].append(value_108)
                                                                                    local_t2p_l6689_59ec7e5a22_108 = value_108
                                                                                    _roots.scopes[-1].append(local_t2p_l6689_59ec7e5a22_108)
                                                                                with _roots.heap.statement_context:
                                                                                    value_110 = local_t2p_l6689_59ec7e5a22_108
                                                                                    value_111 = _Cell(value_110)
                                                                                    _stmt_stack[-1].append(value_111)
                                                                                    value_112 = _Cell("ownerProps")
                                                                                    _stmt_stack[-1].append(value_112)
                                                                                    value_113 = local_t2p_l6685_7a15bd9b62_10.get()
                                                                                    _stmt_stack[-1].append(value_113)
                                                                                    value_114 = _Cell(value_113)
                                                                                    _stmt_stack[-1].append(value_114)
                                                                                    value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_111, value_112, value_114)
                                                                                value_116 = local_t2p_l6689_59ec7e5a22_108
                                                                                value_117 = value_116
                                                                            value_118 = _Cell(value_117)
                                                                            _stmt_stack[-1].append(value_118)
                                                                            value_119 = _roots.keep(_Vector([value_107, value_118], 2))
                                                                            local_t2p_l6690_5d76ec3ee3_119 = _roots.bind(_Cell(value_119))
                                                                        value_121 = _roots.keep(local_t2p_l6690_5d76ec3ee3_119)
                                                                        value_122 = value_121
                                                                    value_123 = _Cell(value_122)
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = _Cell("")
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_101, value_103, value_123, value_124, value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    value_127 = _Cell(value_126)
                                                                    _stmt_stack[-1].append(value_127)
                                                                    value_128 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_90, value_91, value_127)
                                                                value_129 = local_t2p_l6688_d77cc566c6_80
                                                                value_130 = value_129
                                                            value_131 = _Cell(value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                            value_132 = _roots.keep(_Vector([value_79, value_131], 2))
                                                            local_t2p_l6691_b15ed15c37_132 = _roots.bind(_Cell(value_132))
                                                        value_134 = _roots.keep(local_t2p_l6691_b15ed15c37_132)
                                                        value_135 = value_134
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = _Cell("")
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = _Cell(False)
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_73, value_75, value_136, value_137, value_138)
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_62, value_63, value_140)
                                                value_142 = local_t2p_l6687_0688b68b63_59
                                                value_143 = value_142
                                            return value_143
                                        value_144 = _roots.keep(value_58())
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _roots.keep(_Vector([value_57, value_145], 2))
                                        local_t2p_l6692_6d98d546c8_146 = _roots.bind(_Cell(value_146))
                                    value_148 = _roots.keep(local_t2p_l6692_6d98d546c8_146)
                                    value_149 = value_148
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell("")
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell(False)
                                _stmt_stack[-1].append(value_152)
                                value_153 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_51, value_53, value_150, value_151, value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_40, value_41, value_154)
                            value_156 = local_t2p_l6686_fc7ea91523_31
                            value_157 = value_156
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _roots.keep(_Vector([value_30, value_158], 2))
                        local_t2p_l6693_1568e2e876_159 = _roots.bind(_Cell(value_159))
                    value_161 = _roots.keep(local_t2p_l6693_1568e2e876_159)
                    value_162 = value_161
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell("")
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(False)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_21, value_23, value_163, value_164, value_165)
                _stmt_stack[-1].append(value_166)
                _roots.operands[0].append(value_166)
                return value_166
            try:
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_167)
                return value_167
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_76400____4826de9263 = False
def fn_resource_0_mjs_t2p_call_76400____4826de9263(state, local_t2p_l6876_a18496cc25_0, local_t2p_l6877_0dfc253d02_1, local_t2p_l6878_83334cf74f_2, local_t2p_l6879_4eee3bd5b5_3, local_t2p_l6880_f1efe11b72_4):
    "Generated function: fn_resource_0_mjs_t2p_call_76400____4826de9263"
    global _linked_fn_resource_0_mjs_t2p_call_76400____4826de9263, unit_891d62c5f64a, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_76400____4826de9263:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_76400____4826de9263 = True
    with state._heap.frame(state, (local_t2p_l6876_a18496cc25_0, local_t2p_l6877_0dfc253d02_1, local_t2p_l6878_83334cf74f_2, local_t2p_l6879_4eee3bd5b5_3, local_t2p_l6880_f1efe11b72_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6876_a18496cc25_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6880_f1efe11b72_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6877_0dfc253d02_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6878_83334cf74f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6879_4eee3bd5b5_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6880_f1efe11b72_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6880_f1efe11b72_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l6880_f1efe11b72_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_76400____8a503d8f24(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_77707____3b9153dd69 = False
def fn_resource_0_mjs_t2p_fn_77707____3b9153dd69(state, local_t2p_l7024_f6ecba527a_0, local_t2p_l7025_1f2ca035b4_1, local_t2p_l7026_a406908421_2, local_t2p_l7027_6cb12894df_3, local_t2p_l7028_9a9bf47ce7_4, local_t2p_l7029_35f0fbf362_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_77707____3b9153dd69"
    global _linked_fn_resource_0_mjs_t2p_fn_77707____3b9153dd69, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_77707____3b9153dd69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_77707____3b9153dd69 = True
    with state._heap.frame(state, (local_t2p_l7024_f6ecba527a_0, local_t2p_l7025_1f2ca035b4_1, local_t2p_l7026_a406908421_2, local_t2p_l7027_6cb12894df_3, local_t2p_l7028_9a9bf47ce7_4, local_t2p_l7029_35f0fbf362_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_7 = local_t2p_l7027_6cb12894df_3.get()
                local_t2p_l7030_e1fce23696_7 = value_7
                _roots.scopes[-1].append(local_t2p_l7030_e1fce23696_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l7025_1f2ca035b4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l7024_f6ecba527a_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_18], 1))
                        local_t2p_l7031_1480188109_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l7031_1480188109_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("useSelection")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_12, value_14, value_23, value_24, value_25)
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
            try:
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_27)
                return value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_84960____ba63f839d6 = False
def fn_resource_0_mjs_t2p_fn_84960____ba63f839d6(state, local_t2p_l7259_bd2cf03bec_0, local_t2p_l7260_63d9e0d993_1, local_t2p_l7261_8d9415314b_2, local_t2p_l7262_120001cf2f_3, local_t2p_l7263_41ff29cd31_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_84960____ba63f839d6"
    global _linked_fn_resource_0_mjs_t2p_fn_84960____ba63f839d6, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_84960____ba63f839d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_84960____ba63f839d6 = True
    with state._heap.frame(state, (local_t2p_l7259_bd2cf03bec_0, local_t2p_l7260_63d9e0d993_1, local_t2p_l7261_8d9415314b_2, local_t2p_l7262_120001cf2f_3, local_t2p_l7263_41ff29cd31_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l7260_63d9e0d993_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l7264_53893b7d15_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l7264_53893b7d15_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l7264_53893b7d15_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "render"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l7265_372b13b8b5_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l7265_372b13b8b5_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l7264_53893b7d15_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l7265_372b13b8b5_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l7266_55502363cb_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l7266_55502363cb_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l7266_55502363cb_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l7264_53893b7d15_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l7265_372b13b8b5_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l7259_bd2cf03bec_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            with _roots.heap.scope_context:
                                try:
                                    value_33 = _Vector([], 0)
                                    local_t2p_l7267_864b2534c9_33 = _roots.bind(_Cell(value_33))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = _roots.keep(local_t2p_l7267_864b2534c9_33)
                                value_36 = value_35
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("app")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(True)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_30, value_32, value_37, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l7268_9840790f4c_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l7268_9840790f4c_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_85028____369db7a380 = False
def fn_resource_0_mjs_t2p_call_85028____369db7a380(state, local_t2p_l7297_2e2e60db0d_0, local_t2p_l7298_f634c51d3f_1, local_t2p_l7299_58485b41fb_2, local_t2p_l7300_6668d7cdf5_3, local_t2p_l7301_189ad529ea_4):
    "Generated function: fn_resource_0_mjs_t2p_call_85028____369db7a380"
    global _linked_fn_resource_0_mjs_t2p_call_85028____369db7a380, unit_05b0e11c6767
    if not _linked_fn_resource_0_mjs_t2p_call_85028____369db7a380:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        _linked_fn_resource_0_mjs_t2p_call_85028____369db7a380 = True
    with state._heap.frame(state, (local_t2p_l7297_2e2e60db0d_0, local_t2p_l7298_f634c51d3f_1, local_t2p_l7299_58485b41fb_2, local_t2p_l7300_6668d7cdf5_3, local_t2p_l7301_189ad529ea_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7297_2e2e60db0d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7301_189ad529ea_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7298_f634c51d3f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7299_58485b41fb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_85028____e62940feb5(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_fn_24867____246f8e4bf9 = False
def fn_resource_0_mjs_t2p_fn_24867____246f8e4bf9(state, local_t2p_l7703_26b7649aa9_0, local_t2p_l7704_a467ff8327_1, local_t2p_l7705_987aeef376_2, local_t2p_l7706_68fc7b67f8_3, local_t2p_l7707_08e6383135_4, local_t2p_l7708_07aebb5cfc_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_24867____246f8e4bf9"
    global _linked_fn_resource_0_mjs_t2p_fn_24867____246f8e4bf9, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_24867____246f8e4bf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_24867____246f8e4bf9 = True
    with state._heap.frame(state, (local_t2p_l7703_26b7649aa9_0, local_t2p_l7704_a467ff8327_1, local_t2p_l7705_987aeef376_2, local_t2p_l7706_68fc7b67f8_3, local_t2p_l7707_08e6383135_4, local_t2p_l7708_07aebb5cfc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7703_26b7649aa9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l7704_a467ff8327_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = _Vector([], 0)
                                local_t2p_l7709_df400f6eab_19 = _roots.bind(_Cell(value_19))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = _roots.keep(local_t2p_l7709_df400f6eab_19)
                            value_22 = value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("maybeGetServerSnapshot")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(True)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_16, value_18, value_23, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _roots.keep(_Vector([value_27], 1))
                        local_t2p_l7710_134ff3ffd3_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l7710_134ff3ffd3_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("memoizedSelector")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_10, value_12, value_32, value_33, value_34)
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
            try:
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_23991____0b24374125 = False
def fn_resource_0_mjs_t2p_fn_23991____0b24374125(state, local_t2p_l7717_594a4036fe_0, local_t2p_l7718_611dcb08bb_1, local_t2p_l7719_928a018c8f_2, local_t2p_l7720_870006be69_3, local_t2p_l7721_6124e42494_4, local_t2p_l7722_25b33ece3a_5, local_t2p_l7723_633e80ddc7_6, local_t2p_l7724_857f34d5d9_7, local_t2p_l7725_a1f09b7142_8, local_t2p_l7726_0ca7d3bdff_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_23991____0b24374125"
    global _linked_fn_resource_0_mjs_t2p_fn_23991____0b24374125, unit_3d0c4d3b503e, unit_48257737a064, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_f27a6b9cd6f7, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_fn_23991____0b24374125:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_fn_23991____0b24374125 = True
    with state._heap.frame(state, (local_t2p_l7717_594a4036fe_0, local_t2p_l7718_611dcb08bb_1, local_t2p_l7719_928a018c8f_2, local_t2p_l7720_870006be69_3, local_t2p_l7721_6124e42494_4, local_t2p_l7722_25b33ece3a_5, local_t2p_l7723_633e80ddc7_6, local_t2p_l7724_857f34d5d9_7, local_t2p_l7725_a1f09b7142_8, local_t2p_l7726_0ca7d3bdff_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("memoizedSelector")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l7727_6de2ffa9dc_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7727_6de2ffa9dc_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7727_6de2ffa9dc_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("hasMemo")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l7728_b2a456ae1a_22 = value_22
                _roots.scopes[-1].append(local_t2p_l7728_b2a456ae1a_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l7728_b2a456ae1a_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = _Cell("memoizedSnapshot")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l7729_43b2a47983_31 = value_31
                _roots.scopes[-1].append(local_t2p_l7729_43b2a47983_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l7729_43b2a47983_31
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
                value_38 = _Cell("memoizedSelection")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l7730_7b17b98268_40 = value_40
                _roots.scopes[-1].append(local_t2p_l7730_7b17b98268_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l7730_7b17b98268_40
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
                value_47 = _Cell("maybeGetServerSnapshot")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l7731_9b95b83e3c_49 = value_49
                _roots.scopes[-1].append(local_t2p_l7731_9b95b83e3c_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l7731_9b95b83e3c_49
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
                value_56 = local_t2p_l7727_6de2ffa9dc_13
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("memoizedSelector")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(1.0)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("function memoizedSelector(nextSnapshot){if(!hasMemo){hasMemo=!0;memoizedSnapshot=nextSnapshot;nextSnapshot=selector(nextSnapshot);if(void 0!==isEqual&&inst.hasValue){var currentSelection=inst.value;if(isEqual(currentSelection,nextSnapshot))return memoizedSelection=currentSelection}return memoizedSelection=nextSnapshot}currentSelection=memoizedSelection;if(objectIs(memoizedSnapshot,nextSnapshot))return currentSelection;var nextSelection=selector(nextSnapshot);if(void 0!==isEqual&&isEqual(currentSelection,nextSelection))return memoizedSnapshot=nextSnapshot,currentSelection;memoizedSnapshot=nextSnapshot;return memoizedSelection=nextSelection}")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l7717_594a4036fe_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l7720_870006be69_3.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l7721_6124e42494_4.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l7722_25b33ece3a_5.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l7728_b2a456ae1a_22
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l7729_43b2a47983_31
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l7730_7b17b98268_40
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                def value_77(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7, argument8, argument9, argument10):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_24002____2cfd0e2429(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                    def clone():
                        value_78 = capture0.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture1.get()
                        value_81 = _storage._copy_1aae260824799b(value_80, True)
                        value_82 = _Cell(value_81)
                        value_83 = capture2.get()
                        value_84 = _storage._copy_1aae260824799b(value_83, True)
                        value_85 = _Cell(value_84)
                        value_86 = capture3.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture4.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture5.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture6.get()
                        value_93 = _Cell(value_92)
                        return value_77(value_79, value_82, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_24002____2cfd0e2429, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_24002____2cfd0e2429), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_94 = _roots.keep(value_77(value_64, value_66, value_68, value_70, value_72, value_74, value_76))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_58, value_59, value_60, value_61, value_62, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_57, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l7728_b2a456ae1a_22
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = 1.0
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_101,))
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_103)
                value_105 = not (value_104)
                value_106 = value_105
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_106,))
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_100, value_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l7731_9b95b83e3c_49
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                with _roots.heap.scope_context:
                    try:
                        value_112 = 0.0
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_112,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_114)
                    value_115 = value_114
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l7719_928a018c8f_2.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_116, value_118)
                value_120 = value_119
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_120,))
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_122)
                if value_123:
                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                    _stmt_stack[-1].append(value_125)
                    value_124 = value_125
                else:
                    value_126 = local_t2p_l7719_928a018c8f_2.get()
                    _stmt_stack[-1].append(value_126)
                    value_124 = value_126
                value_127 = _Cell(value_124)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_111, value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_129 = _Cell("")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(0.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("function(){return memoizedSelector(getSnapshot())}")
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(True)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(True)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l7718_611dcb08bb_1.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l7727_6de2ffa9dc_13
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        def value_138(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_24779____1e9c5445f3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_139 = capture0.get()
                                value_140 = _storage._copy_1aae260824799b(value_139, True)
                                value_141 = _Cell(value_140)
                                value_142 = capture1.get()
                                value_143 = _Cell(value_142)
                                return value_138(value_141, value_143)
                            return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_24779____1e9c5445f3, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_24779____1e9c5445f3), (state, capture0, capture1,))
                        value_144 = _roots.keep(value_138(value_135, value_137))
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_129, value_130, value_131, value_132, value_133, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = local_t2p_l7731_9b95b83e3c_49
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_149, value_153)
                        value_155 = value_154
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_155,))
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_157)
                        if value_158:
                            with _roots.heap.scope_context:
                                try:
                                    value_160 = 0.0
                                    value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_160,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_162)
                                value_163 = value_162
                            value_159 = value_163
                        else:
                            value_164 = _Cell("")
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(0.0)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell("function(){return memoizedSelector(maybeGetServerSnapshot())}")
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(True)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(True)
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l7727_6de2ffa9dc_13
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = local_t2p_l7731_9b95b83e3c_49
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            def value_173(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_48257737a064.fn_resource_0_mjs_t2p_call_24867____a308efc7e8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_174 = capture0.get()
                                    value_175 = _Cell(value_174)
                                    value_176 = capture1.get()
                                    value_177 = _Cell(value_176)
                                    return value_173(value_175, value_177)
                                return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_24867____a308efc7e8, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_24867____a308efc7e8), (state, capture0, capture1,))
                            value_178 = _roots.keep(value_173(value_170, value_172))
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_164, value_165, value_166, value_167, value_168, value_179)
                            _stmt_stack[-1].append(value_180)
                            value_159 = value_180
                        value_181 = _Cell(value_159)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _roots.keep(_Vector([value_147, value_181], 2))
                        local_t2p_l7732_186dda14ec_182 = _roots.bind(_Cell(value_182))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_184 = _roots.keep(local_t2p_l7732_186dda14ec_182)
                    value_185 = value_184
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_186)
                _stmt_stack[-1].append(value_187)
                _roots.operands[0].append(value_187)
                return value_187
            except (_Return, _Thrown) as _stmt_error:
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
                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_188)
                return value_188
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_37063____4ef840522d = False
def fn_resource_0_mjs_t2p_method_37063____4ef840522d(state, local_t2p_l7949_e28ab1333f_0, local_t2p_l7950_8049cf60d5_1, local_t2p_l7951_e51704fb56_2, local_t2p_l7952_cacfc82b09_3, local_t2p_l7953_4564c29450_4, local_t2p_l7954_fe5a82550a_5):
    "Generated function: fn_resource_0_mjs_t2p_method_37063____4ef840522d"
    global _linked_fn_resource_0_mjs_t2p_method_37063____4ef840522d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_method_37063____4ef840522d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_method_37063____4ef840522d = True
    with state._heap.frame(state, (local_t2p_l7949_e28ab1333f_0, local_t2p_l7950_8049cf60d5_1, local_t2p_l7951_e51704fb56_2, local_t2p_l7952_cacfc82b09_3, local_t2p_l7953_4564c29450_4, local_t2p_l7954_fe5a82550a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7954_fe5a82550a_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7951_e51704fb56_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_8, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_16)
                if value_17:
                    value_19 = local_t2p_l7954_fe5a82550a_5.get()
                    _stmt_stack[-1].append(value_19)
                    value_18 = value_19
                else:
                    value_20 = local_t2p_l7951_e51704fb56_2.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    with _roots.heap.scope_context:
                        try:
                            value_24 = local_t2p_l7954_fe5a82550a_5.get()
                            value_25 = _Cell(value_24)
                            value_26 = _Vector([value_25], 1)
                            local_t2p_l7955_8aedf30841_26 = _roots.bind(_Cell(value_26))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_28 = _roots.keep(local_t2p_l7955_8aedf30841_26)
                        value_29 = value_28
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_23, value_30)
                    _stmt_stack[-1].append(value_31)
                    value_18 = value_31
                raise _Thrown("_exception_1aae260824799b", value_18, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_32)
                raise _Return(value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_65672____4be4803b49 = False
def fn_resource_0_mjs_t2p_call_65672____4be4803b49(state, local_t2p_l8325_4ac856f758_0, local_t2p_l8326_1529c95046_1, local_t2p_l8327_84fa82a2d8_2, local_t2p_l8328_0b72a07637_3, local_t2p_l8329_6a42d18859_4, local_t2p_l8330_5ce7d66966_5, local_t2p_l8331_145f498106_6, local_t2p_l8332_f69c03bba3_7, local_t2p_l8333_cab675d962_8):
    "Generated function: fn_resource_0_mjs_t2p_call_65672____4be4803b49"
    global _linked_fn_resource_0_mjs_t2p_call_65672____4be4803b49, unit_4c2ce7d21b60
    if not _linked_fn_resource_0_mjs_t2p_call_65672____4be4803b49:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        _linked_fn_resource_0_mjs_t2p_call_65672____4be4803b49 = True
    with state._heap.frame(state, (local_t2p_l8325_4ac856f758_0, local_t2p_l8326_1529c95046_1, local_t2p_l8327_84fa82a2d8_2, local_t2p_l8328_0b72a07637_3, local_t2p_l8329_6a42d18859_4, local_t2p_l8330_5ce7d66966_5, local_t2p_l8331_145f498106_6, local_t2p_l8332_f69c03bba3_7, local_t2p_l8333_cab675d962_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l8325_4ac856f758_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8326_1529c95046_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8327_84fa82a2d8_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8328_0b72a07637_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8329_6a42d18859_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8333_cab675d962_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8330_5ce7d66966_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8331_145f498106_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_65672____63f6d33280(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_resource_0_mjs_t2p_method_65513____a4d545e3b1 = False
def fn_resource_0_mjs_t2p_method_65513____a4d545e3b1(state, local_t2p_l8473_4c57588af4_0, local_t2p_l8474_6870e16d1b_1, local_t2p_l8475_b3c04cb184_2, local_t2p_l8476_657c73fe76_3, local_t2p_l8477_5a453b852b_4, local_t2p_l8478_ea71bd7024_5, local_t2p_l8479_6e6445ce55_6, local_t2p_l8480_233b54863c_7, local_t2p_l8481_887e8b869a_8, local_t2p_l8482_11a6c53a9d_9, local_t2p_l8483_46c639416f_10, local_t2p_l8484_8f9e1104d1_11):
    "Generated function: fn_resource_0_mjs_t2p_method_65513____a4d545e3b1"
    global _linked_fn_resource_0_mjs_t2p_method_65513____a4d545e3b1, unit_2a4ff9200202, unit_73e301235121, unit_891d62c5f64a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_65513____a4d545e3b1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_65513____a4d545e3b1 = True
    with state._heap.frame(state, (local_t2p_l8473_4c57588af4_0, local_t2p_l8474_6870e16d1b_1, local_t2p_l8475_b3c04cb184_2, local_t2p_l8476_657c73fe76_3, local_t2p_l8477_5a453b852b_4, local_t2p_l8478_ea71bd7024_5, local_t2p_l8479_6e6445ce55_6, local_t2p_l8480_233b54863c_7, local_t2p_l8481_887e8b869a_8, local_t2p_l8482_11a6c53a9d_9, local_t2p_l8483_46c639416f_10, local_t2p_l8484_8f9e1104d1_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("ctx")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l8485_293ddac7e4_15 = value_15
                _roots.scopes[-1].append(local_t2p_l8485_293ddac7e4_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("disposeController")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l8486_032807d4e6_19 = value_19
                _roots.scopes[-1].append(local_t2p_l8486_032807d4e6_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l8485_293ddac7e4_15
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l8481_887e8b869a_8.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("ctx")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l8486_032807d4e6_19
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l8485_293ddac7e4_15
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l8487_7edc8f583b_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l8487_7edc8f583b_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l8487_7edc8f583b_33
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = "effect"
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_36, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l8488_8a4a4ba4fe_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l8488_8a4a4ba4fe_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l8487_7edc8f583b_33
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l8488_8a4a4ba4fe_40
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_43, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l8489_0d55963ede_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l8489_0d55963ede_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = local_t2p_l8489_0d55963ede_46
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l8487_7edc8f583b_33
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l8488_8a4a4ba4fe_40
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_54 = _Cell("")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(0.0)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("()=>{let active;let activeEpoch;let stopped=false;let unsubscribe=()=>{};const stop=()=>{if(stopped)return;stopped=true;unsubscribe();const dispose=active;active=void 0;activeEpoch=void 0;dispose?.()};const reconcile=()=>{if(stopped)return;const spec=this._core.specDynamic(key);const epoch=this._core.declarationEpoch(key);if(active!==void 0&&activeEpoch===epoch)return;const dispose=active;active=void 0;activeEpoch=void 0;dispose?.();if(spec===void 0)return;const disposeEffect=ctx.effect(callback,`slots.inject(${JSON.stringify(key)}): declaration`);active=()=>{disposeEffect()};activeEpoch=epoch};const changed=()=>{try{reconcile()}catch(error){if(error?.code===`INACTIVE_EFFECT`){stop();return}stop();const failure=error instanceof Error?error:new Error(String(error));queueMicrotask(()=>{throw failure})}};unsubscribe=this._core.subscribeDeclaration(key,changed);try{reconcile()}catch(error){stop();throw error}return stop}")
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(False)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(True)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l8473_4c57588af4_0.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l8481_887e8b869a_8.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l8483_46c639416f_10.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l8484_8f9e1104d1_11.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l8485_293ddac7e4_15
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            def value_69(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_70 = capture0.get()
                                    value_71 = _Cell(value_70)
                                    value_72 = capture1.get()
                                    value_73 = _storage._copy_1aae260824799b(value_72, True)
                                    value_74 = _Cell(value_73)
                                    value_75 = capture2.get()
                                    value_76 = _storage._copy_1aae260824799b(value_75, True)
                                    value_77 = _Cell(value_76)
                                    value_78 = capture3.get()
                                    value_79 = _storage._copy_1aae260824799b(value_78, True)
                                    value_80 = _Cell(value_79)
                                    value_81 = capture4.get()
                                    value_82 = _Cell(value_81)
                                    return value_69(value_71, value_74, value_77, value_80, value_82)
                                return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_83 = _roots.keep(value_69(value_60, value_62, value_64, value_66, value_68))
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_54, value_55, value_56, value_57, value_58, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_87 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(True)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_87, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l8490_b78b9d8c3f_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l8490_b78b9d8c3f_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l8490_b78b9d8c3f_89
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = "stringify"
                                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_93,))
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_92, value_95)
                                    _stmt_stack[-1].append(value_96)
                                    local_t2p_l8491_9f5979bfe2_96 = value_96
                                    _roots.scopes[-1].append(local_t2p_l8491_9f5979bfe2_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l8490_b78b9d8c3f_89
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l8491_9f5979bfe2_96
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_99, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    local_t2p_l8492_25b2c9d7ee_102 = value_102
                                    _roots.scopes[-1].append(local_t2p_l8492_25b2c9d7ee_102)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_104 = local_t2p_l8492_25b2c9d7ee_102
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l8490_b78b9d8c3f_89
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l8491_9f5979bfe2_96
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                with _roots.heap.scope_context:
                                    try:
                                        value_110 = local_t2p_l8483_46c639416f_10.get()
                                        value_111 = _Cell(value_110)
                                        value_112 = _Vector([value_111], 1)
                                        local_t2p_l8493_792749389b_112 = _roots.bind(_Cell(value_112))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_114 = _roots.keep(local_t2p_l8493_792749389b_112)
                                    value_115 = value_114
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_105, value_107, value_109, value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = value_117
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_119)
                            value_121 = value_120 + ")"
                            value_122 = "slots.inject(" + value_121
                            value_123 = value_122
                            value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_123,))
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _roots.keep(_Vector([value_86, value_125], 2))
                            local_t2p_l8494_1c2dde83e2_126 = _roots.bind(_Cell(value_126))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_128 = _roots.keep(local_t2p_l8494_1c2dde83e2_126)
                        value_129 = value_128
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_49, value_51, value_53, value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = value_131
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = _Cell("")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(0.0)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("()=>{disposeController()}")
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(False)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(True)
                _stmt_stack[-1].append(value_139)
                value_140 = local_t2p_l8473_4c57588af4_0.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = local_t2p_l8486_032807d4e6_19
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                def value_144(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_145 = capture0.get()
                        value_146 = _Cell(value_145)
                        value_147 = capture1.get()
                        value_148 = _Cell(value_147)
                        return value_144(value_146, value_148)
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4), (state, capture0, capture1,))
                value_149 = _roots.keep(value_144(value_141, value_143))
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_135, value_136, value_137, value_138, value_139, value_150)
                _stmt_stack[-1].append(value_151)
                _roots.operands[0].append(value_151)
                return value_151
            except (_Return, _Thrown) as _stmt_error:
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
                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_152)
                return value_152
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_67010____2bd1a137b9 = False
def fn_resource_0_mjs_t2p_fn_67010____2bd1a137b9(state, local_t2p_l8565_02a009a932_0, local_t2p_l8566_1c1d94160a_1, local_t2p_l8567_1acd070a8d_2, local_t2p_l8568_5ea1dd7375_3, local_t2p_l8569_06b65a6fb8_4, local_t2p_l8570_d899d3d216_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_67010____2bd1a137b9"
    global _linked_fn_resource_0_mjs_t2p_fn_67010____2bd1a137b9, unit_3d0c4d3b503e, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_67010____2bd1a137b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_67010____2bd1a137b9 = True
    with state._heap.frame(state, (local_t2p_l8565_02a009a932_0, local_t2p_l8566_1c1d94160a_1, local_t2p_l8567_1acd070a8d_2, local_t2p_l8568_5ea1dd7375_3, local_t2p_l8569_06b65a6fb8_4, local_t2p_l8570_d899d3d216_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8566_1c1d94160a_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_locale")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8567_1acd070a8d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_11, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l8566_1c1d94160a_1.get()
                                local_t2p_l8571_0ab84e22be_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l8571_0ab84e22be_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "_locale"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_21,))
                                local_t2p_l8572_12fd8b0181_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l8572_12fd8b0181_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_24 = 0.0
                                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_24,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = value_26
                                    local_t2p_l8573_9f113afee8_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l8573_9f113afee8_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l8571_0ab84e22be_19
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l8572_12fd8b0181_22
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l8573_9f113afee8_27
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(True)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_30, value_32, value_34, value_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = local_t2p_l8573_9f113afee8_27
                                value_38 = value_37
                            value_39 = _roots.keep(value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_67141____ce1be10db2 = False
def fn_resource_0_mjs_t2p_fn_67141____ce1be10db2(state, local_t2p_l8650_7821e915fb_0, local_t2p_l8651_fd53707ff4_1, local_t2p_l8652_1dfcf40b99_2, local_t2p_l8653_bd47333bbb_3, local_t2p_l8654_4c9f9c3daa_4, local_t2p_l8655_903e4facf3_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_67141____ce1be10db2"
    global _linked_fn_resource_0_mjs_t2p_fn_67141____ce1be10db2, unit_48257737a064, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_67141____ce1be10db2:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_67141____ce1be10db2 = True
    with state._heap.frame(state, (local_t2p_l8650_7821e915fb_0, local_t2p_l8651_fd53707ff4_1, local_t2p_l8652_1dfcf40b99_2, local_t2p_l8653_bd47333bbb_3, local_t2p_l8654_4c9f9c3daa_4, local_t2p_l8655_903e4facf3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l8651_fd53707ff4_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_rootContributions")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l8656_fe50193ee3_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l8656_fe50193ee3_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l8656_fe50193ee3_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "push"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l8657_249182362f_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l8657_249182362f_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l8656_fe50193ee3_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l8657_249182362f_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l8658_d5f597545a_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l8658_d5f597545a_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l8658_d5f597545a_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l8656_fe50193ee3_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l8657_249182362f_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l8652_1dfcf40b99_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l8659_994cbd7beb_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l8659_994cbd7beb_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l8651_fd53707ff4_1.get()
                                    local_t2p_l8660_8153ae4bed_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l8660_8153ae4bed_42)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l8660_8153ae4bed_42
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = "rebuildRootBinding"
                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_46,))
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_45, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l8661_3e2fc8f931_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l8661_3e2fc8f931_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l8660_8153ae4bed_42
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l8661_3e2fc8f931_49
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_52, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    local_t2p_l8662_f39d35117f_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l8662_f39d35117f_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = local_t2p_l8662_f39d35117f_55
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l8660_8153ae4bed_42
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l8661_3e2fc8f931_49
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                with _roots.heap.scope_context:
                                    try:
                                        value_63 = _Vector([], 0)
                                        local_t2p_l8663_3cd5a75dac_63 = _roots.bind(_Cell(value_63))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_65 = _roots.keep(local_t2p_l8663_3cd5a75dac_63)
                                    value_66 = value_65
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_58, value_60, value_62, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = value_68
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_41:
                        if value_41.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l8664_2ce462ffec_69 = _roots.bind(_Cell(value_41.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_71 = local_t2p_l8651_fd53707ff4_1.get()
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell("_rootContributions")
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_72, value_73)
                                            _stmt_stack[-1].append(value_74)
                                            local_t2p_l8665_992b089a45_74 = value_74
                                            _roots.scopes[-1].append(local_t2p_l8665_992b089a45_74)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_76 = local_t2p_l8665_992b089a45_74
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = "pop"
                                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_78,))
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_77, value_80)
                                            _stmt_stack[-1].append(value_81)
                                            local_t2p_l8666_c4ec30740f_81 = value_81
                                            _roots.scopes[-1].append(local_t2p_l8666_c4ec30740f_81)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_83 = local_t2p_l8665_992b089a45_74
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = local_t2p_l8666_c4ec30740f_81
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_84, value_86)
                                            _stmt_stack[-1].append(value_87)
                                            local_t2p_l8667_75c8ca1e93_87 = value_87
                                            _roots.scopes[-1].append(local_t2p_l8667_75c8ca1e93_87)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_89 = local_t2p_l8667_75c8ca1e93_87
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = local_t2p_l8665_992b089a45_74
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = local_t2p_l8666_c4ec30740f_81
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        def value_95():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_96 = _Vector([], 0)
                                                    local_t2p_l8668_70080e6f52_96 = _roots.bind(_Cell(value_96))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_98 = _roots.keep(local_t2p_l8668_70080e6f52_96)
                                                value_99 = value_98
                                            return value_99
                                        value_100 = _roots.keep(value_95())
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_90, value_92, value_94, value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = value_102
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l8664_2ce462ffec_69.get()
                                    _stmt_stack[-1].append(value_104)
                                    raise _Thrown("_exception_1aae260824799b", value_104, True)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = _Cell("")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(0.0)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("()=>{const index=this._rootContributions.indexOf(contribution);if(index===-1)return;this._rootContributions.splice(index,1);this.rebuildRootBinding()}")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(False)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(True)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l8650_7821e915fb_0.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l8651_fd53707ff4_1.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l8652_1dfcf40b99_2.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                def value_116(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_call_67280____4754a21417(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_117 = capture0.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture1.get()
                        value_120 = _storage._copy_1aae260824799b(value_119, True)
                        value_121 = _Cell(value_120)
                        value_122 = capture2.get()
                        value_123 = _storage._copy_1aae260824799b(value_122, True)
                        value_124 = _Cell(value_123)
                        return value_116(value_118, value_121, value_124)
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_67280____4754a21417, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_67280____4754a21417), (state, capture0, capture1, capture2,))
                value_125 = _roots.keep(value_116(value_111, value_113, value_115))
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_105, value_106, value_107, value_108, value_109, value_126)
                _stmt_stack[-1].append(value_127)
                raise _Return(value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_128)
                raise _Return(value_128)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_69036____2837cffd3d = False
def fn_resource_0_mjs_t2p_call_69036____2837cffd3d(state, local_t2p_l9062_28a803d13d_0, local_t2p_l9063_9b54320165_1, local_t2p_l9064_8259c523a7_2, local_t2p_l9065_d5e1153a0b_3, local_t2p_l9066_d0f6d7a002_4, local_t2p_l9067_d20829e19e_5, local_t2p_l9068_295ba48ba5_6, local_t2p_l9069_27d955f12a_7, local_t2p_l9070_1c17382520_8, local_t2p_l9071_dc32d1b317_9, local_t2p_l9072_7f7b0d515e_10):
    "Generated function: fn_resource_0_mjs_t2p_call_69036____2837cffd3d"
    global _linked_fn_resource_0_mjs_t2p_call_69036____2837cffd3d, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_69036____2837cffd3d:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_69036____2837cffd3d = True
    with state._heap.frame(state, (local_t2p_l9062_28a803d13d_0, local_t2p_l9063_9b54320165_1, local_t2p_l9064_8259c523a7_2, local_t2p_l9065_d5e1153a0b_3, local_t2p_l9066_d0f6d7a002_4, local_t2p_l9067_d20829e19e_5, local_t2p_l9068_295ba48ba5_6, local_t2p_l9069_27d955f12a_7, local_t2p_l9070_1c17382520_8, local_t2p_l9071_dc32d1b317_9, local_t2p_l9072_7f7b0d515e_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9062_28a803d13d_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9063_9b54320165_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9064_8259c523a7_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9065_d5e1153a0b_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9066_d0f6d7a002_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9067_d20829e19e_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9068_295ba48ba5_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9069_27d955f12a_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9071_dc32d1b317_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9070_1c17382520_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9072_7f7b0d515e_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9072_7f7b0d515e_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_method_69036____da7d168f1a(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_74563____fe84cf6731 = False
def fn_resource_0_mjs_t2p_call_74563____fe84cf6731(state, local_t2p_l9810_a544ece10c_0, local_t2p_l9811_72303f29ef_1, local_t2p_l9812_3cb0d00195_2, local_t2p_l9813_a543bc2a9c_3, local_t2p_l9814_b55307d0d5_4):
    "Generated function: fn_resource_0_mjs_t2p_call_74563____fe84cf6731"
    global _linked_fn_resource_0_mjs_t2p_call_74563____fe84cf6731, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_74563____fe84cf6731:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_74563____fe84cf6731 = True
    with state._heap.frame(state, (local_t2p_l9810_a544ece10c_0, local_t2p_l9811_72303f29ef_1, local_t2p_l9812_3cb0d00195_2, local_t2p_l9813_a543bc2a9c_3, local_t2p_l9814_b55307d0d5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l9810_a544ece10c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9814_b55307d0d5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l9811_72303f29ef_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9812_3cb0d00195_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_74563____c9e057fd04(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_call_80648____ac36ead1a6 = False
def fn_resource_0_mjs_t2p_call_80648____ac36ead1a6(state, local_t2p_l10301_bad2f6cad0_0, local_t2p_l10302_4c658258e6_1, local_t2p_l10303_2048f9c5b3_2, local_t2p_l10304_47dd1635a4_3, local_t2p_l10305_5260920e1f_4, local_t2p_l10306_0452c610c3_5):
    "Generated function: fn_resource_0_mjs_t2p_call_80648____ac36ead1a6"
    global _linked_fn_resource_0_mjs_t2p_call_80648____ac36ead1a6, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_80648____ac36ead1a6:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_80648____ac36ead1a6 = True
    with state._heap.frame(state, (local_t2p_l10301_bad2f6cad0_0, local_t2p_l10302_4c658258e6_1, local_t2p_l10303_2048f9c5b3_2, local_t2p_l10304_47dd1635a4_3, local_t2p_l10305_5260920e1f_4, local_t2p_l10306_0452c610c3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10301_bad2f6cad0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10302_4c658258e6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10303_2048f9c5b3_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10304_47dd1635a4_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l10305_5260920e1f_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_80648____d44c170eb8(state, value_8, value_10, value_12, value_14, value_16)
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
