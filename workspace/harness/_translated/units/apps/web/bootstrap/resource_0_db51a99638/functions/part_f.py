# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7 = False
def fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7"
    global _linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7, unit_2d3b924127bd, unit_4c2ce7d21b60, unit_508c2b477129, unit_891d62c5f64a, unit_e8a5ae1c6959, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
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
                local_t2p_l16_0ee134e0ea_1 = value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l17_abcbcd630c_3 = value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l18_8601e4b9fd_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l19_4c1a73dcb3_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l20_414de710bd_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_top_19946____d802d006dc(state)
                local_t2p_l21_5df930dc86_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l49_dfa465f779_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_3)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l50_a93244f920_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = local_t2p_l49_dfa465f779_3
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l50_a93244f920_7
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
                        value_22 = local_t2p_l50_a93244f920_7
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_9, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l51_495981ac44_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l51_495981ac44_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("prototype")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l52_4223434bf1_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l49_dfa465f779_3
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l51_495981ac44_24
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
                    value_36 = local_t2p_l51_495981ac44_24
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
def fn_resource_0_mjs_t2p_async_1100_1320_1352__adfd3748fa(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3) -> None:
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
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l142_7614050236_3.get()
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
                        local_t2p_l143_6d81c35155_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l143_6d81c35155_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l143_6d81c35155_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "throwIfAborted"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l144_afba9a0f90_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l143_6d81c35155_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l144_afba9a0f90_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l145_0cd52f4c23_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l145_0cd52f4c23_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l143_6d81c35155_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l144_afba9a0f90_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l146_e0c98ecf34_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l146_e0c98ecf34_32)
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
                value_39 = local_t2p_l142_7614050236_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l140_e536a2cffc_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l141_870182163f_2.get()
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
def fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f = True
    with state._heap.frame(state, (local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l150_e87f8ce08f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l150_e87f8ce08f_3.get()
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
def fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c(state, local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c, unit_36522bb3f655, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_1100_1120_1389__3f7085fe3c = True
    with state._heap.frame(state, (local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l184_b59a86a168_3.get()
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
                value_11 = local_t2p_l184_b59a86a168_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l181_d33c509333_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l182_cadb927072_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l183_c8ce4b4dfb_2.get()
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
def fn_resource_0_mjs_t2p_fn_81____5bec739c79(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, local_t2p_l261_2cf8e99793_3):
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
    with state._heap.frame(state, (local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, local_t2p_l261_2cf8e99793_3,)) as _roots:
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
                local_t2p_l262_1a84a42345_7 = value_7
                _roots.scopes[-1].append(local_t2p_l262_1a84a42345_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l262_1a84a42345_7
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
                local_t2p_l263_8a9df07565_16 = value_16
                _roots.scopes[-1].append(local_t2p_l263_8a9df07565_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l263_8a9df07565_16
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
                local_t2p_l264_f5e4a8caf5_25 = value_25
                _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l265_b22032509d_29 = value_29
                _roots.scopes[-1].append(local_t2p_l265_b22032509d_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l265_b22032509d_29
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
                local_t2p_l266_fee92970db_38 = value_38
                _roots.scopes[-1].append(local_t2p_l266_fee92970db_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l266_fee92970db_38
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
                value_45 = local_t2p_l262_1a84a42345_7
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l267_652bd99482_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l267_652bd99482_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l267_652bd99482_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("exports")
                        _stmt_stack[-1].append(value_51)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_52)
                                local_t2p_l268_7121389634_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l268_7121389634_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_54 = local_t2p_l268_7121389634_52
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
                    value_58 = local_t2p_l267_652bd99482_47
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
                value_62 = local_t2p_l263_8a9df07565_16
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l262_1a84a42345_7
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
                        local_t2p_l269_2fffba3d24_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l269_2fffba3d24_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l269_2fffba3d24_74
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = "defineProperties"
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_78,))
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_77, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l270_e75ef8568a_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l270_e75ef8568a_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l269_2fffba3d24_74
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l270_e75ef8568a_81
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_84, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l271_bf8de92c10_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l271_bf8de92c10_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = local_t2p_l271_bf8de92c10_87
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l269_2fffba3d24_74
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l270_e75ef8568a_81
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l263_8a9df07565_16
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
                                    local_t2p_l272_de3e04135b_99 = value_99
                                    _roots.scopes[-1].append(local_t2p_l272_de3e04135b_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l272_de3e04135b_99
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("__esModule")
                                    _stmt_stack[-1].append(value_103)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_104)
                                            local_t2p_l273_599ca134c8_104 = value_104
                                            _roots.scopes[-1].append(local_t2p_l273_599ca134c8_104)
                                        with _roots.heap.statement_context:
                                            value_106 = local_t2p_l273_599ca134c8_104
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
                                        value_113 = local_t2p_l273_599ca134c8_104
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
                                    value_117 = local_t2p_l272_de3e04135b_99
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
                                            local_t2p_l274_814c01004e_128 = value_128
                                            _roots.scopes[-1].append(local_t2p_l274_814c01004e_128)
                                        with _roots.heap.statement_context:
                                            value_130 = local_t2p_l274_814c01004e_128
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
                                        value_137 = local_t2p_l274_814c01004e_128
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
                                value_141 = local_t2p_l272_de3e04135b_99
                                value_142 = value_141
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _roots.keep(_Vector([value_98, value_143], 2))
                            local_t2p_l275_13f950b6f8_144 = _roots.bind(_Cell(value_144))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_146 = _roots.keep(local_t2p_l275_13f950b6f8_144)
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
                value_151 = local_t2p_l264_f5e4a8caf5_25
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l261_2cf8e99793_3.get()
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
                        local_t2p_l276_55f02fefb6_160 = _roots.bind(_Cell(value_160))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_162 = _roots.keep(local_t2p_l276_55f02fefb6_160)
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
                value_170 = local_t2p_l265_b22032509d_29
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
                value_175 = local_t2p_l266_fee92970db_38
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l264_f5e4a8caf5_25
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l265_b22032509d_29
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
                        value_184 = local_t2p_l263_8a9df07565_16
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                        _stmt_stack[-1].append(value_186)
                        local_t2p_l277_0aa4415d08_186 = value_186
                        _roots.scopes[-1].append(local_t2p_l277_0aa4415d08_186)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l278_ed361bf816_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l278_ed361bf816_189)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_191 = local_t2p_l265_b22032509d_29
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                            _stmt_stack[-1].append(value_193)
                            local_t2p_l279_6d31a1df08_193 = value_193
                            _roots.scopes[-1].append(local_t2p_l279_6d31a1df08_193)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l277_0aa4415d08_186
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = local_t2p_l278_ed361bf816_189
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l279_6d31a1df08_193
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
                        value_203 = local_t2p_l279_6d31a1df08_193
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
                        value_206 = local_t2p_l263_8a9df07565_16
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                        _stmt_stack[-1].append(value_208)
                        local_t2p_l280_ccb2842d97_208 = value_208
                        _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_208)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l281_864fd093f5_211 = value_211
                        _roots.scopes[-1].append(local_t2p_l281_864fd093f5_211)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_213 = local_t2p_l266_fee92970db_38
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                            _stmt_stack[-1].append(value_215)
                            local_t2p_l282_eccd916f33_215 = value_215
                            _roots.scopes[-1].append(local_t2p_l282_eccd916f33_215)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_217 = local_t2p_l280_ccb2842d97_208
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = local_t2p_l281_864fd093f5_211
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = local_t2p_l282_eccd916f33_215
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
                        value_225 = local_t2p_l282_eccd916f33_215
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
                        value_228 = local_t2p_l263_8a9df07565_16
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                        _stmt_stack[-1].append(value_230)
                        local_t2p_l283_a60f7df81f_230 = value_230
                        _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_230)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l284_dfa7d30a39_233 = value_233
                        _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_233)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_235 = local_t2p_l266_fee92970db_38
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                            _stmt_stack[-1].append(value_237)
                            local_t2p_l285_2425caa580_237 = value_237
                            _roots.scopes[-1].append(local_t2p_l285_2425caa580_237)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_239 = local_t2p_l283_a60f7df81f_230
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = local_t2p_l284_dfa7d30a39_233
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = local_t2p_l285_2425caa580_237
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
                        value_247 = local_t2p_l285_2425caa580_237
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
                value_250 = local_t2p_l262_1a84a42345_7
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
def fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440(state, local_t2p_l428_bb839307d8_0, local_t2p_l429_566fb868c4_1, local_t2p_l430_688a88d892_2, local_t2p_l431_a3c7a6ae7b_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440, unit_51fda80c043a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440 = True
    with state._heap.frame(state, (local_t2p_l428_bb839307d8_0, local_t2p_l429_566fb868c4_1, local_t2p_l430_688a88d892_2, local_t2p_l431_a3c7a6ae7b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l431_a3c7a6ae7b_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("frame_5523")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l432_a407c87dff_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l432_a407c87dff_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l433_9754cc4ce1_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_11)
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
                            local_t2p_l434_82ee72bd7a_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l432_a407c87dff_8
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l433_9754cc4ce1_11
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l434_82ee72bd7a_16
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
                        value_26 = local_t2p_l434_82ee72bd7a_16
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
                value_29 = local_t2p_l431_a3c7a6ae7b_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l428_bb839307d8_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l429_566fb868c4_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l430_688a88d892_2.get()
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
def fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc(state, local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, local_t2p_l473_c953517ffb_2, local_t2p_l474_1c07885d0b_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_5497_5518_6369__82f2d162bc = True
    with state._heap.frame(state, (local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, local_t2p_l473_c953517ffb_2, local_t2p_l474_1c07885d0b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l474_1c07885d0b_3.get()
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
                value_11 = local_t2p_l474_1c07885d0b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l471_c83676c4ec_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l472_0e053d156a_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l473_c953517ffb_2.get()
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
def fn_resource_0_mjs_t2p_call_6434____496da42951(state, local_t2p_l517_0d317d136f_0, local_t2p_l518_0660c091ee_1, local_t2p_l519_8cffd8b1b1_2, local_t2p_l520_24a0ed1c81_3, local_t2p_l521_fb7dbd9e24_4):
    "Generated function: fn_resource_0_mjs_t2p_call_6434____496da42951"
    global _linked_fn_resource_0_mjs_t2p_call_6434____496da42951, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_6434____496da42951:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_6434____496da42951 = True
    with state._heap.frame(state, (local_t2p_l517_0d317d136f_0, local_t2p_l518_0660c091ee_1, local_t2p_l519_8cffd8b1b1_2, local_t2p_l520_24a0ed1c81_3, local_t2p_l521_fb7dbd9e24_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l517_0d317d136f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l521_fb7dbd9e24_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l518_0660c091ee_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l519_8cffd8b1b1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l520_24a0ed1c81_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l521_fb7dbd9e24_4.get()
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
def fn_resource_0_mjs_t2p_fn_3965____6efa299b99(state, local_t2p_l851_e0ba5d4a20_0, local_t2p_l852_424eb2d74c_1, local_t2p_l853_a16b08583d_2, local_t2p_l854_15d1a88b43_3, local_t2p_l855_9448e4b991_4, local_t2p_l856_5b0935ece8_5, local_t2p_l857_d26d744a14_6):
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
    with state._heap.frame(state, (local_t2p_l851_e0ba5d4a20_0, local_t2p_l852_424eb2d74c_1, local_t2p_l853_a16b08583d_2, local_t2p_l854_15d1a88b43_3, local_t2p_l855_9448e4b991_4, local_t2p_l856_5b0935ece8_5, local_t2p_l857_d26d744a14_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l854_15d1a88b43_3.get()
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
                                value_14 = local_t2p_l852_424eb2d74c_1.get()
                                local_t2p_l858_b94bc366e1_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l858_b94bc366e1_14)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l858_b94bc366e1_14
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = "executionError"
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_18,))
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_17, value_20)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l859_766004e18a_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l859_766004e18a_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l858_b94bc366e1_14
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l859_766004e18a_21
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_24, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l860_be2c5d7a16_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l860_be2c5d7a16_27)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = local_t2p_l860_be2c5d7a16_27
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l858_b94bc366e1_14
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l859_766004e18a_21
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_35 = local_t2p_l853_a16b08583d_2.get()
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
                                            value_39 = local_t2p_l852_424eb2d74c_1.get()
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
                                            local_t2p_l861_4b34706d3a_48 = value_48
                                            _roots.scopes[-1].append(local_t2p_l861_4b34706d3a_48)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_50 = local_t2p_l861_4b34706d3a_48
                                        value_51 = value_50.tag
                                        value_52 = value_51 == 0
                                        value_53 = value_52
                                        if not value_52:
                                            value_54 = local_t2p_l861_4b34706d3a_48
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
                                                        local_t2p_l862_a313879781_66 = _roots.bind(_Cell(value_66))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_68 = _roots.keep(local_t2p_l862_a313879781_66)
                                                    value_69 = value_68
                                                return value_69
                                            value_70 = _roots.keep(value_62())
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_61, value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_57 = value_72
                                        else:
                                            value_73 = local_t2p_l861_4b34706d3a_48
                                            value_57 = value_73
                                        value_74 = _roots.keep(value_57)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _roots.keep(_Vector([value_38, value_75], 2))
                                    local_t2p_l863_185c50f04b_76 = _roots.bind(_Cell(value_76))
                                value_78 = _roots.keep(local_t2p_l863_185c50f04b_76)
                                value_79 = value_78
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_30, value_32, value_34, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _roots.keep(_Vector([value_83], 1))
                        local_t2p_l864_9b48ecaf9c_84 = _roots.bind(_Cell(value_84))
                    value_86 = _roots.keep(local_t2p_l864_9b48ecaf9c_84)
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
def fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a(state, local_t2p_l933_33669da8e1_0, local_t2p_l934_aad8be63d6_1, local_t2p_l935_a115a2bb49_2, local_t2p_l936_06c9f58fca_3) -> None:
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
    with state._heap.frame(state, (local_t2p_l933_33669da8e1_0, local_t2p_l934_aad8be63d6_1, local_t2p_l935_a115a2bb49_2, local_t2p_l936_06c9f58fca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l936_06c9f58fca_3.get()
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
                        value_16 = local_t2p_l933_33669da8e1_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l936_06c9f58fca_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l936_06c9f58fca_3.get()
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
                        local_t2p_l937_05a72c8605_39 = _roots.bind(_Cell(value_39))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l937_05a72c8605_39)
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
                value_47 = local_t2p_l936_06c9f58fca_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l933_33669da8e1_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l934_aad8be63d6_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l935_a115a2bb49_2.get()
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
def fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4(state, local_t2p_l1004_c427ada3bf_0, local_t2p_l1005_b9cccd6e93_1, local_t2p_l1006_14395d4aad_2, local_t2p_l1007_cf393ce8a8_3, local_t2p_l1008_bf0a245b94_4):
    "Generated function: fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4"
    global _linked_fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4, unit_36522bb3f655, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_method_3134____f569d7f3b4 = True
    with state._heap.frame(state, (local_t2p_l1004_c427ada3bf_0, local_t2p_l1005_b9cccd6e93_1, local_t2p_l1006_14395d4aad_2, local_t2p_l1007_cf393ce8a8_3, local_t2p_l1008_bf0a245b94_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1007_cf393ce8a8_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1008_bf0a245b94_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1009_59750beb02_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1009_59750beb02_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_14 = local_t2p_l1009_59750beb02_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("@t2:async:3142:3148:parameterInput")
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1008_bf0a245b94_4.get()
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
                            value_23 = local_t2p_l1009_59750beb02_10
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
                            value_29 = local_t2p_l1009_59750beb02_10
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l1004_c427ada3bf_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1005_b9cccd6e93_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1006_14395d4aad_2.get()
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
                                local_t2p_l1010_9d06159309_46 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l1009_59750beb02_10
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l1010_9d06159309_46.get()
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
                                    value_53 = local_t2p_l1009_59750beb02_10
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

_linked_fn_resource_0_mjs_t2p_fn_19662____b72e9b1056 = False
def fn_resource_0_mjs_t2p_fn_19662____b72e9b1056(state, local_t2p_l1261_b8de300dd3_0, local_t2p_l1262_54f2257155_1, local_t2p_l1263_ded13b6c2a_2, local_t2p_l1264_205ab2dc4c_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_19662____b72e9b1056"
    global _linked_fn_resource_0_mjs_t2p_fn_19662____b72e9b1056, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_19662____b72e9b1056:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_19662____b72e9b1056 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1261_b8de300dd3_0, local_t2p_l1262_54f2257155_1, local_t2p_l1263_ded13b6c2a_2, local_t2p_l1264_205ab2dc4c_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_call_10128____d7a182381f = False
def fn_resource_0_mjs_t2p_call_10128____d7a182381f(state, local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1, local_t2p_l1541_ba1e5be0e1_2, local_t2p_l1542_f50184dca6_3, local_t2p_l1543_5841177602_4, local_t2p_l1544_fd520a9449_5, local_t2p_l1545_5900c977cb_6):
    "Generated function: fn_resource_0_mjs_t2p_call_10128____d7a182381f"
    global _linked_fn_resource_0_mjs_t2p_call_10128____d7a182381f, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_10128____d7a182381f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_10128____d7a182381f = True
    with state._heap.frame(state, (local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1, local_t2p_l1541_ba1e5be0e1_2, local_t2p_l1542_f50184dca6_3, local_t2p_l1543_5841177602_4, local_t2p_l1544_fd520a9449_5, local_t2p_l1545_5900c977cb_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1539_13f4ece946_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1540_6320537a83_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1541_ba1e5be0e1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1545_5900c977cb_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1542_f50184dca6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1543_5841177602_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_10128____52a45ec45e(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_method_10262____b7368f627c = False
def fn_resource_0_mjs_t2p_method_10262____b7368f627c(state, local_t2p_l1731_c24e0893ea_0, local_t2p_l1732_87c7f8248c_1, local_t2p_l1733_9f592727ef_2, local_t2p_l1734_7752b93034_3, local_t2p_l1735_548abfbf50_4, local_t2p_l1736_d5257b47c1_5):
    "Generated function: fn_resource_0_mjs_t2p_method_10262____b7368f627c"
    global _linked_fn_resource_0_mjs_t2p_method_10262____b7368f627c, unit_232313f05355, unit_2a4ff9200202, unit_2d3b924127bd, unit_36522bb3f655, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_508c2b477129, unit_51fda80c043a, unit_73e301235121, unit_7c31b37bd0b6, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e54da5a4103e, unit_e8a5ae1c6959, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_method_10262____b7368f627c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638 import types as unit_7c31b37bd0b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_method_10262____b7368f627c = True
    with state._heap.frame(state, (local_t2p_l1731_c24e0893ea_0, local_t2p_l1732_87c7f8248c_1, local_t2p_l1733_9f592727ef_2, local_t2p_l1734_7752b93034_3, local_t2p_l1735_548abfbf50_4, local_t2p_l1736_d5257b47c1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("rec")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1737_c8d83a8490_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("spec")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l1738_b927b68822_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("priority")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l1739_18e2cbe73b_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("occupantHint")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l1740_c799d710c8_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("entry")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1741_52cb2ec999_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1741_52cb2ec999_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("next")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l1742_86d2310fff_29 = value_29
                _roots.scopes[-1].append(local_t2p_l1742_86d2310fff_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1737_c8d83a8490_9.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l1734_7752b93034_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("records")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l1743_be3afb5a83_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l1743_be3afb5a83_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l1743_be3afb5a83_36
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = "get"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_39, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l1744_8831f91762_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l1744_8831f91762_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l1743_be3afb5a83_36
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l1744_8831f91762_43
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l1745_aac493346b_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l1745_aac493346b_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l1745_aac493346b_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l1743_be3afb5a83_36
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l1744_8831f91762_43
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l1735_548abfbf50_4.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell("name")
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_58, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _roots.keep(_Vector([value_61], 1))
                            local_t2p_l1746_0f8e5d6a4a_62 = _roots.bind(_Cell(value_62))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_64 = _roots.keep(local_t2p_l1746_0f8e5d6a4a_62)
                        value_65 = value_64
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_52, value_54, value_56, value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = value_67
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_71 = local_t2p_l1737_c8d83a8490_9.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l1747_13cc937230_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l1747_13cc937230_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l1747_13cc937230_73
                    value_76 = value_75.tag
                    value_77 = value_76 == 0
                    value_78 = value_77
                    if not value_77:
                        value_79 = local_t2p_l1747_13cc937230_73
                        value_80 = value_79.tag
                        value_81 = value_80 == 1
                        value_78 = value_81
                    if value_78:
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_83)
                        value_82 = value_83
                    else:
                        value_84 = local_t2p_l1747_13cc937230_73
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("spec")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_82 = value_87
                    value_88 = _roots.keep(value_82)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_89)
                value_91 = not (value_90)
                value_92 = value_91
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_92,))
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_94)
                if value_95:
                    _stmt_stack.append([])
                    try:
                        value_96 = _Cell("Error")
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(True)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_96, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_100 = local_t2p_l1735_548abfbf50_4.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell("name")
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_101, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_104)
                                value_106 = value_105 + "\" is not declared (a parent entry's children table must declare it)"
                                value_107 = "slot \"" + value_106
                                value_108 = value_107
                                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_108,))
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _roots.keep(_Vector([value_110], 1))
                                local_t2p_l1748_bf64237973_111 = _roots.bind(_Cell(value_111))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l1748_bf64237973_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_99, value_115)
                        _stmt_stack[-1].append(value_116)
                        raise _Thrown("_exception_1aae260824799b", value_116, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_117 = local_t2p_l1738_b927b68822_13.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l1737_c8d83a8490_9.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("spec")
                _stmt_stack[-1].append(value_123)
                value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_122, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_127 = local_t2p_l1739_18e2cbe73b_17.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("priority")
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_130, value_131)
                        _stmt_stack[-1].append(value_132)
                        local_t2p_l1749_56fde570e9_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l1749_56fde570e9_132)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_134 = local_t2p_l1749_56fde570e9_132
                    value_135 = value_134.tag
                    value_136 = value_135 == 0
                    value_137 = value_136
                    if not value_136:
                        value_138 = local_t2p_l1749_56fde570e9_132
                        value_139 = value_138.tag
                        value_140 = value_139 == 1
                        value_137 = value_140
                    if value_137:
                        value_142 = 0.0
                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_142,))
                        _stmt_stack[-1].append(value_143)
                        value_141 = value_143
                    else:
                        value_144 = local_t2p_l1749_56fde570e9_132
                        value_141 = value_144
                    value_145 = _roots.keep(value_141)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_128, value_146)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_148 = local_t2p_l1740_c799d710c8_21.get()
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("occupantHint")
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(1.0)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("occupant=>`at priority ${priority}${occupant.registrant!==void 0?` (registered by ${occupant.registrant})`:``} — register at a different priority to shadow it (lowest renders)`")
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(False)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(True)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l1731_c24e0893ea_0.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l1739_18e2cbe73b_17.get()
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                def value_159(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_10527____4451bc80e2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_160 = capture0.get()
                        value_161 = _Cell(value_160)
                        value_162 = capture1.get()
                        value_163 = _Cell(value_162)
                        return value_159(value_161, value_163)
                    return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_10527____4451bc80e2, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_10527____4451bc80e2), (state, capture0, capture1,))
                value_164 = _roots.keep(value_159(value_156, value_158))
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_150, value_151, value_152, value_153, value_154, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_149, value_167)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_169 = local_t2p_l1738_b927b68822_13.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell("kind")
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_172, value_173)
                        _stmt_stack[-1].append(value_174)
                        local_t2p_l1750_e488db930d_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l1750_e488db930d_174)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l1751_5e65aafe8c_175 = 5
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_177 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_179 = local_t2p_l1751_5e65aafe8c_175
                                    value_180 = value_179 == 5
                                    value_181 = value_180
                                    if value_180:
                                        value_182 = local_t2p_l1750_e488db930d_174
                                        value_183 = "single"
                                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_183,))
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _storage._equal_1aae260824799b(value_182, value_184)
                                        value_181 = value_185
                                    if value_181:
                                        def value_186():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            try:
                                                local_t2p_l1751_5e65aafe8c_175 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_186()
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
                                    value_187 = local_t2p_l1751_5e65aafe8c_175
                                    value_188 = value_187 == 5
                                    value_189 = value_188
                                    if value_188:
                                        value_190 = local_t2p_l1750_e488db930d_174
                                        value_191 = "keyed"
                                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_191,))
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = _storage._equal_1aae260824799b(value_190, value_192)
                                        value_189 = value_193
                                    if value_189:
                                        def value_194():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            try:
                                                local_t2p_l1751_5e65aafe8c_175 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_194()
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
                                    value_195 = local_t2p_l1751_5e65aafe8c_175
                                    value_196 = value_195 == 5
                                    value_197 = value_196
                                    if value_196:
                                        value_198 = local_t2p_l1750_e488db930d_174
                                        value_199 = "list"
                                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_199,))
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = _storage._equal_1aae260824799b(value_198, value_200)
                                        value_197 = value_201
                                    if value_197:
                                        def value_202():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            try:
                                                local_t2p_l1751_5e65aafe8c_175 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_202()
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
                                    value_203 = local_t2p_l1751_5e65aafe8c_175
                                    value_204 = value_203 == 5
                                    value_205 = value_204
                                    if value_204:
                                        value_206 = local_t2p_l1750_e488db930d_174
                                        value_207 = "hoc"
                                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_207,))
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _storage._equal_1aae260824799b(value_206, value_208)
                                        value_205 = value_209
                                    if value_205:
                                        def value_210():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            try:
                                                local_t2p_l1751_5e65aafe8c_175 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_210()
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
                                    value_211 = local_t2p_l1751_5e65aafe8c_175
                                    value_212 = value_211 == 5
                                    value_213 = value_212
                                    if value_212:
                                        value_214 = local_t2p_l1750_e488db930d_174
                                        value_215 = "chain"
                                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_215,))
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _storage._equal_1aae260824799b(value_214, value_216)
                                        value_213 = value_217
                                    if value_213:
                                        def value_218():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            try:
                                                local_t2p_l1751_5e65aafe8c_175 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_218()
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
                                    value_219 = local_t2p_l1751_5e65aafe8c_175
                                    value_220 = value_219 <= 0
                                    if value_220:
                                        def value_221():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_222 = _Cell("occupant")
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(False)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_222, value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        local_t2p_l1752_a379a55461_224 = value_224
                                                        _roots.scopes[-1].append(local_t2p_l1752_a379a55461_224)
                                                    with _roots.heap.statement_context:
                                                        value_226 = local_t2p_l1752_a379a55461_224
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_228 = local_t2p_l1737_c8d83a8490_9.get()
                                                                _stmt_stack[-1].append(value_228)
                                                                value_229 = _Cell(value_228)
                                                                _stmt_stack[-1].append(value_229)
                                                                value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                                                                _stmt_stack[-1].append(value_230)
                                                                value_231 = _Cell(value_230)
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = _Cell("entries")
                                                                _stmt_stack[-1].append(value_232)
                                                                value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_231, value_232)
                                                                _stmt_stack[-1].append(value_233)
                                                                local_t2p_l1753_86c471d44f_233 = value_233
                                                                _roots.scopes[-1].append(local_t2p_l1753_86c471d44f_233)
                                                            with _roots.heap.statement_context:
                                                                value_235 = local_t2p_l1753_86c471d44f_233
                                                                value_236 = _Cell(value_235)
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = "find"
                                                                value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_237,))
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = _Cell(value_238)
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_236, value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                local_t2p_l1754_c6fa8987d4_240 = value_240
                                                                _roots.scopes[-1].append(local_t2p_l1754_c6fa8987d4_240)
                                                            with _roots.heap.statement_context:
                                                                value_242 = local_t2p_l1753_86c471d44f_233
                                                                value_243 = _Cell(value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = local_t2p_l1754_c6fa8987d4_240
                                                                value_245 = _Cell(value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_243, value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                local_t2p_l1755_fd2098fd46_246 = value_246
                                                                _roots.scopes[-1].append(local_t2p_l1755_fd2098fd46_246)
                                                            value_248 = local_t2p_l1755_fd2098fd46_246
                                                            value_249 = _Cell(value_248)
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = local_t2p_l1753_86c471d44f_233
                                                            value_251 = _Cell(value_250)
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = local_t2p_l1754_c6fa8987d4_240
                                                            value_253 = _Cell(value_252)
                                                            _stmt_stack[-1].append(value_253)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_254 = _Cell("")
                                                                    _stmt_stack[-1].append(value_254)
                                                                    value_255 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_255)
                                                                    value_256 = _Cell("e=>(e.options.priority??0)===priority")
                                                                    _stmt_stack[-1].append(value_256)
                                                                    value_257 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_257)
                                                                    value_258 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_258)
                                                                    value_259 = local_t2p_l1731_c24e0893ea_0.get()
                                                                    _stmt_stack[-1].append(value_259)
                                                                    value_260 = _Cell(value_259)
                                                                    _stmt_stack[-1].append(value_260)
                                                                    value_261 = local_t2p_l1739_18e2cbe73b_17.get()
                                                                    _stmt_stack[-1].append(value_261)
                                                                    value_262 = _Cell(value_261)
                                                                    _stmt_stack[-1].append(value_262)
                                                                    def value_263(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_10770____2756c18d5c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_264 = capture0.get()
                                                                            value_265 = _Cell(value_264)
                                                                            value_266 = capture1.get()
                                                                            value_267 = _Cell(value_266)
                                                                            return value_263(value_265, value_267)
                                                                        return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_10770____2756c18d5c, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_10770____2756c18d5c), (state, capture0, capture1,))
                                                                    value_268 = _roots.keep(value_263(value_260, value_262))
                                                                    value_269 = _Cell(value_268)
                                                                    _stmt_stack[-1].append(value_269)
                                                                    value_270 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_254, value_255, value_256, value_257, value_258, value_269)
                                                                    _stmt_stack[-1].append(value_270)
                                                                    value_271 = _Cell(value_270)
                                                                    _stmt_stack[-1].append(value_271)
                                                                    value_272 = _roots.keep(_Vector([value_271], 1))
                                                                    local_t2p_l1756_25fbec2ec3_272 = _roots.bind(_Cell(value_272))
                                                                value_274 = _roots.keep(local_t2p_l1756_25fbec2ec3_272)
                                                                value_275 = value_274
                                                            value_276 = _Cell(value_275)
                                                            _stmt_stack[-1].append(value_276)
                                                            value_277 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_249, value_251, value_253, value_276)
                                                            _stmt_stack[-1].append(value_277)
                                                            value_278 = value_277
                                                        value_279 = _Cell(value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_227, value_279)
                                                    with _roots.heap.statement_context:
                                                        value_281 = local_t2p_l1752_a379a55461_224
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_284)
                                                        if value_285:
                                                            with _roots.heap.statement_context:
                                                                value_286 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_286)
                                                                value_287 = _Cell(True)
                                                                _stmt_stack[-1].append(value_287)
                                                                value_288 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_286, value_287)
                                                                _stmt_stack[-1].append(value_288)
                                                                value_289 = _Cell(value_288)
                                                                _stmt_stack[-1].append(value_289)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_290 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_290)
                                                                        value_291 = _Cell(value_290)
                                                                        _stmt_stack[-1].append(value_291)
                                                                        value_292 = _Cell("name")
                                                                        _stmt_stack[-1].append(value_292)
                                                                        value_293 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_291, value_292)
                                                                        _stmt_stack[-1].append(value_293)
                                                                        value_294 = _Cell(value_293)
                                                                        _stmt_stack[-1].append(value_294)
                                                                        value_295 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_294)
                                                                        value_296 = "single slot \"" + value_295
                                                                        value_297 = local_t2p_l1740_c799d710c8_21.get()
                                                                        _stmt_stack[-1].append(value_297)
                                                                        value_298 = _Cell(value_297)
                                                                        _stmt_stack[-1].append(value_298)
                                                                        value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                                                                        _stmt_stack[-1].append(value_299)
                                                                        value_300 = _Cell(value_299)
                                                                        _stmt_stack[-1].append(value_300)
                                                                        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_301)
                                                                        value_302 = _Cell(value_301)
                                                                        _stmt_stack[-1].append(value_302)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_303 = local_t2p_l1752_a379a55461_224
                                                                                value_304 = _Cell(value_303)
                                                                                _stmt_stack[-1].append(value_304)
                                                                                value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_304)
                                                                                _stmt_stack[-1].append(value_305)
                                                                                value_306 = _Cell(value_305)
                                                                                _stmt_stack[-1].append(value_306)
                                                                                value_307 = _roots.keep(_Vector([value_306], 1))
                                                                                local_t2p_l1757_1d9acc1885_307 = _roots.bind(_Cell(value_307))
                                                                            value_309 = _roots.keep(local_t2p_l1757_1d9acc1885_307)
                                                                            value_310 = value_309
                                                                        value_311 = _Cell(value_310)
                                                                        _stmt_stack[-1].append(value_311)
                                                                        value_312 = _Cell("occupantHint")
                                                                        _stmt_stack[-1].append(value_312)
                                                                        value_313 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_313)
                                                                        value_314 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_300, value_302, value_311, value_312, value_313)
                                                                        _stmt_stack[-1].append(value_314)
                                                                        value_315 = _Cell(value_314)
                                                                        _stmt_stack[-1].append(value_315)
                                                                        value_316 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_315)
                                                                        value_317 = value_316 + ""
                                                                        value_318 = "\" already has a registration " + value_317
                                                                        value_319 = value_296 + value_318
                                                                        value_320 = value_319
                                                                        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_320,))
                                                                        _stmt_stack[-1].append(value_321)
                                                                        value_322 = _Cell(value_321)
                                                                        _stmt_stack[-1].append(value_322)
                                                                        value_323 = _roots.keep(_Vector([value_322], 1))
                                                                        local_t2p_l1758_fe53652931_323 = _roots.bind(_Cell(value_323))
                                                                    value_325 = _roots.keep(local_t2p_l1758_fe53652931_323)
                                                                    value_326 = value_325
                                                                value_327 = _Cell(value_326)
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_289, value_327)
                                                                _stmt_stack[-1].append(value_328)
                                                                raise _Thrown("_exception_1aae260824799b", value_328, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_329 = unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_10706____8aca539e24._empty_0
                                                        _stmt_stack[-1].append(value_329)
                                                        raise _Thrown("_exception_b1f5570d8dbb16", value_329, True)
                                        value_221()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_330 = local_t2p_l1751_5e65aafe8c_175
                                    value_331 = value_330 <= 1
                                    if value_331:
                                        def value_332():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_333 = _Cell("occupant")
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = _Cell(False)
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_333, value_334)
                                                        _stmt_stack[-1].append(value_335)
                                                        local_t2p_l1759_d77ab98d2b_335 = value_335
                                                        _roots.scopes[-1].append(local_t2p_l1759_d77ab98d2b_335)
                                                    with _roots.heap.statement_context:
                                                        value_337 = local_t2p_l1735_548abfbf50_4.get()
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = _Cell(value_337)
                                                        _stmt_stack[-1].append(value_338)
                                                        value_339 = _Cell("key")
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_338, value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = _Cell(value_340)
                                                        _stmt_stack[-1].append(value_341)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_342 = 0.0
                                                                value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_342,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = value_344
                                                        value_346 = _Cell(value_345)
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_341, value_346)
                                                        value_348 = value_347
                                                        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_348,))
                                                        _stmt_stack[-1].append(value_349)
                                                        value_350 = _Cell(value_349)
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_350)
                                                        if value_351:
                                                            with _roots.heap.statement_context:
                                                                value_352 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_352)
                                                                value_353 = _Cell(True)
                                                                _stmt_stack[-1].append(value_353)
                                                                value_354 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_352, value_353)
                                                                _stmt_stack[-1].append(value_354)
                                                                value_355 = _Cell(value_354)
                                                                _stmt_stack[-1].append(value_355)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_356 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_356)
                                                                        value_357 = _Cell(value_356)
                                                                        _stmt_stack[-1].append(value_357)
                                                                        value_358 = _Cell("name")
                                                                        _stmt_stack[-1].append(value_358)
                                                                        value_359 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_357, value_358)
                                                                        _stmt_stack[-1].append(value_359)
                                                                        value_360 = _Cell(value_359)
                                                                        _stmt_stack[-1].append(value_360)
                                                                        value_361 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_360)
                                                                        value_362 = value_361 + "\" requires options.key"
                                                                        value_363 = "keyed slot \"" + value_362
                                                                        value_364 = value_363
                                                                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_364,))
                                                                        _stmt_stack[-1].append(value_365)
                                                                        value_366 = _Cell(value_365)
                                                                        _stmt_stack[-1].append(value_366)
                                                                        value_367 = _roots.keep(_Vector([value_366], 1))
                                                                        local_t2p_l1760_a56754c5c5_367 = _roots.bind(_Cell(value_367))
                                                                    value_369 = _roots.keep(local_t2p_l1760_a56754c5c5_367)
                                                                    value_370 = value_369
                                                                value_371 = _Cell(value_370)
                                                                _stmt_stack[-1].append(value_371)
                                                                value_372 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_355, value_371)
                                                                _stmt_stack[-1].append(value_372)
                                                                raise _Thrown("_exception_1aae260824799b", value_372, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_373 = local_t2p_l1759_d77ab98d2b_335
                                                        value_374 = _Cell(value_373)
                                                        _stmt_stack[-1].append(value_374)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_375 = local_t2p_l1737_c8d83a8490_9.get()
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = _Cell(value_375)
                                                                _stmt_stack[-1].append(value_376)
                                                                value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_376)
                                                                _stmt_stack[-1].append(value_377)
                                                                value_378 = _Cell(value_377)
                                                                _stmt_stack[-1].append(value_378)
                                                                value_379 = _Cell("entries")
                                                                _stmt_stack[-1].append(value_379)
                                                                value_380 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_378, value_379)
                                                                _stmt_stack[-1].append(value_380)
                                                                local_t2p_l1761_226bbb179e_380 = value_380
                                                                _roots.scopes[-1].append(local_t2p_l1761_226bbb179e_380)
                                                            with _roots.heap.statement_context:
                                                                value_382 = local_t2p_l1761_226bbb179e_380
                                                                value_383 = _Cell(value_382)
                                                                _stmt_stack[-1].append(value_383)
                                                                value_384 = "find"
                                                                value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_384,))
                                                                _stmt_stack[-1].append(value_385)
                                                                value_386 = _Cell(value_385)
                                                                _stmt_stack[-1].append(value_386)
                                                                value_387 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_383, value_386)
                                                                _stmt_stack[-1].append(value_387)
                                                                local_t2p_l1762_7b5c061821_387 = value_387
                                                                _roots.scopes[-1].append(local_t2p_l1762_7b5c061821_387)
                                                            with _roots.heap.statement_context:
                                                                value_389 = local_t2p_l1761_226bbb179e_380
                                                                value_390 = _Cell(value_389)
                                                                _stmt_stack[-1].append(value_390)
                                                                value_391 = local_t2p_l1762_7b5c061821_387
                                                                value_392 = _Cell(value_391)
                                                                _stmt_stack[-1].append(value_392)
                                                                value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_390, value_392)
                                                                _stmt_stack[-1].append(value_393)
                                                                local_t2p_l1763_196a0fa073_393 = value_393
                                                                _roots.scopes[-1].append(local_t2p_l1763_196a0fa073_393)
                                                            value_395 = local_t2p_l1763_196a0fa073_393
                                                            value_396 = _Cell(value_395)
                                                            _stmt_stack[-1].append(value_396)
                                                            value_397 = local_t2p_l1761_226bbb179e_380
                                                            value_398 = _Cell(value_397)
                                                            _stmt_stack[-1].append(value_398)
                                                            value_399 = local_t2p_l1762_7b5c061821_387
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_401 = _Cell("")
                                                                    _stmt_stack[-1].append(value_401)
                                                                    value_402 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_402)
                                                                    value_403 = _Cell("e=>e.options.key===options.key&&(e.options.priority??0)===priority")
                                                                    _stmt_stack[-1].append(value_403)
                                                                    value_404 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_404)
                                                                    value_405 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_405)
                                                                    value_406 = local_t2p_l1731_c24e0893ea_0.get()
                                                                    _stmt_stack[-1].append(value_406)
                                                                    value_407 = _Cell(value_406)
                                                                    _stmt_stack[-1].append(value_407)
                                                                    value_408 = local_t2p_l1735_548abfbf50_4.get()
                                                                    _stmt_stack[-1].append(value_408)
                                                                    value_409 = _Cell(value_408)
                                                                    _stmt_stack[-1].append(value_409)
                                                                    value_410 = local_t2p_l1739_18e2cbe73b_17.get()
                                                                    _stmt_stack[-1].append(value_410)
                                                                    value_411 = _Cell(value_410)
                                                                    _stmt_stack[-1].append(value_411)
                                                                    def value_412(capture0, capture1, capture2):
                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                            return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_11067____83fb9ac327(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                        def clone():
                                                                            value_413 = capture0.get()
                                                                            value_414 = _Cell(value_413)
                                                                            value_415 = capture1.get()
                                                                            value_416 = _storage._copy_1aae260824799b(value_415, True)
                                                                            value_417 = _Cell(value_416)
                                                                            value_418 = capture2.get()
                                                                            value_419 = _Cell(value_418)
                                                                            return value_412(value_414, value_417, value_419)
                                                                        return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_11067____83fb9ac327, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_11067____83fb9ac327), (state, capture0, capture1, capture2,))
                                                                    value_420 = _roots.keep(value_412(value_407, value_409, value_411))
                                                                    value_421 = _Cell(value_420)
                                                                    _stmt_stack[-1].append(value_421)
                                                                    value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_401, value_402, value_403, value_404, value_405, value_421)
                                                                    _stmt_stack[-1].append(value_422)
                                                                    value_423 = _Cell(value_422)
                                                                    _stmt_stack[-1].append(value_423)
                                                                    value_424 = _roots.keep(_Vector([value_423], 1))
                                                                    local_t2p_l1764_761977bbe0_424 = _roots.bind(_Cell(value_424))
                                                                value_426 = _roots.keep(local_t2p_l1764_761977bbe0_424)
                                                                value_427 = value_426
                                                            value_428 = _Cell(value_427)
                                                            _stmt_stack[-1].append(value_428)
                                                            value_429 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_396, value_398, value_400, value_428)
                                                            _stmt_stack[-1].append(value_429)
                                                            value_430 = value_429
                                                        value_431 = _Cell(value_430)
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_374, value_431)
                                                    with _roots.heap.statement_context:
                                                        value_433 = local_t2p_l1759_d77ab98d2b_335
                                                        value_434 = _Cell(value_433)
                                                        _stmt_stack[-1].append(value_434)
                                                        value_435 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_434)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = _Cell(value_435)
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_436)
                                                        if value_437:
                                                            with _roots.heap.statement_context:
                                                                value_438 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_438)
                                                                value_439 = _Cell(True)
                                                                _stmt_stack[-1].append(value_439)
                                                                value_440 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_438, value_439)
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = _Cell(value_440)
                                                                _stmt_stack[-1].append(value_441)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_442 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_442)
                                                                        value_443 = _Cell(value_442)
                                                                        _stmt_stack[-1].append(value_443)
                                                                        value_444 = _Cell("name")
                                                                        _stmt_stack[-1].append(value_444)
                                                                        value_445 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_443, value_444)
                                                                        _stmt_stack[-1].append(value_445)
                                                                        value_446 = _Cell(value_445)
                                                                        _stmt_stack[-1].append(value_446)
                                                                        value_447 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_446)
                                                                        value_448 = value_447 + "\" already has an entry for key \""
                                                                        value_449 = "keyed slot \"" + value_448
                                                                        value_450 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_450)
                                                                        value_451 = _Cell(value_450)
                                                                        _stmt_stack[-1].append(value_451)
                                                                        value_452 = _Cell("key")
                                                                        _stmt_stack[-1].append(value_452)
                                                                        value_453 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_451, value_452)
                                                                        _stmt_stack[-1].append(value_453)
                                                                        value_454 = _Cell(value_453)
                                                                        _stmt_stack[-1].append(value_454)
                                                                        value_455 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_454)
                                                                        value_456 = value_455 + "\" "
                                                                        value_457 = local_t2p_l1740_c799d710c8_21.get()
                                                                        _stmt_stack[-1].append(value_457)
                                                                        value_458 = _Cell(value_457)
                                                                        _stmt_stack[-1].append(value_458)
                                                                        value_459 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_458)
                                                                        _stmt_stack[-1].append(value_459)
                                                                        value_460 = _Cell(value_459)
                                                                        _stmt_stack[-1].append(value_460)
                                                                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_461)
                                                                        value_462 = _Cell(value_461)
                                                                        _stmt_stack[-1].append(value_462)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_463 = local_t2p_l1759_d77ab98d2b_335
                                                                                value_464 = _Cell(value_463)
                                                                                _stmt_stack[-1].append(value_464)
                                                                                value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464)
                                                                                _stmt_stack[-1].append(value_465)
                                                                                value_466 = _Cell(value_465)
                                                                                _stmt_stack[-1].append(value_466)
                                                                                value_467 = _roots.keep(_Vector([value_466], 1))
                                                                                local_t2p_l1765_66a86edfd2_467 = _roots.bind(_Cell(value_467))
                                                                            value_469 = _roots.keep(local_t2p_l1765_66a86edfd2_467)
                                                                            value_470 = value_469
                                                                        value_471 = _Cell(value_470)
                                                                        _stmt_stack[-1].append(value_471)
                                                                        value_472 = _Cell("occupantHint")
                                                                        _stmt_stack[-1].append(value_472)
                                                                        value_473 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_473)
                                                                        value_474 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_460, value_462, value_471, value_472, value_473)
                                                                        _stmt_stack[-1].append(value_474)
                                                                        value_475 = _Cell(value_474)
                                                                        _stmt_stack[-1].append(value_475)
                                                                        value_476 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_475)
                                                                        value_477 = value_476 + ""
                                                                        value_478 = value_456 + value_477
                                                                        value_479 = value_449 + value_478
                                                                        value_480 = value_479
                                                                        value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_480,))
                                                                        _stmt_stack[-1].append(value_481)
                                                                        value_482 = _Cell(value_481)
                                                                        _stmt_stack[-1].append(value_482)
                                                                        value_483 = _roots.keep(_Vector([value_482], 1))
                                                                        local_t2p_l1766_b803a03842_483 = _roots.bind(_Cell(value_483))
                                                                    value_485 = _roots.keep(local_t2p_l1766_b803a03842_483)
                                                                    value_486 = value_485
                                                                value_487 = _Cell(value_486)
                                                                _stmt_stack[-1].append(value_487)
                                                                value_488 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_441, value_487)
                                                                _stmt_stack[-1].append(value_488)
                                                                raise _Thrown("_exception_1aae260824799b", value_488, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_489 = unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_10706____8aca539e24._empty_0
                                                        _stmt_stack[-1].append(value_489)
                                                        raise _Thrown("_exception_b1f5570d8dbb16", value_489, True)
                                        value_332()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_490 = local_t2p_l1751_5e65aafe8c_175
                                    value_491 = value_490 <= 2
                                    if value_491:
                                        def value_492():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_493 = _Cell("occupant")
                                                        _stmt_stack[-1].append(value_493)
                                                        value_494 = _Cell(False)
                                                        _stmt_stack[-1].append(value_494)
                                                        value_495 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_493, value_494)
                                                        _stmt_stack[-1].append(value_495)
                                                        local_t2p_l1767_da81caf929_495 = value_495
                                                        _roots.scopes[-1].append(local_t2p_l1767_da81caf929_495)
                                                    with _roots.heap.statement_context:
                                                        value_497 = local_t2p_l1735_548abfbf50_4.get()
                                                        _stmt_stack[-1].append(value_497)
                                                        value_498 = _Cell(value_497)
                                                        _stmt_stack[-1].append(value_498)
                                                        value_499 = _Cell("id")
                                                        _stmt_stack[-1].append(value_499)
                                                        value_500 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_498, value_499)
                                                        _stmt_stack[-1].append(value_500)
                                                        value_501 = _Cell(value_500)
                                                        _stmt_stack[-1].append(value_501)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_502 = 0.0
                                                                value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_502,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                            _stmt_stack[-1].append(value_504)
                                                            value_505 = value_504
                                                        value_506 = _Cell(value_505)
                                                        _stmt_stack[-1].append(value_506)
                                                        value_507 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_501, value_506)
                                                        value_508 = value_507
                                                        value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_508,))
                                                        _stmt_stack[-1].append(value_509)
                                                        value_510 = _Cell(value_509)
                                                        _stmt_stack[-1].append(value_510)
                                                        value_511 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_510)
                                                        if value_511:
                                                            with _roots.heap.statement_context:
                                                                value_512 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_512)
                                                                value_513 = _Cell(True)
                                                                _stmt_stack[-1].append(value_513)
                                                                value_514 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_512, value_513)
                                                                _stmt_stack[-1].append(value_514)
                                                                value_515 = _Cell(value_514)
                                                                _stmt_stack[-1].append(value_515)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_516 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_516)
                                                                        value_517 = _Cell(value_516)
                                                                        _stmt_stack[-1].append(value_517)
                                                                        value_518 = _Cell("name")
                                                                        _stmt_stack[-1].append(value_518)
                                                                        value_519 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_517, value_518)
                                                                        _stmt_stack[-1].append(value_519)
                                                                        value_520 = _Cell(value_519)
                                                                        _stmt_stack[-1].append(value_520)
                                                                        value_521 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_520)
                                                                        value_522 = value_521 + "\" requires options.id"
                                                                        value_523 = "list slot \"" + value_522
                                                                        value_524 = value_523
                                                                        value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_524,))
                                                                        _stmt_stack[-1].append(value_525)
                                                                        value_526 = _Cell(value_525)
                                                                        _stmt_stack[-1].append(value_526)
                                                                        value_527 = _roots.keep(_Vector([value_526], 1))
                                                                        local_t2p_l1768_42c9df9c34_527 = _roots.bind(_Cell(value_527))
                                                                    value_529 = _roots.keep(local_t2p_l1768_42c9df9c34_527)
                                                                    value_530 = value_529
                                                                value_531 = _Cell(value_530)
                                                                _stmt_stack[-1].append(value_531)
                                                                value_532 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_515, value_531)
                                                                _stmt_stack[-1].append(value_532)
                                                                raise _Thrown("_exception_1aae260824799b", value_532, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_533 = local_t2p_l1767_da81caf929_495
                                                        value_534 = _Cell(value_533)
                                                        _stmt_stack[-1].append(value_534)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_535 = local_t2p_l1737_c8d83a8490_9.get()
                                                                _stmt_stack[-1].append(value_535)
                                                                value_536 = _Cell(value_535)
                                                                _stmt_stack[-1].append(value_536)
                                                                value_537 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_536)
                                                                _stmt_stack[-1].append(value_537)
                                                                value_538 = _Cell(value_537)
                                                                _stmt_stack[-1].append(value_538)
                                                                value_539 = _Cell("entries")
                                                                _stmt_stack[-1].append(value_539)
                                                                value_540 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_538, value_539)
                                                                _stmt_stack[-1].append(value_540)
                                                                local_t2p_l1769_49d1eccc2f_540 = value_540
                                                                _roots.scopes[-1].append(local_t2p_l1769_49d1eccc2f_540)
                                                            with _roots.heap.statement_context:
                                                                value_542 = local_t2p_l1769_49d1eccc2f_540
                                                                value_543 = _Cell(value_542)
                                                                _stmt_stack[-1].append(value_543)
                                                                value_544 = "find"
                                                                value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_544,))
                                                                _stmt_stack[-1].append(value_545)
                                                                value_546 = _Cell(value_545)
                                                                _stmt_stack[-1].append(value_546)
                                                                value_547 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_543, value_546)
                                                                _stmt_stack[-1].append(value_547)
                                                                local_t2p_l1770_1bbe12fe52_547 = value_547
                                                                _roots.scopes[-1].append(local_t2p_l1770_1bbe12fe52_547)
                                                            with _roots.heap.statement_context:
                                                                value_549 = local_t2p_l1769_49d1eccc2f_540
                                                                value_550 = _Cell(value_549)
                                                                _stmt_stack[-1].append(value_550)
                                                                value_551 = local_t2p_l1770_1bbe12fe52_547
                                                                value_552 = _Cell(value_551)
                                                                _stmt_stack[-1].append(value_552)
                                                                value_553 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_550, value_552)
                                                                _stmt_stack[-1].append(value_553)
                                                                local_t2p_l1771_dbf24c329b_553 = value_553
                                                                _roots.scopes[-1].append(local_t2p_l1771_dbf24c329b_553)
                                                            value_555 = local_t2p_l1771_dbf24c329b_553
                                                            value_556 = _Cell(value_555)
                                                            _stmt_stack[-1].append(value_556)
                                                            value_557 = local_t2p_l1769_49d1eccc2f_540
                                                            value_558 = _Cell(value_557)
                                                            _stmt_stack[-1].append(value_558)
                                                            value_559 = local_t2p_l1770_1bbe12fe52_547
                                                            value_560 = _Cell(value_559)
                                                            _stmt_stack[-1].append(value_560)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_561 = _Cell("")
                                                                    _stmt_stack[-1].append(value_561)
                                                                    value_562 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_562)
                                                                    value_563 = _Cell("e=>e.options.id===options.id&&(e.options.priority??0)===priority")
                                                                    _stmt_stack[-1].append(value_563)
                                                                    value_564 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_564)
                                                                    value_565 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_565)
                                                                    value_566 = local_t2p_l1731_c24e0893ea_0.get()
                                                                    _stmt_stack[-1].append(value_566)
                                                                    value_567 = _Cell(value_566)
                                                                    _stmt_stack[-1].append(value_567)
                                                                    value_568 = local_t2p_l1735_548abfbf50_4.get()
                                                                    _stmt_stack[-1].append(value_568)
                                                                    value_569 = _Cell(value_568)
                                                                    _stmt_stack[-1].append(value_569)
                                                                    value_570 = local_t2p_l1739_18e2cbe73b_17.get()
                                                                    _stmt_stack[-1].append(value_570)
                                                                    value_571 = _Cell(value_570)
                                                                    _stmt_stack[-1].append(value_571)
                                                                    def value_572(capture0, capture1, capture2):
                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                            return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_11407____b4c3265852(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                        def clone():
                                                                            value_573 = capture0.get()
                                                                            value_574 = _Cell(value_573)
                                                                            value_575 = capture1.get()
                                                                            value_576 = _storage._copy_1aae260824799b(value_575, True)
                                                                            value_577 = _Cell(value_576)
                                                                            value_578 = capture2.get()
                                                                            value_579 = _Cell(value_578)
                                                                            return value_572(value_574, value_577, value_579)
                                                                        return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_11407____b4c3265852, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_11407____b4c3265852), (state, capture0, capture1, capture2,))
                                                                    value_580 = _roots.keep(value_572(value_567, value_569, value_571))
                                                                    value_581 = _Cell(value_580)
                                                                    _stmt_stack[-1].append(value_581)
                                                                    value_582 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_561, value_562, value_563, value_564, value_565, value_581)
                                                                    _stmt_stack[-1].append(value_582)
                                                                    value_583 = _Cell(value_582)
                                                                    _stmt_stack[-1].append(value_583)
                                                                    value_584 = _roots.keep(_Vector([value_583], 1))
                                                                    local_t2p_l1772_72bdba7adb_584 = _roots.bind(_Cell(value_584))
                                                                value_586 = _roots.keep(local_t2p_l1772_72bdba7adb_584)
                                                                value_587 = value_586
                                                            value_588 = _Cell(value_587)
                                                            _stmt_stack[-1].append(value_588)
                                                            value_589 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_556, value_558, value_560, value_588)
                                                            _stmt_stack[-1].append(value_589)
                                                            value_590 = value_589
                                                        value_591 = _Cell(value_590)
                                                        _stmt_stack[-1].append(value_591)
                                                        value_592 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_534, value_591)
                                                    with _roots.heap.statement_context:
                                                        value_593 = local_t2p_l1767_da81caf929_495
                                                        value_594 = _Cell(value_593)
                                                        _stmt_stack[-1].append(value_594)
                                                        value_595 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_594)
                                                        _stmt_stack[-1].append(value_595)
                                                        value_596 = _Cell(value_595)
                                                        _stmt_stack[-1].append(value_596)
                                                        value_597 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_596)
                                                        if value_597:
                                                            with _roots.heap.statement_context:
                                                                value_598 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_598)
                                                                value_599 = _Cell(True)
                                                                _stmt_stack[-1].append(value_599)
                                                                value_600 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_598, value_599)
                                                                _stmt_stack[-1].append(value_600)
                                                                value_601 = _Cell(value_600)
                                                                _stmt_stack[-1].append(value_601)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_602 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_602)
                                                                        value_603 = _Cell(value_602)
                                                                        _stmt_stack[-1].append(value_603)
                                                                        value_604 = _Cell("name")
                                                                        _stmt_stack[-1].append(value_604)
                                                                        value_605 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_603, value_604)
                                                                        _stmt_stack[-1].append(value_605)
                                                                        value_606 = _Cell(value_605)
                                                                        _stmt_stack[-1].append(value_606)
                                                                        value_607 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_606)
                                                                        value_608 = value_607 + "\" already has an entry with id \""
                                                                        value_609 = "list slot \"" + value_608
                                                                        value_610 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_610)
                                                                        value_611 = _Cell(value_610)
                                                                        _stmt_stack[-1].append(value_611)
                                                                        value_612 = _Cell("id")
                                                                        _stmt_stack[-1].append(value_612)
                                                                        value_613 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_611, value_612)
                                                                        _stmt_stack[-1].append(value_613)
                                                                        value_614 = _Cell(value_613)
                                                                        _stmt_stack[-1].append(value_614)
                                                                        value_615 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_614)
                                                                        value_616 = value_615 + "\" "
                                                                        value_617 = local_t2p_l1740_c799d710c8_21.get()
                                                                        _stmt_stack[-1].append(value_617)
                                                                        value_618 = _Cell(value_617)
                                                                        _stmt_stack[-1].append(value_618)
                                                                        value_619 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_618)
                                                                        _stmt_stack[-1].append(value_619)
                                                                        value_620 = _Cell(value_619)
                                                                        _stmt_stack[-1].append(value_620)
                                                                        value_621 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_621)
                                                                        value_622 = _Cell(value_621)
                                                                        _stmt_stack[-1].append(value_622)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_623 = local_t2p_l1767_da81caf929_495
                                                                                value_624 = _Cell(value_623)
                                                                                _stmt_stack[-1].append(value_624)
                                                                                value_625 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_624)
                                                                                _stmt_stack[-1].append(value_625)
                                                                                value_626 = _Cell(value_625)
                                                                                _stmt_stack[-1].append(value_626)
                                                                                value_627 = _roots.keep(_Vector([value_626], 1))
                                                                                local_t2p_l1773_d2f56b3abe_627 = _roots.bind(_Cell(value_627))
                                                                            value_629 = _roots.keep(local_t2p_l1773_d2f56b3abe_627)
                                                                            value_630 = value_629
                                                                        value_631 = _Cell(value_630)
                                                                        _stmt_stack[-1].append(value_631)
                                                                        value_632 = _Cell("occupantHint")
                                                                        _stmt_stack[-1].append(value_632)
                                                                        value_633 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_633)
                                                                        value_634 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_620, value_622, value_631, value_632, value_633)
                                                                        _stmt_stack[-1].append(value_634)
                                                                        value_635 = _Cell(value_634)
                                                                        _stmt_stack[-1].append(value_635)
                                                                        value_636 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_635)
                                                                        value_637 = value_636 + ""
                                                                        value_638 = value_616 + value_637
                                                                        value_639 = value_609 + value_638
                                                                        value_640 = value_639
                                                                        value_641 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_640,))
                                                                        _stmt_stack[-1].append(value_641)
                                                                        value_642 = _Cell(value_641)
                                                                        _stmt_stack[-1].append(value_642)
                                                                        value_643 = _roots.keep(_Vector([value_642], 1))
                                                                        local_t2p_l1774_3bfeff7585_643 = _roots.bind(_Cell(value_643))
                                                                    value_645 = _roots.keep(local_t2p_l1774_3bfeff7585_643)
                                                                    value_646 = value_645
                                                                value_647 = _Cell(value_646)
                                                                _stmt_stack[-1].append(value_647)
                                                                value_648 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_601, value_647)
                                                                _stmt_stack[-1].append(value_648)
                                                                raise _Thrown("_exception_1aae260824799b", value_648, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_649 = unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_10706____8aca539e24._empty_0
                                                        _stmt_stack[-1].append(value_649)
                                                        raise _Thrown("_exception_b1f5570d8dbb16", value_649, True)
                                        value_492()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_650 = local_t2p_l1751_5e65aafe8c_175
                                    value_651 = value_650 <= 3
                                    if value_651:
                                        def value_652():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_653 = _Cell("occupant")
                                                        _stmt_stack[-1].append(value_653)
                                                        value_654 = _Cell(False)
                                                        _stmt_stack[-1].append(value_654)
                                                        value_655 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_653, value_654)
                                                        _stmt_stack[-1].append(value_655)
                                                        local_t2p_l1775_97ccce7152_655 = value_655
                                                        _roots.scopes[-1].append(local_t2p_l1775_97ccce7152_655)
                                                    with _roots.heap.statement_context:
                                                        value_657 = local_t2p_l1735_548abfbf50_4.get()
                                                        _stmt_stack[-1].append(value_657)
                                                        value_658 = _Cell(value_657)
                                                        _stmt_stack[-1].append(value_658)
                                                        value_659 = _Cell("id")
                                                        _stmt_stack[-1].append(value_659)
                                                        value_660 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_658, value_659)
                                                        _stmt_stack[-1].append(value_660)
                                                        value_661 = _Cell(value_660)
                                                        _stmt_stack[-1].append(value_661)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_662 = 0.0
                                                                value_663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_662,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_664 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                            _stmt_stack[-1].append(value_664)
                                                            value_665 = value_664
                                                        value_666 = _Cell(value_665)
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_661, value_666)
                                                        value_668 = value_667
                                                        value_669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_668,))
                                                        _stmt_stack[-1].append(value_669)
                                                        value_670 = _Cell(value_669)
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_670)
                                                        if value_671:
                                                            with _roots.heap.statement_context:
                                                                value_672 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_672)
                                                                value_673 = _Cell(True)
                                                                _stmt_stack[-1].append(value_673)
                                                                value_674 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_672, value_673)
                                                                _stmt_stack[-1].append(value_674)
                                                                value_675 = _Cell(value_674)
                                                                _stmt_stack[-1].append(value_675)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_676 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_676)
                                                                        value_677 = _Cell(value_676)
                                                                        _stmt_stack[-1].append(value_677)
                                                                        value_678 = _Cell("name")
                                                                        _stmt_stack[-1].append(value_678)
                                                                        value_679 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_677, value_678)
                                                                        _stmt_stack[-1].append(value_679)
                                                                        value_680 = _Cell(value_679)
                                                                        _stmt_stack[-1].append(value_680)
                                                                        value_681 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_680)
                                                                        value_682 = value_681 + "\" requires options.id"
                                                                        value_683 = "hoc slot \"" + value_682
                                                                        value_684 = value_683
                                                                        value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_684,))
                                                                        _stmt_stack[-1].append(value_685)
                                                                        value_686 = _Cell(value_685)
                                                                        _stmt_stack[-1].append(value_686)
                                                                        value_687 = _roots.keep(_Vector([value_686], 1))
                                                                        local_t2p_l1776_f2ca7f733e_687 = _roots.bind(_Cell(value_687))
                                                                    value_689 = _roots.keep(local_t2p_l1776_f2ca7f733e_687)
                                                                    value_690 = value_689
                                                                value_691 = _Cell(value_690)
                                                                _stmt_stack[-1].append(value_691)
                                                                value_692 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_675, value_691)
                                                                _stmt_stack[-1].append(value_692)
                                                                raise _Thrown("_exception_1aae260824799b", value_692, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_693 = local_t2p_l1775_97ccce7152_655
                                                        value_694 = _Cell(value_693)
                                                        _stmt_stack[-1].append(value_694)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_695 = local_t2p_l1737_c8d83a8490_9.get()
                                                                _stmt_stack[-1].append(value_695)
                                                                value_696 = _Cell(value_695)
                                                                _stmt_stack[-1].append(value_696)
                                                                value_697 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_696)
                                                                _stmt_stack[-1].append(value_697)
                                                                value_698 = _Cell(value_697)
                                                                _stmt_stack[-1].append(value_698)
                                                                value_699 = _Cell("entries")
                                                                _stmt_stack[-1].append(value_699)
                                                                value_700 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_698, value_699)
                                                                _stmt_stack[-1].append(value_700)
                                                                local_t2p_l1777_47f7a2cd25_700 = value_700
                                                                _roots.scopes[-1].append(local_t2p_l1777_47f7a2cd25_700)
                                                            with _roots.heap.statement_context:
                                                                value_702 = local_t2p_l1777_47f7a2cd25_700
                                                                value_703 = _Cell(value_702)
                                                                _stmt_stack[-1].append(value_703)
                                                                value_704 = "find"
                                                                value_705 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_704,))
                                                                _stmt_stack[-1].append(value_705)
                                                                value_706 = _Cell(value_705)
                                                                _stmt_stack[-1].append(value_706)
                                                                value_707 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_703, value_706)
                                                                _stmt_stack[-1].append(value_707)
                                                                local_t2p_l1778_85a84d4ab1_707 = value_707
                                                                _roots.scopes[-1].append(local_t2p_l1778_85a84d4ab1_707)
                                                            with _roots.heap.statement_context:
                                                                value_709 = local_t2p_l1777_47f7a2cd25_700
                                                                value_710 = _Cell(value_709)
                                                                _stmt_stack[-1].append(value_710)
                                                                value_711 = local_t2p_l1778_85a84d4ab1_707
                                                                value_712 = _Cell(value_711)
                                                                _stmt_stack[-1].append(value_712)
                                                                value_713 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_710, value_712)
                                                                _stmt_stack[-1].append(value_713)
                                                                local_t2p_l1779_f7c40e9cf6_713 = value_713
                                                                _roots.scopes[-1].append(local_t2p_l1779_f7c40e9cf6_713)
                                                            value_715 = local_t2p_l1779_f7c40e9cf6_713
                                                            value_716 = _Cell(value_715)
                                                            _stmt_stack[-1].append(value_716)
                                                            value_717 = local_t2p_l1777_47f7a2cd25_700
                                                            value_718 = _Cell(value_717)
                                                            _stmt_stack[-1].append(value_718)
                                                            value_719 = local_t2p_l1778_85a84d4ab1_707
                                                            value_720 = _Cell(value_719)
                                                            _stmt_stack[-1].append(value_720)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_721 = _Cell("")
                                                                    _stmt_stack[-1].append(value_721)
                                                                    value_722 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_722)
                                                                    value_723 = _Cell("e=>e.options.id===options.id&&e.options.key===options.key&&(e.options.priority??0)===priority")
                                                                    _stmt_stack[-1].append(value_723)
                                                                    value_724 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_724)
                                                                    value_725 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_725)
                                                                    value_726 = local_t2p_l1731_c24e0893ea_0.get()
                                                                    _stmt_stack[-1].append(value_726)
                                                                    value_727 = _Cell(value_726)
                                                                    _stmt_stack[-1].append(value_727)
                                                                    value_728 = local_t2p_l1735_548abfbf50_4.get()
                                                                    _stmt_stack[-1].append(value_728)
                                                                    value_729 = _Cell(value_728)
                                                                    _stmt_stack[-1].append(value_729)
                                                                    value_730 = local_t2p_l1739_18e2cbe73b_17.get()
                                                                    _stmt_stack[-1].append(value_730)
                                                                    value_731 = _Cell(value_730)
                                                                    _stmt_stack[-1].append(value_731)
                                                                    def value_732(capture0, capture1, capture2):
                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                            return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_11741____9c960153ca(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                        def clone():
                                                                            value_733 = capture0.get()
                                                                            value_734 = _Cell(value_733)
                                                                            value_735 = capture1.get()
                                                                            value_736 = _storage._copy_1aae260824799b(value_735, True)
                                                                            value_737 = _Cell(value_736)
                                                                            value_738 = capture2.get()
                                                                            value_739 = _Cell(value_738)
                                                                            return value_732(value_734, value_737, value_739)
                                                                        return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_11741____9c960153ca, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_11741____9c960153ca), (state, capture0, capture1, capture2,))
                                                                    value_740 = _roots.keep(value_732(value_727, value_729, value_731))
                                                                    value_741 = _Cell(value_740)
                                                                    _stmt_stack[-1].append(value_741)
                                                                    value_742 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_721, value_722, value_723, value_724, value_725, value_741)
                                                                    _stmt_stack[-1].append(value_742)
                                                                    value_743 = _Cell(value_742)
                                                                    _stmt_stack[-1].append(value_743)
                                                                    value_744 = _roots.keep(_Vector([value_743], 1))
                                                                    local_t2p_l1780_ea4bdc3f08_744 = _roots.bind(_Cell(value_744))
                                                                value_746 = _roots.keep(local_t2p_l1780_ea4bdc3f08_744)
                                                                value_747 = value_746
                                                            value_748 = _Cell(value_747)
                                                            _stmt_stack[-1].append(value_748)
                                                            value_749 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_716, value_718, value_720, value_748)
                                                            _stmt_stack[-1].append(value_749)
                                                            value_750 = value_749
                                                        value_751 = _Cell(value_750)
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_694, value_751)
                                                    with _roots.heap.statement_context:
                                                        value_753 = local_t2p_l1775_97ccce7152_655
                                                        value_754 = _Cell(value_753)
                                                        _stmt_stack[-1].append(value_754)
                                                        value_755 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_754)
                                                        _stmt_stack[-1].append(value_755)
                                                        value_756 = _Cell(value_755)
                                                        _stmt_stack[-1].append(value_756)
                                                        value_757 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_756)
                                                        if value_757:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_758 = _Cell("cell")
                                                                    _stmt_stack[-1].append(value_758)
                                                                    value_759 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_759)
                                                                    value_760 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_758, value_759)
                                                                    _stmt_stack[-1].append(value_760)
                                                                    local_t2p_l1781_1b4cc8ff69_760 = value_760
                                                                    _roots.scopes[-1].append(local_t2p_l1781_1b4cc8ff69_760)
                                                                with _roots.heap.statement_context:
                                                                    value_762 = local_t2p_l1781_1b4cc8ff69_760
                                                                    value_763 = _Cell(value_762)
                                                                    _stmt_stack[-1].append(value_763)
                                                                    value_764 = local_t2p_l1735_548abfbf50_4.get()
                                                                    _stmt_stack[-1].append(value_764)
                                                                    value_765 = _Cell(value_764)
                                                                    _stmt_stack[-1].append(value_765)
                                                                    value_766 = _Cell("key")
                                                                    _stmt_stack[-1].append(value_766)
                                                                    value_767 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_765, value_766)
                                                                    _stmt_stack[-1].append(value_767)
                                                                    value_768 = _Cell(value_767)
                                                                    _stmt_stack[-1].append(value_768)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_769 = 0.0
                                                                            value_770 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_769,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_771 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_771)
                                                                        value_772 = value_771
                                                                    value_773 = _Cell(value_772)
                                                                    _stmt_stack[-1].append(value_773)
                                                                    value_774 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_768, value_773)
                                                                    value_775 = value_774
                                                                    value_776 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_775,))
                                                                    _stmt_stack[-1].append(value_776)
                                                                    value_777 = _Cell(value_776)
                                                                    _stmt_stack[-1].append(value_777)
                                                                    value_778 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_777)
                                                                    if value_778:
                                                                        value_780 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_780)
                                                                        value_781 = _Cell(value_780)
                                                                        _stmt_stack[-1].append(value_781)
                                                                        value_782 = _Cell("id")
                                                                        _stmt_stack[-1].append(value_782)
                                                                        value_783 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_781, value_782)
                                                                        _stmt_stack[-1].append(value_783)
                                                                        value_784 = _Cell(value_783)
                                                                        _stmt_stack[-1].append(value_784)
                                                                        value_785 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_784)
                                                                        value_786 = value_785 + "\""
                                                                        value_787 = "id \"" + value_786
                                                                        value_788 = value_787
                                                                        value_789 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_788,))
                                                                        _stmt_stack[-1].append(value_789)
                                                                        value_779 = value_789
                                                                    else:
                                                                        value_790 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_790)
                                                                        value_791 = _Cell(value_790)
                                                                        _stmt_stack[-1].append(value_791)
                                                                        value_792 = _Cell("id")
                                                                        _stmt_stack[-1].append(value_792)
                                                                        value_793 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_791, value_792)
                                                                        _stmt_stack[-1].append(value_793)
                                                                        value_794 = _Cell(value_793)
                                                                        _stmt_stack[-1].append(value_794)
                                                                        value_795 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_794)
                                                                        value_796 = "id \"" + value_795
                                                                        value_797 = local_t2p_l1735_548abfbf50_4.get()
                                                                        _stmt_stack[-1].append(value_797)
                                                                        value_798 = _Cell(value_797)
                                                                        _stmt_stack[-1].append(value_798)
                                                                        value_799 = _Cell("key")
                                                                        _stmt_stack[-1].append(value_799)
                                                                        value_800 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_798, value_799)
                                                                        _stmt_stack[-1].append(value_800)
                                                                        value_801 = _Cell(value_800)
                                                                        _stmt_stack[-1].append(value_801)
                                                                        value_802 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_801)
                                                                        value_803 = value_802 + "\""
                                                                        value_804 = "\" for key \"" + value_803
                                                                        value_805 = value_796 + value_804
                                                                        value_806 = value_805
                                                                        value_807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_806,))
                                                                        _stmt_stack[-1].append(value_807)
                                                                        value_779 = value_807
                                                                    value_808 = _Cell(value_779)
                                                                    _stmt_stack[-1].append(value_808)
                                                                    value_809 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_763, value_808)
                                                                with _roots.heap.statement_context:
                                                                    value_810 = _Cell("Error")
                                                                    _stmt_stack[-1].append(value_810)
                                                                    value_811 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_811)
                                                                    value_812 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_810, value_811)
                                                                    _stmt_stack[-1].append(value_812)
                                                                    value_813 = _Cell(value_812)
                                                                    _stmt_stack[-1].append(value_813)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_814 = local_t2p_l1735_548abfbf50_4.get()
                                                                            _stmt_stack[-1].append(value_814)
                                                                            value_815 = _Cell(value_814)
                                                                            _stmt_stack[-1].append(value_815)
                                                                            value_816 = _Cell("name")
                                                                            _stmt_stack[-1].append(value_816)
                                                                            value_817 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_815, value_816)
                                                                            _stmt_stack[-1].append(value_817)
                                                                            value_818 = _Cell(value_817)
                                                                            _stmt_stack[-1].append(value_818)
                                                                            value_819 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_818)
                                                                            value_820 = value_819 + "\" already has an entry with "
                                                                            value_821 = "hoc slot \"" + value_820
                                                                            value_822 = local_t2p_l1781_1b4cc8ff69_760
                                                                            value_823 = _Cell(value_822)
                                                                            _stmt_stack[-1].append(value_823)
                                                                            value_824 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_823)
                                                                            _stmt_stack[-1].append(value_824)
                                                                            value_825 = _Cell(value_824)
                                                                            _stmt_stack[-1].append(value_825)
                                                                            value_826 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_825)
                                                                            value_827 = value_826 + " "
                                                                            value_828 = local_t2p_l1740_c799d710c8_21.get()
                                                                            _stmt_stack[-1].append(value_828)
                                                                            value_829 = _Cell(value_828)
                                                                            _stmt_stack[-1].append(value_829)
                                                                            value_830 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_829)
                                                                            _stmt_stack[-1].append(value_830)
                                                                            value_831 = _Cell(value_830)
                                                                            _stmt_stack[-1].append(value_831)
                                                                            value_832 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                            _stmt_stack[-1].append(value_832)
                                                                            value_833 = _Cell(value_832)
                                                                            _stmt_stack[-1].append(value_833)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_834 = local_t2p_l1775_97ccce7152_655
                                                                                    value_835 = _Cell(value_834)
                                                                                    _stmt_stack[-1].append(value_835)
                                                                                    value_836 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_835)
                                                                                    _stmt_stack[-1].append(value_836)
                                                                                    value_837 = _Cell(value_836)
                                                                                    _stmt_stack[-1].append(value_837)
                                                                                    value_838 = _roots.keep(_Vector([value_837], 1))
                                                                                    local_t2p_l1782_c3dc9bbc4e_838 = _roots.bind(_Cell(value_838))
                                                                                value_840 = _roots.keep(local_t2p_l1782_c3dc9bbc4e_838)
                                                                                value_841 = value_840
                                                                            value_842 = _Cell(value_841)
                                                                            _stmt_stack[-1].append(value_842)
                                                                            value_843 = _Cell("occupantHint")
                                                                            _stmt_stack[-1].append(value_843)
                                                                            value_844 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_844)
                                                                            value_845 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_831, value_833, value_842, value_843, value_844)
                                                                            _stmt_stack[-1].append(value_845)
                                                                            value_846 = _Cell(value_845)
                                                                            _stmt_stack[-1].append(value_846)
                                                                            value_847 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_846)
                                                                            value_848 = value_847 + ""
                                                                            value_849 = value_827 + value_848
                                                                            value_850 = value_821 + value_849
                                                                            value_851 = value_850
                                                                            value_852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_851,))
                                                                            _stmt_stack[-1].append(value_852)
                                                                            value_853 = _Cell(value_852)
                                                                            _stmt_stack[-1].append(value_853)
                                                                            value_854 = _roots.keep(_Vector([value_853], 1))
                                                                            local_t2p_l1783_c846255eaf_854 = _roots.bind(_Cell(value_854))
                                                                        value_856 = _roots.keep(local_t2p_l1783_c846255eaf_854)
                                                                        value_857 = value_856
                                                                    value_858 = _Cell(value_857)
                                                                    _stmt_stack[-1].append(value_858)
                                                                    value_859 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_813, value_858)
                                                                    _stmt_stack[-1].append(value_859)
                                                                    raise _Thrown("_exception_1aae260824799b", value_859, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_860 = unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_10706____8aca539e24._empty_0
                                                        _stmt_stack[-1].append(value_860)
                                                        raise _Thrown("_exception_b1f5570d8dbb16", value_860, True)
                                        value_652()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_861 = local_t2p_l1751_5e65aafe8c_175
                                    value_862 = value_861 <= 4
                                    if value_862:
                                        def value_863():
                                            nonlocal local_t2p_l1751_5e65aafe8c_175
                                            with _roots.heap.statement_context:
                                                value_864 = local_t2p_l1735_548abfbf50_4.get()
                                                _stmt_stack[-1].append(value_864)
                                                value_865 = _Cell(value_864)
                                                _stmt_stack[-1].append(value_865)
                                                value_866 = _Cell("select")
                                                _stmt_stack[-1].append(value_866)
                                                value_867 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_865, value_866)
                                                _stmt_stack[-1].append(value_867)
                                                value_868 = _Cell(value_867)
                                                _stmt_stack[-1].append(value_868)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_869 = 0.0
                                                        value_870 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_869,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_871 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_871)
                                                    value_872 = value_871
                                                value_873 = _Cell(value_872)
                                                _stmt_stack[-1].append(value_873)
                                                value_874 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_868, value_873)
                                                value_875 = value_874
                                                value_876 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_875,))
                                                _stmt_stack[-1].append(value_876)
                                                value_877 = _Cell(value_876)
                                                _stmt_stack[-1].append(value_877)
                                                value_878 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_877)
                                                if value_878:
                                                    with _roots.heap.statement_context:
                                                        value_879 = _Cell("Error")
                                                        _stmt_stack[-1].append(value_879)
                                                        value_880 = _Cell(True)
                                                        _stmt_stack[-1].append(value_880)
                                                        value_881 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_879, value_880)
                                                        _stmt_stack[-1].append(value_881)
                                                        value_882 = _Cell(value_881)
                                                        _stmt_stack[-1].append(value_882)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_883 = local_t2p_l1735_548abfbf50_4.get()
                                                                _stmt_stack[-1].append(value_883)
                                                                value_884 = _Cell(value_883)
                                                                _stmt_stack[-1].append(value_884)
                                                                value_885 = _Cell("name")
                                                                _stmt_stack[-1].append(value_885)
                                                                value_886 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_884, value_885)
                                                                _stmt_stack[-1].append(value_886)
                                                                value_887 = _Cell(value_886)
                                                                _stmt_stack[-1].append(value_887)
                                                                value_888 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_887)
                                                                value_889 = value_888 + "\" requires options.select"
                                                                value_890 = "chain slot \"" + value_889
                                                                value_891 = value_890
                                                                value_892 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_891,))
                                                                _stmt_stack[-1].append(value_892)
                                                                value_893 = _Cell(value_892)
                                                                _stmt_stack[-1].append(value_893)
                                                                value_894 = _roots.keep(_Vector([value_893], 1))
                                                                local_t2p_l1784_efa9f9f464_894 = _roots.bind(_Cell(value_894))
                                                            value_896 = _roots.keep(local_t2p_l1784_efa9f9f464_894)
                                                            value_897 = value_896
                                                        value_898 = _Cell(value_897)
                                                        _stmt_stack[-1].append(value_898)
                                                        value_899 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_882, value_898)
                                                        _stmt_stack[-1].append(value_899)
                                                        raise _Thrown("_exception_1aae260824799b", value_899, True)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_900 = unit_7c31b37bd0b6.Type_resource_0_mjs_t2p_switch_break_10706____8aca539e24._empty_0
                                                _stmt_stack[-1].append(value_900)
                                                raise _Thrown("_exception_b1f5570d8dbb16", value_900, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_863()
                                    else:
                                        pass
                            except _Thrown as value_178:
                                if value_178.type_key == "_exception_b1f5570d8dbb16":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1785_f7aec42a27_900 = _roots.bind(_Cell(value_178.value))
                                else:
                                    raise
                        except BaseException as value_178:
                            value_177 = value_178
                        if not isinstance(value_177, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_177):
                                    pass
                            except BaseException as value_178:
                                value_177 = value_178
                        if value_177 is not None:
                            raise value_177
            with _roots.heap.statement_context:
                value_902 = local_t2p_l1735_548abfbf50_4.get()
                _stmt_stack[-1].append(value_902)
                value_903 = _Cell(value_902)
                _stmt_stack[-1].append(value_903)
                value_904 = _Cell("children")
                _stmt_stack[-1].append(value_904)
                value_905 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_903, value_904)
                _stmt_stack[-1].append(value_905)
                value_906 = _Cell(value_905)
                _stmt_stack[-1].append(value_906)
                value_907 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_906)
                if value_907:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_908 = _Cell("Object")
                                        _stmt_stack[-1].append(value_908)
                                        value_909 = _Cell(True)
                                        _stmt_stack[-1].append(value_909)
                                        value_910 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_908, value_909)
                                        _stmt_stack[-1].append(value_910)
                                        local_t2p_l1786_18075c2c29_910 = value_910
                                        _roots.scopes[-1].append(local_t2p_l1786_18075c2c29_910)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_912 = local_t2p_l1786_18075c2c29_910
                                        value_913 = _Cell(value_912)
                                        _stmt_stack[-1].append(value_913)
                                        value_914 = "keys"
                                        value_915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_914,))
                                        _stmt_stack[-1].append(value_915)
                                        value_916 = _Cell(value_915)
                                        _stmt_stack[-1].append(value_916)
                                        value_917 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_913, value_916)
                                        _stmt_stack[-1].append(value_917)
                                        local_t2p_l1787_4c4167fdca_917 = value_917
                                        _roots.scopes[-1].append(local_t2p_l1787_4c4167fdca_917)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_919 = local_t2p_l1786_18075c2c29_910
                                        value_920 = _Cell(value_919)
                                        _stmt_stack[-1].append(value_920)
                                        value_921 = local_t2p_l1787_4c4167fdca_917
                                        value_922 = _Cell(value_921)
                                        _stmt_stack[-1].append(value_922)
                                        value_923 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_920, value_922)
                                        _stmt_stack[-1].append(value_923)
                                        local_t2p_l1788_4e6c2848ab_923 = value_923
                                        _roots.scopes[-1].append(local_t2p_l1788_4e6c2848ab_923)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_925 = local_t2p_l1788_4e6c2848ab_923
                                    value_926 = _Cell(value_925)
                                    _stmt_stack[-1].append(value_926)
                                    value_927 = local_t2p_l1786_18075c2c29_910
                                    value_928 = _Cell(value_927)
                                    _stmt_stack[-1].append(value_928)
                                    value_929 = local_t2p_l1787_4c4167fdca_917
                                    value_930 = _Cell(value_929)
                                    _stmt_stack[-1].append(value_930)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_931 = local_t2p_l1735_548abfbf50_4.get()
                                            _stmt_stack[-1].append(value_931)
                                            value_932 = _Cell(value_931)
                                            _stmt_stack[-1].append(value_932)
                                            value_933 = _Cell("children")
                                            _stmt_stack[-1].append(value_933)
                                            value_934 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_932, value_933)
                                            _stmt_stack[-1].append(value_934)
                                            value_935 = _Cell(value_934)
                                            _stmt_stack[-1].append(value_935)
                                            value_936 = _roots.keep(_Vector([value_935], 1))
                                            local_t2p_l1789_cf36b144ac_936 = _roots.bind(_Cell(value_936))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_938 = _roots.keep(local_t2p_l1789_cf36b144ac_936)
                                        value_939 = value_938
                                    value_940 = _Cell(value_939)
                                    _stmt_stack[-1].append(value_940)
                                    value_941 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_926, value_928, value_930, value_940)
                                    _stmt_stack[-1].append(value_941)
                                    value_942 = value_941
                                value_943 = _Cell(value_942)
                                _stmt_stack[-1].append(value_943)
                                value_944 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_943)
                                _stmt_stack[-1].append(value_944)
                                local_t2p_l1790_450274f35e_944 = _roots.bind(_Cell(value_944))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_946 = local_t2p_l1790_450274f35e_944.get()
                                _stmt_stack[-1].append(value_946)
                                value_947 = _Cell(value_946)
                                _stmt_stack[-1].append(value_947)
                                value_948 = _Cell(0.0)
                                _stmt_stack[-1].append(value_948)
                                value_949 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_947, value_948)
                                local_t2p_l1791_50f7ecbecc_949 = value_949
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_951 = None
                                try:
                                    try:
                                        def value_953():
                                            nonlocal local_t2p_l1791_50f7ecbecc_949
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_954 = local_t2p_l1791_50f7ecbecc_949
                                                        value_955 = value_954 >= 0.0
                                                        value_956 = value_955
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_956:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_957 = local_t2p_l1790_450274f35e_944.get()
                                                                _stmt_stack[-1].append(value_957)
                                                                value_958 = _Cell(value_957)
                                                                _stmt_stack[-1].append(value_958)
                                                                value_959 = local_t2p_l1791_50f7ecbecc_949
                                                                value_960 = _Cell(value_959)
                                                                _stmt_stack[-1].append(value_960)
                                                                value_961 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_958, value_960)
                                                                _stmt_stack[-1].append(value_961)
                                                                value_962 = _Cell(value_961)
                                                                _stmt_stack[-1].append(value_962)
                                                                value_963 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_962)
                                                                local_t2p_l1792_aca0c38372_963 = value_963
                                                            with _roots.heap.statement_context:
                                                                value_965 = _Cell("childRec")
                                                                _stmt_stack[-1].append(value_965)
                                                                value_966 = _Cell(False)
                                                                _stmt_stack[-1].append(value_966)
                                                                value_967 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_965, value_966)
                                                                _stmt_stack[-1].append(value_967)
                                                                local_t2p_l1793_b2f3ee854f_967 = value_967
                                                                _roots.scopes[-1].append(local_t2p_l1793_b2f3ee854f_967)
                                                            with _roots.heap.statement_context:
                                                                value_969 = local_t2p_l1793_b2f3ee854f_967
                                                                value_970 = _Cell(value_969)
                                                                _stmt_stack[-1].append(value_970)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_971 = local_t2p_l1734_7752b93034_3.get()
                                                                        _stmt_stack[-1].append(value_971)
                                                                        value_972 = _Cell(value_971)
                                                                        _stmt_stack[-1].append(value_972)
                                                                        value_973 = _Cell("records")
                                                                        _stmt_stack[-1].append(value_973)
                                                                        value_974 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_972, value_973)
                                                                        _stmt_stack[-1].append(value_974)
                                                                        local_t2p_l1794_f965f68674_974 = value_974
                                                                        _roots.scopes[-1].append(local_t2p_l1794_f965f68674_974)
                                                                    with _roots.heap.statement_context:
                                                                        value_976 = local_t2p_l1794_f965f68674_974
                                                                        value_977 = _Cell(value_976)
                                                                        _stmt_stack[-1].append(value_977)
                                                                        value_978 = "get"
                                                                        value_979 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_978,))
                                                                        _stmt_stack[-1].append(value_979)
                                                                        value_980 = _Cell(value_979)
                                                                        _stmt_stack[-1].append(value_980)
                                                                        value_981 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_977, value_980)
                                                                        _stmt_stack[-1].append(value_981)
                                                                        local_t2p_l1795_d9fa071600_981 = value_981
                                                                        _roots.scopes[-1].append(local_t2p_l1795_d9fa071600_981)
                                                                    with _roots.heap.statement_context:
                                                                        value_983 = local_t2p_l1794_f965f68674_974
                                                                        value_984 = _Cell(value_983)
                                                                        _stmt_stack[-1].append(value_984)
                                                                        value_985 = local_t2p_l1795_d9fa071600_981
                                                                        value_986 = _Cell(value_985)
                                                                        _stmt_stack[-1].append(value_986)
                                                                        value_987 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_984, value_986)
                                                                        _stmt_stack[-1].append(value_987)
                                                                        local_t2p_l1796_098da13589_987 = value_987
                                                                        _roots.scopes[-1].append(local_t2p_l1796_098da13589_987)
                                                                    value_989 = local_t2p_l1796_098da13589_987
                                                                    value_990 = _Cell(value_989)
                                                                    _stmt_stack[-1].append(value_990)
                                                                    value_991 = local_t2p_l1794_f965f68674_974
                                                                    value_992 = _Cell(value_991)
                                                                    _stmt_stack[-1].append(value_992)
                                                                    value_993 = local_t2p_l1795_d9fa071600_981
                                                                    value_994 = _Cell(value_993)
                                                                    _stmt_stack[-1].append(value_994)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_995 = local_t2p_l1792_aca0c38372_963
                                                                            value_996 = value_995
                                                                            value_997 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_996,))
                                                                            value_998 = _Cell(value_997)
                                                                            value_999 = _Vector([value_998], 1)
                                                                            local_t2p_l1797_583abe6cce_999 = _roots.bind(_Cell(value_999))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_1001 = _roots.keep(local_t2p_l1797_583abe6cce_999)
                                                                        value_1002 = value_1001
                                                                    value_1003 = _Cell(value_1002)
                                                                    _stmt_stack[-1].append(value_1003)
                                                                    value_1004 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_990, value_992, value_994, value_1003)
                                                                    _stmt_stack[-1].append(value_1004)
                                                                    value_1005 = value_1004
                                                                value_1006 = _Cell(value_1005)
                                                                _stmt_stack[-1].append(value_1006)
                                                                value_1007 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_970, value_1006)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1008 = local_t2p_l1793_b2f3ee854f_967
                                                                        value_1009 = _Cell(value_1008)
                                                                        _stmt_stack[-1].append(value_1009)
                                                                        value_1010 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1009)
                                                                        _stmt_stack[-1].append(value_1010)
                                                                        local_t2p_l1798_f92d3c0738_1010 = value_1010
                                                                        _roots.scopes[-1].append(local_t2p_l1798_f92d3c0738_1010)
                                                                    value_1012 = local_t2p_l1798_f92d3c0738_1010
                                                                    value_1013 = value_1012.tag
                                                                    value_1014 = value_1013 == 0
                                                                    value_1015 = value_1014
                                                                    if not value_1014:
                                                                        value_1016 = local_t2p_l1798_f92d3c0738_1010
                                                                        value_1017 = value_1016.tag
                                                                        value_1018 = value_1017 == 1
                                                                        value_1015 = value_1018
                                                                    if value_1015:
                                                                        value_1020 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_1020)
                                                                        value_1019 = value_1020
                                                                    else:
                                                                        value_1021 = local_t2p_l1798_f92d3c0738_1010
                                                                        value_1022 = _Cell(value_1021)
                                                                        _stmt_stack[-1].append(value_1022)
                                                                        value_1023 = _Cell("spec")
                                                                        _stmt_stack[-1].append(value_1023)
                                                                        value_1024 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1022, value_1023)
                                                                        _stmt_stack[-1].append(value_1024)
                                                                        value_1019 = value_1024
                                                                    value_1025 = _roots.keep(value_1019)
                                                                value_1026 = _Cell(value_1025)
                                                                _stmt_stack[-1].append(value_1026)
                                                                value_1027 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1026)
                                                                if value_1027:
                                                                    with _roots.heap.statement_context:
                                                                        value_1028 = _Cell("Error")
                                                                        _stmt_stack[-1].append(value_1028)
                                                                        value_1029 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1029)
                                                                        value_1030 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1028, value_1029)
                                                                        _stmt_stack[-1].append(value_1030)
                                                                        value_1031 = _Cell(value_1030)
                                                                        _stmt_stack[-1].append(value_1031)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1032 = local_t2p_l1792_aca0c38372_963
                                                                                value_1033 = "slot \"" + value_1032
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1034 = local_t2p_l1793_b2f3ee854f_967
                                                                                        value_1035 = _Cell(value_1034)
                                                                                        _stmt_stack[-1].append(value_1035)
                                                                                        value_1036 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1035)
                                                                                        _stmt_stack[-1].append(value_1036)
                                                                                        value_1037 = _Cell(value_1036)
                                                                                        _stmt_stack[-1].append(value_1037)
                                                                                        value_1038 = _Cell("declaredBy")
                                                                                        _stmt_stack[-1].append(value_1038)
                                                                                        value_1039 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1037, value_1038)
                                                                                        _stmt_stack[-1].append(value_1039)
                                                                                        local_t2p_l1799_9a9d270da1_1039 = value_1039
                                                                                        _roots.scopes[-1].append(local_t2p_l1799_9a9d270da1_1039)
                                                                                    value_1041 = local_t2p_l1799_9a9d270da1_1039
                                                                                    value_1042 = value_1041.tag
                                                                                    value_1043 = value_1042 == 0
                                                                                    value_1044 = value_1043
                                                                                    if not value_1043:
                                                                                        value_1045 = local_t2p_l1799_9a9d270da1_1039
                                                                                        value_1046 = value_1045.tag
                                                                                        value_1047 = value_1046 == 1
                                                                                        value_1044 = value_1047
                                                                                    if value_1044:
                                                                                        value_1049 = "an unknown entry"
                                                                                        value_1050 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1049,))
                                                                                        _stmt_stack[-1].append(value_1050)
                                                                                        value_1048 = value_1050
                                                                                    else:
                                                                                        value_1051 = local_t2p_l1799_9a9d270da1_1039
                                                                                        value_1048 = value_1051
                                                                                    value_1052 = _roots.keep(value_1048)
                                                                                value_1053 = _Cell(value_1052)
                                                                                _stmt_stack[-1].append(value_1053)
                                                                                value_1054 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_1053)
                                                                                value_1055 = value_1054 + ")"
                                                                                value_1056 = "\" is already declared (by " + value_1055
                                                                                value_1057 = value_1033 + value_1056
                                                                                value_1058 = value_1057
                                                                                value_1059 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1058,))
                                                                                _stmt_stack[-1].append(value_1059)
                                                                                value_1060 = _Cell(value_1059)
                                                                                _stmt_stack[-1].append(value_1060)
                                                                                value_1061 = _roots.keep(_Vector([value_1060], 1))
                                                                                local_t2p_l1800_9f6d11f8b0_1061 = _roots.bind(_Cell(value_1061))
                                                                            value_1063 = _roots.keep(local_t2p_l1800_9f6d11f8b0_1061)
                                                                            value_1064 = value_1063
                                                                        value_1065 = _Cell(value_1064)
                                                                        _stmt_stack[-1].append(value_1065)
                                                                        value_1066 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_1031, value_1065)
                                                                        _stmt_stack[-1].append(value_1066)
                                                                        raise _Thrown("_exception_1aae260824799b", value_1066, True)
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_1067 = local_t2p_l1790_450274f35e_944.get()
                                                            _stmt_stack[-1].append(value_1067)
                                                            value_1068 = _Cell(value_1067)
                                                            _stmt_stack[-1].append(value_1068)
                                                            value_1069 = local_t2p_l1791_50f7ecbecc_949
                                                            value_1070 = value_1069 + 1.0
                                                            value_1071 = _Cell(value_1070)
                                                            _stmt_stack[-1].append(value_1071)
                                                            value_1072 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_1068, value_1071)
                                                            local_t2p_l1791_50f7ecbecc_949 = value_1072
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_953()
                                    except _Thrown as value_952:
                                        if value_952.type_key == "_exception_1aae260824799b":
                                            with _roots.heap.scope_context:
                                                local_t2p_l1801_9eb8df6596_1072 = _roots.bind(_Cell(value_952.value))
                                                with _roots.heap.statement_context:
                                                    value_1074 = None
                                                    try:
                                                        try:
                                                            def value_1076():
                                                                nonlocal local_t2p_l1791_50f7ecbecc_949
                                                                with _roots.heap.statement_context:
                                                                    value_1077 = local_t2p_l1790_450274f35e_944.get()
                                                                    _stmt_stack[-1].append(value_1077)
                                                                    value_1078 = _Cell(value_1077)
                                                                    _stmt_stack[-1].append(value_1078)
                                                                    value_1079 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_1078)
                                                            value_1076()
                                                        except _Thrown as value_1075:
                                                            if value_1075.type_key == "_exception_1aae260824799b":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l1802_17c11b5b6a_1079 = _roots.bind(_Cell(value_1075.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_1075:
                                                        value_1074 = value_1075
                                                    if not isinstance(value_1074, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_1074):
                                                                pass
                                                        except BaseException as value_1075:
                                                            value_1074 = value_1075
                                                    if value_1074 is not None:
                                                        raise value_1074
                                                _stmt_stack.append([])
                                                try:
                                                    value_1081 = local_t2p_l1801_9eb8df6596_1072.get()
                                                    _stmt_stack[-1].append(value_1081)
                                                    raise _Thrown("_exception_1aae260824799b", value_1081, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_952:
                                    value_951 = value_952
                                if not isinstance(value_951, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_951):
                                            def value_1082():
                                                nonlocal local_t2p_l1791_50f7ecbecc_949
                                                _stmt_stack.append([])
                                                try:
                                                    value_1083 = local_t2p_l1790_450274f35e_944.get()
                                                    _stmt_stack[-1].append(value_1083)
                                                    value_1084 = _Cell(value_1083)
                                                    _stmt_stack[-1].append(value_1084)
                                                    value_1085 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_1084)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1082()
                                    except BaseException as value_952:
                                        value_951 = value_952
                                if value_951 is not None:
                                    raise value_951
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1086 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1086)
                        value_1087 = _Cell(value_1086)
                        _stmt_stack[-1].append(value_1087)
                        value_1088 = _Cell("store")
                        _stmt_stack[-1].append(value_1088)
                        value_1089 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1087, value_1088)
                        _stmt_stack[-1].append(value_1089)
                        value_1090 = _Cell(value_1089)
                        _stmt_stack[-1].append(value_1090)
                        with _roots.heap.scope_context:
                            try:
                                value_1091 = 0.0
                                value_1092 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1091,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1093 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_1093)
                            value_1094 = value_1093
                        value_1095 = _Cell(value_1094)
                        _stmt_stack[-1].append(value_1095)
                        value_1096 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1090, value_1095)
                        value_1097 = not (value_1096)
                        value_1098 = value_1097
                        value_1099 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1098,))
                        _stmt_stack[-1].append(value_1099)
                        local_t2p_l1803_f4c2f3757b_1099 = value_1099
                        _roots.scopes[-1].append(local_t2p_l1803_f4c2f3757b_1099)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1101 = local_t2p_l1803_f4c2f3757b_1099
                    value_1102 = _Cell(value_1101)
                    _stmt_stack[-1].append(value_1102)
                    value_1103 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1102)
                    if value_1103:
                        value_1105 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1105)
                        value_1106 = _Cell(value_1105)
                        _stmt_stack[-1].append(value_1106)
                        value_1107 = _Cell("store")
                        _stmt_stack[-1].append(value_1107)
                        value_1108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1106, value_1107)
                        _stmt_stack[-1].append(value_1108)
                        value_1109 = _Cell(value_1108)
                        _stmt_stack[-1].append(value_1109)
                        value_1110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_1109)
                        value_1111 = value_1110
                        value_1112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1111,))
                        _stmt_stack[-1].append(value_1112)
                        value_1113 = _Cell(value_1112)
                        _stmt_stack[-1].append(value_1113)
                        value_1114 = "function"
                        value_1115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1114,))
                        _stmt_stack[-1].append(value_1115)
                        value_1116 = _Cell(value_1115)
                        _stmt_stack[-1].append(value_1116)
                        value_1117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1113, value_1116)
                        value_1118 = not (value_1117)
                        value_1119 = value_1118
                        value_1120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1119,))
                        _stmt_stack[-1].append(value_1120)
                        value_1104 = value_1120
                    else:
                        value_1121 = local_t2p_l1803_f4c2f3757b_1099
                        value_1104 = value_1121
                    value_1122 = _roots.keep(value_1104)
                value_1123 = _Cell(value_1122)
                _stmt_stack[-1].append(value_1123)
                value_1124 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1123)
                if value_1124:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1125 = _Cell("pinned")
                            _stmt_stack[-1].append(value_1125)
                            value_1126 = _Cell(False)
                            _stmt_stack[-1].append(value_1126)
                            value_1127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1125, value_1126)
                            _stmt_stack[-1].append(value_1127)
                            local_t2p_l1804_e97a3c71a2_1127 = value_1127
                            _roots.scopes[-1].append(local_t2p_l1804_e97a3c71a2_1127)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1129 = local_t2p_l1804_e97a3c71a2_1127
                            value_1130 = _Cell(value_1129)
                            _stmt_stack[-1].append(value_1130)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1131 = local_t2p_l1734_7752b93034_3.get()
                                    _stmt_stack[-1].append(value_1131)
                                    value_1132 = _Cell(value_1131)
                                    _stmt_stack[-1].append(value_1132)
                                    value_1133 = _Cell("handleScopes")
                                    _stmt_stack[-1].append(value_1133)
                                    value_1134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1132, value_1133)
                                    _stmt_stack[-1].append(value_1134)
                                    local_t2p_l1805_e6b1443515_1134 = value_1134
                                    _roots.scopes[-1].append(local_t2p_l1805_e6b1443515_1134)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1136 = local_t2p_l1805_e6b1443515_1134
                                    value_1137 = _Cell(value_1136)
                                    _stmt_stack[-1].append(value_1137)
                                    value_1138 = "get"
                                    value_1139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1138,))
                                    _stmt_stack[-1].append(value_1139)
                                    value_1140 = _Cell(value_1139)
                                    _stmt_stack[-1].append(value_1140)
                                    value_1141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1137, value_1140)
                                    _stmt_stack[-1].append(value_1141)
                                    local_t2p_l1806_b3808705ac_1141 = value_1141
                                    _roots.scopes[-1].append(local_t2p_l1806_b3808705ac_1141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1143 = local_t2p_l1805_e6b1443515_1134
                                    value_1144 = _Cell(value_1143)
                                    _stmt_stack[-1].append(value_1144)
                                    value_1145 = local_t2p_l1806_b3808705ac_1141
                                    value_1146 = _Cell(value_1145)
                                    _stmt_stack[-1].append(value_1146)
                                    value_1147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1144, value_1146)
                                    _stmt_stack[-1].append(value_1147)
                                    local_t2p_l1807_3763327257_1147 = value_1147
                                    _roots.scopes[-1].append(local_t2p_l1807_3763327257_1147)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1149 = local_t2p_l1807_3763327257_1147
                                value_1150 = _Cell(value_1149)
                                _stmt_stack[-1].append(value_1150)
                                value_1151 = local_t2p_l1805_e6b1443515_1134
                                value_1152 = _Cell(value_1151)
                                _stmt_stack[-1].append(value_1152)
                                value_1153 = local_t2p_l1806_b3808705ac_1141
                                value_1154 = _Cell(value_1153)
                                _stmt_stack[-1].append(value_1154)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1155 = local_t2p_l1735_548abfbf50_4.get()
                                        _stmt_stack[-1].append(value_1155)
                                        value_1156 = _Cell(value_1155)
                                        _stmt_stack[-1].append(value_1156)
                                        value_1157 = _Cell("store")
                                        _stmt_stack[-1].append(value_1157)
                                        value_1158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1156, value_1157)
                                        _stmt_stack[-1].append(value_1158)
                                        value_1159 = _Cell(value_1158)
                                        _stmt_stack[-1].append(value_1159)
                                        value_1160 = _roots.keep(_Vector([value_1159], 1))
                                        local_t2p_l1808_8d3b704df6_1160 = _roots.bind(_Cell(value_1160))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1162 = _roots.keep(local_t2p_l1808_8d3b704df6_1160)
                                    value_1163 = value_1162
                                value_1164 = _Cell(value_1163)
                                _stmt_stack[-1].append(value_1164)
                                value_1165 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1150, value_1152, value_1154, value_1164)
                                _stmt_stack[-1].append(value_1165)
                                value_1166 = value_1165
                            value_1167 = _Cell(value_1166)
                            _stmt_stack[-1].append(value_1167)
                            value_1168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1130, value_1167)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_1169 = local_t2p_l1804_e97a3c71a2_1127
                                    value_1170 = _Cell(value_1169)
                                    _stmt_stack[-1].append(value_1170)
                                    value_1171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1170)
                                    _stmt_stack[-1].append(value_1171)
                                    local_t2p_l1809_c7c1522d57_1171 = value_1171
                                    _roots.scopes[-1].append(local_t2p_l1809_c7c1522d57_1171)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1173 = local_t2p_l1809_c7c1522d57_1171
                                value_1174 = _Cell(value_1173)
                                _stmt_stack[-1].append(value_1174)
                                value_1175 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1174)
                                if value_1175:
                                    value_1177 = local_t2p_l1804_e97a3c71a2_1127
                                    value_1178 = _Cell(value_1177)
                                    _stmt_stack[-1].append(value_1178)
                                    value_1179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1178)
                                    _stmt_stack[-1].append(value_1179)
                                    value_1180 = _Cell(value_1179)
                                    _stmt_stack[-1].append(value_1180)
                                    value_1181 = _Cell("scope")
                                    _stmt_stack[-1].append(value_1181)
                                    value_1182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1180, value_1181)
                                    _stmt_stack[-1].append(value_1182)
                                    value_1183 = _Cell(value_1182)
                                    _stmt_stack[-1].append(value_1183)
                                    value_1184 = local_t2p_l1738_b927b68822_13.get()
                                    _stmt_stack[-1].append(value_1184)
                                    value_1185 = _Cell(value_1184)
                                    _stmt_stack[-1].append(value_1185)
                                    value_1186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1185)
                                    _stmt_stack[-1].append(value_1186)
                                    value_1187 = _Cell(value_1186)
                                    _stmt_stack[-1].append(value_1187)
                                    value_1188 = _Cell("scope")
                                    _stmt_stack[-1].append(value_1188)
                                    value_1189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1187, value_1188)
                                    _stmt_stack[-1].append(value_1189)
                                    value_1190 = _Cell(value_1189)
                                    _stmt_stack[-1].append(value_1190)
                                    value_1191 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1183, value_1190)
                                    value_1192 = not (value_1191)
                                    value_1193 = value_1192
                                    value_1194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1193,))
                                    _stmt_stack[-1].append(value_1194)
                                    value_1176 = value_1194
                                else:
                                    value_1195 = local_t2p_l1809_c7c1522d57_1171
                                    value_1176 = value_1195
                                value_1196 = _roots.keep(value_1176)
                            value_1197 = _Cell(value_1196)
                            _stmt_stack[-1].append(value_1197)
                            value_1198 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1197)
                            if value_1198:
                                _stmt_stack.append([])
                                try:
                                    value_1199 = _Cell("Error")
                                    _stmt_stack[-1].append(value_1199)
                                    value_1200 = _Cell(True)
                                    _stmt_stack[-1].append(value_1200)
                                    value_1201 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1199, value_1200)
                                    _stmt_stack[-1].append(value_1201)
                                    value_1202 = _Cell(value_1201)
                                    _stmt_stack[-1].append(value_1202)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1203 = local_t2p_l1735_548abfbf50_4.get()
                                            _stmt_stack[-1].append(value_1203)
                                            value_1204 = _Cell(value_1203)
                                            _stmt_stack[-1].append(value_1204)
                                            value_1205 = _Cell("name")
                                            _stmt_stack[-1].append(value_1205)
                                            value_1206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1204, value_1205)
                                            _stmt_stack[-1].append(value_1206)
                                            value_1207 = _Cell(value_1206)
                                            _stmt_stack[-1].append(value_1207)
                                            value_1208 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_1207)
                                            value_1209 = value_1208 + "\" (scope \""
                                            value_1210 = "store handle mounted under \"" + value_1209
                                            value_1211 = local_t2p_l1738_b927b68822_13.get()
                                            _stmt_stack[-1].append(value_1211)
                                            value_1212 = _Cell(value_1211)
                                            _stmt_stack[-1].append(value_1212)
                                            value_1213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1212)
                                            _stmt_stack[-1].append(value_1213)
                                            value_1214 = _Cell(value_1213)
                                            _stmt_stack[-1].append(value_1214)
                                            value_1215 = _Cell("scope")
                                            _stmt_stack[-1].append(value_1215)
                                            value_1216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1214, value_1215)
                                            _stmt_stack[-1].append(value_1216)
                                            value_1217 = _Cell(value_1216)
                                            _stmt_stack[-1].append(value_1217)
                                            value_1218 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_1217)
                                            value_1219 = value_1218 + "\") is already mounted under scope \""
                                            value_1220 = local_t2p_l1804_e97a3c71a2_1127
                                            value_1221 = _Cell(value_1220)
                                            _stmt_stack[-1].append(value_1221)
                                            value_1222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1221)
                                            _stmt_stack[-1].append(value_1222)
                                            value_1223 = _Cell(value_1222)
                                            _stmt_stack[-1].append(value_1223)
                                            value_1224 = _Cell("scope")
                                            _stmt_stack[-1].append(value_1224)
                                            value_1225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1223, value_1224)
                                            _stmt_stack[-1].append(value_1225)
                                            value_1226 = _Cell(value_1225)
                                            _stmt_stack[-1].append(value_1226)
                                            value_1227 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_1226)
                                            value_1228 = value_1227 + "\" — one handle, one scope"
                                            value_1229 = value_1219 + value_1228
                                            value_1230 = value_1210 + value_1229
                                            value_1231 = value_1230
                                            value_1232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1231,))
                                            _stmt_stack[-1].append(value_1232)
                                            value_1233 = _Cell(value_1232)
                                            _stmt_stack[-1].append(value_1233)
                                            value_1234 = _roots.keep(_Vector([value_1233], 1))
                                            local_t2p_l1810_149d83d473_1234 = _roots.bind(_Cell(value_1234))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1236 = _roots.keep(local_t2p_l1810_149d83d473_1234)
                                        value_1237 = value_1236
                                    value_1238 = _Cell(value_1237)
                                    _stmt_stack[-1].append(value_1238)
                                    value_1239 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_1202, value_1238)
                                    _stmt_stack[-1].append(value_1239)
                                    raise _Thrown("_exception_1aae260824799b", value_1239, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_1240 = local_t2p_l1804_e97a3c71a2_1127
                            value_1241 = _Cell(value_1240)
                            _stmt_stack[-1].append(value_1241)
                            value_1242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1241)
                            _stmt_stack[-1].append(value_1242)
                            value_1243 = _Cell(value_1242)
                            _stmt_stack[-1].append(value_1243)
                            value_1244 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1243)
                            if value_1244:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1245 = local_t2p_l1804_e97a3c71a2_1127
                                            value_1246 = _Cell(value_1245)
                                            _stmt_stack[-1].append(value_1246)
                                            value_1247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1246)
                                            _stmt_stack[-1].append(value_1247)
                                            local_t2p_l1811_fc8bc43709_1247 = _roots.bind(_Cell(value_1247))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_1249 = "count"
                                            value_1250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1249,))
                                            local_t2p_l1812_08ddfd15f3_1250 = _roots.bind(_Cell(value_1250))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_1252():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1253 = local_t2p_l1811_fc8bc43709_1247.get()
                                                    _stmt_stack[-1].append(value_1253)
                                                    value_1254 = _Cell(value_1253)
                                                    _stmt_stack[-1].append(value_1254)
                                                    value_1255 = local_t2p_l1812_08ddfd15f3_1250.get()
                                                    _stmt_stack[-1].append(value_1255)
                                                    value_1256 = _Cell(value_1255)
                                                    _stmt_stack[-1].append(value_1256)
                                                    value_1257 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_1254, value_1256)
                                                    _stmt_stack[-1].append(value_1257)
                                                    local_t2p_l1813_869e7240c7_1257 = value_1257
                                                    _roots.scopes[-1].append(local_t2p_l1813_869e7240c7_1257)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                        value_1259 = local_t2p_l1813_869e7240c7_1257
                                                        value_1260 = _Cell(value_1259)
                                                        _stmt_stack[-1].append(value_1260)
                                                        value_1261 = 1.0
                                                        value_1262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1261,))
                                                        _stmt_stack[-1].append(value_1262)
                                                        value_1263 = _Cell(value_1262)
                                                        _stmt_stack[-1].append(value_1263)
                                                        value_1264 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_1260, value_1263)
                                                        _stmt_stack[-1].append(value_1264)
                                                        local_t2p_l1814_a6b4e07565_1264 = value_1264
                                                        _roots.scopes[-1].append(local_t2p_l1814_a6b4e07565_1264)
                                                    with _roots.heap.statement_context:
                                                        value_1266 = local_t2p_l1811_fc8bc43709_1247.get()
                                                        _stmt_stack[-1].append(value_1266)
                                                        value_1267 = _Cell(value_1266)
                                                        _stmt_stack[-1].append(value_1267)
                                                        value_1268 = local_t2p_l1812_08ddfd15f3_1250.get()
                                                        _stmt_stack[-1].append(value_1268)
                                                        value_1269 = _Cell(value_1268)
                                                        _stmt_stack[-1].append(value_1269)
                                                        value_1270 = local_t2p_l1814_a6b4e07565_1264
                                                        value_1271 = _Cell(value_1270)
                                                        _stmt_stack[-1].append(value_1271)
                                                        value_1272 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1272)
                                                        value_1273 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_1267, value_1269, value_1271, value_1272)
                                                    value_1274 = local_t2p_l1814_a6b4e07565_1264
                                                    value_1275 = value_1274
                                                value_1276 = _roots.keep(value_1275)
                                            return value_1276
                                        value_1277 = _roots.keep(value_1252())
                                        value_1278 = value_1277
                            else:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1279 = local_t2p_l1734_7752b93034_3.get()
                                            _stmt_stack[-1].append(value_1279)
                                            value_1280 = _Cell(value_1279)
                                            _stmt_stack[-1].append(value_1280)
                                            value_1281 = _Cell("handleScopes")
                                            _stmt_stack[-1].append(value_1281)
                                            value_1282 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1280, value_1281)
                                            _stmt_stack[-1].append(value_1282)
                                            local_t2p_l1815_54b1aa7ace_1282 = value_1282
                                            _roots.scopes[-1].append(local_t2p_l1815_54b1aa7ace_1282)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1284 = local_t2p_l1815_54b1aa7ace_1282
                                            value_1285 = _Cell(value_1284)
                                            _stmt_stack[-1].append(value_1285)
                                            value_1286 = "set"
                                            value_1287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1286,))
                                            _stmt_stack[-1].append(value_1287)
                                            value_1288 = _Cell(value_1287)
                                            _stmt_stack[-1].append(value_1288)
                                            value_1289 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1285, value_1288)
                                            _stmt_stack[-1].append(value_1289)
                                            local_t2p_l1816_4de8ee08d1_1289 = value_1289
                                            _roots.scopes[-1].append(local_t2p_l1816_4de8ee08d1_1289)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1291 = local_t2p_l1815_54b1aa7ace_1282
                                            value_1292 = _Cell(value_1291)
                                            _stmt_stack[-1].append(value_1292)
                                            value_1293 = local_t2p_l1816_4de8ee08d1_1289
                                            value_1294 = _Cell(value_1293)
                                            _stmt_stack[-1].append(value_1294)
                                            value_1295 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1292, value_1294)
                                            _stmt_stack[-1].append(value_1295)
                                            local_t2p_l1817_f1d8fe27b6_1295 = value_1295
                                            _roots.scopes[-1].append(local_t2p_l1817_f1d8fe27b6_1295)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1297 = local_t2p_l1817_f1d8fe27b6_1295
                                        value_1298 = _Cell(value_1297)
                                        _stmt_stack[-1].append(value_1298)
                                        value_1299 = local_t2p_l1815_54b1aa7ace_1282
                                        value_1300 = _Cell(value_1299)
                                        _stmt_stack[-1].append(value_1300)
                                        value_1301 = local_t2p_l1816_4de8ee08d1_1289
                                        value_1302 = _Cell(value_1301)
                                        _stmt_stack[-1].append(value_1302)
                                        def value_1303():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_1304 = local_t2p_l1735_548abfbf50_4.get()
                                                    _stmt_stack[-1].append(value_1304)
                                                    value_1305 = _Cell(value_1304)
                                                    _stmt_stack[-1].append(value_1305)
                                                    value_1306 = _Cell("store")
                                                    _stmt_stack[-1].append(value_1306)
                                                    value_1307 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1305, value_1306)
                                                    _stmt_stack[-1].append(value_1307)
                                                    value_1308 = _Cell(value_1307)
                                                    _stmt_stack[-1].append(value_1308)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1309 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                            _stmt_stack[-1].append(value_1309)
                                                            local_t2p_l1818_e739cb0fcb_1309 = value_1309
                                                            _roots.scopes[-1].append(local_t2p_l1818_e739cb0fcb_1309)
                                                        with _roots.heap.statement_context:
                                                            value_1311 = local_t2p_l1818_e739cb0fcb_1309
                                                            value_1312 = _Cell(value_1311)
                                                            _stmt_stack[-1].append(value_1312)
                                                            value_1313 = _Cell("scope")
                                                            _stmt_stack[-1].append(value_1313)
                                                            value_1314 = local_t2p_l1738_b927b68822_13.get()
                                                            _stmt_stack[-1].append(value_1314)
                                                            value_1315 = _Cell(value_1314)
                                                            _stmt_stack[-1].append(value_1315)
                                                            value_1316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1315)
                                                            _stmt_stack[-1].append(value_1316)
                                                            value_1317 = _Cell(value_1316)
                                                            _stmt_stack[-1].append(value_1317)
                                                            value_1318 = _Cell("scope")
                                                            _stmt_stack[-1].append(value_1318)
                                                            value_1319 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1317, value_1318)
                                                            _stmt_stack[-1].append(value_1319)
                                                            value_1320 = _Cell(value_1319)
                                                            _stmt_stack[-1].append(value_1320)
                                                            value_1321 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1312, value_1313, value_1320)
                                                        with _roots.heap.statement_context:
                                                            value_1322 = local_t2p_l1818_e739cb0fcb_1309
                                                            value_1323 = _Cell(value_1322)
                                                            _stmt_stack[-1].append(value_1323)
                                                            value_1324 = _Cell("count")
                                                            _stmt_stack[-1].append(value_1324)
                                                            value_1325 = 1.0
                                                            value_1326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1325,))
                                                            _stmt_stack[-1].append(value_1326)
                                                            value_1327 = _Cell(value_1326)
                                                            _stmt_stack[-1].append(value_1327)
                                                            value_1328 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1323, value_1324, value_1327)
                                                        value_1329 = local_t2p_l1818_e739cb0fcb_1309
                                                        value_1330 = value_1329
                                                    value_1331 = _Cell(value_1330)
                                                    _stmt_stack[-1].append(value_1331)
                                                    value_1332 = _roots.keep(_Vector([value_1308, value_1331], 2))
                                                    local_t2p_l1819_a9f6c5765b_1332 = _roots.bind(_Cell(value_1332))
                                                value_1334 = _roots.keep(local_t2p_l1819_a9f6c5765b_1332)
                                                value_1335 = value_1334
                                            return value_1335
                                        value_1336 = _roots.keep(value_1303())
                                        value_1337 = _Cell(value_1336)
                                        _stmt_stack[-1].append(value_1337)
                                        value_1338 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1298, value_1300, value_1302, value_1337)
                                        _stmt_stack[-1].append(value_1338)
                                        value_1339 = value_1338
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_1340 = local_t2p_l1741_52cb2ec999_25
                value_1341 = _Cell(value_1340)
                _stmt_stack[-1].append(value_1341)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1342 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_1342)
                        local_t2p_l1820_ade621eb4f_1342 = value_1342
                        _roots.scopes[-1].append(local_t2p_l1820_ade621eb4f_1342)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1344 = local_t2p_l1820_ade621eb4f_1342
                        value_1345 = _Cell(value_1344)
                        _stmt_stack[-1].append(value_1345)
                        value_1346 = _Cell("component")
                        _stmt_stack[-1].append(value_1346)
                        value_1347 = local_t2p_l1736_d5257b47c1_5.get()
                        _stmt_stack[-1].append(value_1347)
                        value_1348 = _Cell(value_1347)
                        _stmt_stack[-1].append(value_1348)
                        value_1349 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1345, value_1346, value_1348)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1350 = local_t2p_l1820_ade621eb4f_1342
                        value_1351 = _Cell(value_1350)
                        _stmt_stack[-1].append(value_1351)
                        value_1352 = _Cell("options")
                        _stmt_stack[-1].append(value_1352)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1353 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_1353)
                                local_t2p_l1821_0790a6e4dc_1353 = value_1353
                                _roots.scopes[-1].append(local_t2p_l1821_0790a6e4dc_1353)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1355 = local_t2p_l1821_0790a6e4dc_1353
                                value_1356 = _Cell(value_1355)
                                _stmt_stack[-1].append(value_1356)
                                value_1357 = local_t2p_l1735_548abfbf50_4.get()
                                _stmt_stack[-1].append(value_1357)
                                value_1358 = _Cell(value_1357)
                                _stmt_stack[-1].append(value_1358)
                                value_1359 = _Cell("key")
                                _stmt_stack[-1].append(value_1359)
                                value_1360 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1358, value_1359)
                                _stmt_stack[-1].append(value_1360)
                                value_1361 = _Cell(value_1360)
                                _stmt_stack[-1].append(value_1361)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1362 = 0.0
                                        value_1363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1362,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_1364)
                                    value_1365 = value_1364
                                value_1366 = _Cell(value_1365)
                                _stmt_stack[-1].append(value_1366)
                                value_1367 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1361, value_1366)
                                value_1368 = not (value_1367)
                                value_1369 = value_1368
                                value_1370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1369,))
                                _stmt_stack[-1].append(value_1370)
                                value_1371 = _Cell(value_1370)
                                _stmt_stack[-1].append(value_1371)
                                value_1372 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1371)
                                if value_1372:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1374 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1374)
                                            local_t2p_l1822_f71eb15f2a_1374 = value_1374
                                            _roots.scopes[-1].append(local_t2p_l1822_f71eb15f2a_1374)
                                        with _roots.heap.statement_context:
                                            value_1376 = local_t2p_l1822_f71eb15f2a_1374
                                            value_1377 = _Cell(value_1376)
                                            _stmt_stack[-1].append(value_1377)
                                            value_1378 = _Cell("key")
                                            _stmt_stack[-1].append(value_1378)
                                            value_1379 = local_t2p_l1735_548abfbf50_4.get()
                                            _stmt_stack[-1].append(value_1379)
                                            value_1380 = _Cell(value_1379)
                                            _stmt_stack[-1].append(value_1380)
                                            value_1381 = _Cell("key")
                                            _stmt_stack[-1].append(value_1381)
                                            value_1382 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1380, value_1381)
                                            _stmt_stack[-1].append(value_1382)
                                            value_1383 = _Cell(value_1382)
                                            _stmt_stack[-1].append(value_1383)
                                            value_1384 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1377, value_1378, value_1383)
                                        value_1385 = local_t2p_l1822_f71eb15f2a_1374
                                        value_1386 = value_1385
                                    value_1373 = value_1386
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1387 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1387)
                                            local_t2p_l1823_5641d3b67c_1387 = value_1387
                                            _roots.scopes[-1].append(local_t2p_l1823_5641d3b67c_1387)
                                        value_1389 = local_t2p_l1823_5641d3b67c_1387
                                        value_1390 = value_1389
                                    value_1373 = value_1390
                                value_1391 = _Cell(value_1373)
                                _stmt_stack[-1].append(value_1391)
                                value_1392 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1356, value_1391)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1393 = local_t2p_l1821_0790a6e4dc_1353
                                value_1394 = _Cell(value_1393)
                                _stmt_stack[-1].append(value_1394)
                                value_1395 = local_t2p_l1735_548abfbf50_4.get()
                                _stmt_stack[-1].append(value_1395)
                                value_1396 = _Cell(value_1395)
                                _stmt_stack[-1].append(value_1396)
                                value_1397 = _Cell("id")
                                _stmt_stack[-1].append(value_1397)
                                value_1398 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1396, value_1397)
                                _stmt_stack[-1].append(value_1398)
                                value_1399 = _Cell(value_1398)
                                _stmt_stack[-1].append(value_1399)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1400 = 0.0
                                        value_1401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1400,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_1402)
                                    value_1403 = value_1402
                                value_1404 = _Cell(value_1403)
                                _stmt_stack[-1].append(value_1404)
                                value_1405 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1399, value_1404)
                                value_1406 = not (value_1405)
                                value_1407 = value_1406
                                value_1408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1407,))
                                _stmt_stack[-1].append(value_1408)
                                value_1409 = _Cell(value_1408)
                                _stmt_stack[-1].append(value_1409)
                                value_1410 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1409)
                                if value_1410:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1412 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1412)
                                            local_t2p_l1824_952d32cf88_1412 = value_1412
                                            _roots.scopes[-1].append(local_t2p_l1824_952d32cf88_1412)
                                        with _roots.heap.statement_context:
                                            value_1414 = local_t2p_l1824_952d32cf88_1412
                                            value_1415 = _Cell(value_1414)
                                            _stmt_stack[-1].append(value_1415)
                                            value_1416 = _Cell("id")
                                            _stmt_stack[-1].append(value_1416)
                                            value_1417 = local_t2p_l1735_548abfbf50_4.get()
                                            _stmt_stack[-1].append(value_1417)
                                            value_1418 = _Cell(value_1417)
                                            _stmt_stack[-1].append(value_1418)
                                            value_1419 = _Cell("id")
                                            _stmt_stack[-1].append(value_1419)
                                            value_1420 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1418, value_1419)
                                            _stmt_stack[-1].append(value_1420)
                                            value_1421 = _Cell(value_1420)
                                            _stmt_stack[-1].append(value_1421)
                                            value_1422 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1415, value_1416, value_1421)
                                        value_1423 = local_t2p_l1824_952d32cf88_1412
                                        value_1424 = value_1423
                                    value_1411 = value_1424
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1425 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1425)
                                            local_t2p_l1825_e924b29b3d_1425 = value_1425
                                            _roots.scopes[-1].append(local_t2p_l1825_e924b29b3d_1425)
                                        value_1427 = local_t2p_l1825_e924b29b3d_1425
                                        value_1428 = value_1427
                                    value_1411 = value_1428
                                value_1429 = _Cell(value_1411)
                                _stmt_stack[-1].append(value_1429)
                                value_1430 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1394, value_1429)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1431 = local_t2p_l1821_0790a6e4dc_1353
                                value_1432 = _Cell(value_1431)
                                _stmt_stack[-1].append(value_1432)
                                value_1433 = local_t2p_l1735_548abfbf50_4.get()
                                _stmt_stack[-1].append(value_1433)
                                value_1434 = _Cell(value_1433)
                                _stmt_stack[-1].append(value_1434)
                                value_1435 = _Cell("order")
                                _stmt_stack[-1].append(value_1435)
                                value_1436 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1434, value_1435)
                                _stmt_stack[-1].append(value_1436)
                                value_1437 = _Cell(value_1436)
                                _stmt_stack[-1].append(value_1437)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1438 = 0.0
                                        value_1439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1438,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_1440)
                                    value_1441 = value_1440
                                value_1442 = _Cell(value_1441)
                                _stmt_stack[-1].append(value_1442)
                                value_1443 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1437, value_1442)
                                value_1444 = not (value_1443)
                                value_1445 = value_1444
                                value_1446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1445,))
                                _stmt_stack[-1].append(value_1446)
                                value_1447 = _Cell(value_1446)
                                _stmt_stack[-1].append(value_1447)
                                value_1448 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1447)
                                if value_1448:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1450 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1450)
                                            local_t2p_l1826_6cd1953177_1450 = value_1450
                                            _roots.scopes[-1].append(local_t2p_l1826_6cd1953177_1450)
                                        with _roots.heap.statement_context:
                                            value_1452 = local_t2p_l1826_6cd1953177_1450
                                            value_1453 = _Cell(value_1452)
                                            _stmt_stack[-1].append(value_1453)
                                            value_1454 = _Cell("order")
                                            _stmt_stack[-1].append(value_1454)
                                            value_1455 = local_t2p_l1735_548abfbf50_4.get()
                                            _stmt_stack[-1].append(value_1455)
                                            value_1456 = _Cell(value_1455)
                                            _stmt_stack[-1].append(value_1456)
                                            value_1457 = _Cell("order")
                                            _stmt_stack[-1].append(value_1457)
                                            value_1458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1456, value_1457)
                                            _stmt_stack[-1].append(value_1458)
                                            value_1459 = _Cell(value_1458)
                                            _stmt_stack[-1].append(value_1459)
                                            value_1460 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1453, value_1454, value_1459)
                                        value_1461 = local_t2p_l1826_6cd1953177_1450
                                        value_1462 = value_1461
                                    value_1449 = value_1462
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1463 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1463)
                                            local_t2p_l1827_f7662526a7_1463 = value_1463
                                            _roots.scopes[-1].append(local_t2p_l1827_f7662526a7_1463)
                                        value_1465 = local_t2p_l1827_f7662526a7_1463
                                        value_1466 = value_1465
                                    value_1449 = value_1466
                                value_1467 = _Cell(value_1449)
                                _stmt_stack[-1].append(value_1467)
                                value_1468 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1432, value_1467)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1469 = local_t2p_l1821_0790a6e4dc_1353
                                value_1470 = _Cell(value_1469)
                                _stmt_stack[-1].append(value_1470)
                                value_1471 = local_t2p_l1735_548abfbf50_4.get()
                                _stmt_stack[-1].append(value_1471)
                                value_1472 = _Cell(value_1471)
                                _stmt_stack[-1].append(value_1472)
                                value_1473 = _Cell("label")
                                _stmt_stack[-1].append(value_1473)
                                value_1474 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1472, value_1473)
                                _stmt_stack[-1].append(value_1474)
                                value_1475 = _Cell(value_1474)
                                _stmt_stack[-1].append(value_1475)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1476 = 0.0
                                        value_1477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1476,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_1478)
                                    value_1479 = value_1478
                                value_1480 = _Cell(value_1479)
                                _stmt_stack[-1].append(value_1480)
                                value_1481 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1475, value_1480)
                                value_1482 = not (value_1481)
                                value_1483 = value_1482
                                value_1484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1483,))
                                _stmt_stack[-1].append(value_1484)
                                value_1485 = _Cell(value_1484)
                                _stmt_stack[-1].append(value_1485)
                                value_1486 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1485)
                                if value_1486:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1488 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1488)
                                            local_t2p_l1828_cf725f22ef_1488 = value_1488
                                            _roots.scopes[-1].append(local_t2p_l1828_cf725f22ef_1488)
                                        with _roots.heap.statement_context:
                                            value_1490 = local_t2p_l1828_cf725f22ef_1488
                                            value_1491 = _Cell(value_1490)
                                            _stmt_stack[-1].append(value_1491)
                                            value_1492 = _Cell("label")
                                            _stmt_stack[-1].append(value_1492)
                                            value_1493 = local_t2p_l1735_548abfbf50_4.get()
                                            _stmt_stack[-1].append(value_1493)
                                            value_1494 = _Cell(value_1493)
                                            _stmt_stack[-1].append(value_1494)
                                            value_1495 = _Cell("label")
                                            _stmt_stack[-1].append(value_1495)
                                            value_1496 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1494, value_1495)
                                            _stmt_stack[-1].append(value_1496)
                                            value_1497 = _Cell(value_1496)
                                            _stmt_stack[-1].append(value_1497)
                                            value_1498 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1491, value_1492, value_1497)
                                        value_1499 = local_t2p_l1828_cf725f22ef_1488
                                        value_1500 = value_1499
                                    value_1487 = value_1500
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1501 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1501)
                                            local_t2p_l1829_2c9532b21a_1501 = value_1501
                                            _roots.scopes[-1].append(local_t2p_l1829_2c9532b21a_1501)
                                        value_1503 = local_t2p_l1829_2c9532b21a_1501
                                        value_1504 = value_1503
                                    value_1487 = value_1504
                                value_1505 = _Cell(value_1487)
                                _stmt_stack[-1].append(value_1505)
                                value_1506 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1470, value_1505)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1507 = local_t2p_l1821_0790a6e4dc_1353
                                value_1508 = _Cell(value_1507)
                                _stmt_stack[-1].append(value_1508)
                                value_1509 = local_t2p_l1735_548abfbf50_4.get()
                                _stmt_stack[-1].append(value_1509)
                                value_1510 = _Cell(value_1509)
                                _stmt_stack[-1].append(value_1510)
                                value_1511 = _Cell("priority")
                                _stmt_stack[-1].append(value_1511)
                                value_1512 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1510, value_1511)
                                _stmt_stack[-1].append(value_1512)
                                value_1513 = _Cell(value_1512)
                                _stmt_stack[-1].append(value_1513)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1514 = 0.0
                                        value_1515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1514,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_1516)
                                    value_1517 = value_1516
                                value_1518 = _Cell(value_1517)
                                _stmt_stack[-1].append(value_1518)
                                value_1519 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1513, value_1518)
                                value_1520 = not (value_1519)
                                value_1521 = value_1520
                                value_1522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1521,))
                                _stmt_stack[-1].append(value_1522)
                                value_1523 = _Cell(value_1522)
                                _stmt_stack[-1].append(value_1523)
                                value_1524 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1523)
                                if value_1524:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1526 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1526)
                                            local_t2p_l1830_6c6df83558_1526 = value_1526
                                            _roots.scopes[-1].append(local_t2p_l1830_6c6df83558_1526)
                                        with _roots.heap.statement_context:
                                            value_1528 = local_t2p_l1830_6c6df83558_1526
                                            value_1529 = _Cell(value_1528)
                                            _stmt_stack[-1].append(value_1529)
                                            value_1530 = _Cell("priority")
                                            _stmt_stack[-1].append(value_1530)
                                            value_1531 = local_t2p_l1735_548abfbf50_4.get()
                                            _stmt_stack[-1].append(value_1531)
                                            value_1532 = _Cell(value_1531)
                                            _stmt_stack[-1].append(value_1532)
                                            value_1533 = _Cell("priority")
                                            _stmt_stack[-1].append(value_1533)
                                            value_1534 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1532, value_1533)
                                            _stmt_stack[-1].append(value_1534)
                                            value_1535 = _Cell(value_1534)
                                            _stmt_stack[-1].append(value_1535)
                                            value_1536 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1529, value_1530, value_1535)
                                        value_1537 = local_t2p_l1830_6c6df83558_1526
                                        value_1538 = value_1537
                                    value_1525 = value_1538
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1539 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_1539)
                                            local_t2p_l1831_e26e602319_1539 = value_1539
                                            _roots.scopes[-1].append(local_t2p_l1831_e26e602319_1539)
                                        value_1541 = local_t2p_l1831_e26e602319_1539
                                        value_1542 = value_1541
                                    value_1525 = value_1542
                                value_1543 = _Cell(value_1525)
                                _stmt_stack[-1].append(value_1543)
                                value_1544 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1508, value_1543)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1545 = local_t2p_l1821_0790a6e4dc_1353
                            value_1546 = value_1545
                        value_1547 = _Cell(value_1546)
                        _stmt_stack[-1].append(value_1547)
                        value_1548 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1351, value_1352, value_1547)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1549 = local_t2p_l1820_ade621eb4f_1342
                        value_1550 = _Cell(value_1549)
                        _stmt_stack[-1].append(value_1550)
                        value_1551 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1551)
                        value_1552 = _Cell(value_1551)
                        _stmt_stack[-1].append(value_1552)
                        value_1553 = _Cell("select")
                        _stmt_stack[-1].append(value_1553)
                        value_1554 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1552, value_1553)
                        _stmt_stack[-1].append(value_1554)
                        value_1555 = _Cell(value_1554)
                        _stmt_stack[-1].append(value_1555)
                        with _roots.heap.scope_context:
                            try:
                                value_1556 = 0.0
                                value_1557 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1556,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_1558)
                            value_1559 = value_1558
                        value_1560 = _Cell(value_1559)
                        _stmt_stack[-1].append(value_1560)
                        value_1561 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1555, value_1560)
                        value_1562 = not (value_1561)
                        value_1563 = value_1562
                        value_1564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1563,))
                        _stmt_stack[-1].append(value_1564)
                        value_1565 = _Cell(value_1564)
                        _stmt_stack[-1].append(value_1565)
                        value_1566 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1565)
                        if value_1566:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1568 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1568)
                                    local_t2p_l1832_71b22adde8_1568 = value_1568
                                    _roots.scopes[-1].append(local_t2p_l1832_71b22adde8_1568)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1570 = local_t2p_l1832_71b22adde8_1568
                                    value_1571 = _Cell(value_1570)
                                    _stmt_stack[-1].append(value_1571)
                                    value_1572 = _Cell("select")
                                    _stmt_stack[-1].append(value_1572)
                                    value_1573 = local_t2p_l1735_548abfbf50_4.get()
                                    _stmt_stack[-1].append(value_1573)
                                    value_1574 = _Cell(value_1573)
                                    _stmt_stack[-1].append(value_1574)
                                    value_1575 = _Cell("select")
                                    _stmt_stack[-1].append(value_1575)
                                    value_1576 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1574, value_1575)
                                    _stmt_stack[-1].append(value_1576)
                                    value_1577 = _Cell(value_1576)
                                    _stmt_stack[-1].append(value_1577)
                                    value_1578 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1571, value_1572, value_1577)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1579 = local_t2p_l1832_71b22adde8_1568
                                value_1580 = value_1579
                            value_1567 = value_1580
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1581 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1581)
                                    local_t2p_l1833_9d67f16946_1581 = value_1581
                                    _roots.scopes[-1].append(local_t2p_l1833_9d67f16946_1581)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1583 = local_t2p_l1833_9d67f16946_1581
                                value_1584 = value_1583
                            value_1567 = value_1584
                        value_1585 = _Cell(value_1567)
                        _stmt_stack[-1].append(value_1585)
                        value_1586 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1550, value_1585)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1587 = local_t2p_l1820_ade621eb4f_1342
                        value_1588 = _Cell(value_1587)
                        _stmt_stack[-1].append(value_1588)
                        value_1589 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1589)
                        value_1590 = _Cell(value_1589)
                        _stmt_stack[-1].append(value_1590)
                        value_1591 = _Cell("inject")
                        _stmt_stack[-1].append(value_1591)
                        value_1592 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1590, value_1591)
                        _stmt_stack[-1].append(value_1592)
                        value_1593 = _Cell(value_1592)
                        _stmt_stack[-1].append(value_1593)
                        with _roots.heap.scope_context:
                            try:
                                value_1594 = 0.0
                                value_1595 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1594,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1596 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_1596)
                            value_1597 = value_1596
                        value_1598 = _Cell(value_1597)
                        _stmt_stack[-1].append(value_1598)
                        value_1599 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1593, value_1598)
                        value_1600 = not (value_1599)
                        value_1601 = value_1600
                        value_1602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1601,))
                        _stmt_stack[-1].append(value_1602)
                        value_1603 = _Cell(value_1602)
                        _stmt_stack[-1].append(value_1603)
                        value_1604 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1603)
                        if value_1604:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1606 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1606)
                                    local_t2p_l1834_3aa752bfd6_1606 = value_1606
                                    _roots.scopes[-1].append(local_t2p_l1834_3aa752bfd6_1606)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1608 = local_t2p_l1834_3aa752bfd6_1606
                                    value_1609 = _Cell(value_1608)
                                    _stmt_stack[-1].append(value_1609)
                                    value_1610 = _Cell("inject")
                                    _stmt_stack[-1].append(value_1610)
                                    value_1611 = local_t2p_l1735_548abfbf50_4.get()
                                    _stmt_stack[-1].append(value_1611)
                                    value_1612 = _Cell(value_1611)
                                    _stmt_stack[-1].append(value_1612)
                                    value_1613 = _Cell("inject")
                                    _stmt_stack[-1].append(value_1613)
                                    value_1614 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1612, value_1613)
                                    _stmt_stack[-1].append(value_1614)
                                    value_1615 = _Cell(value_1614)
                                    _stmt_stack[-1].append(value_1615)
                                    value_1616 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1609, value_1610, value_1615)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1617 = local_t2p_l1834_3aa752bfd6_1606
                                value_1618 = value_1617
                            value_1605 = value_1618
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1619 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1619)
                                    local_t2p_l1835_90b486be38_1619 = value_1619
                                    _roots.scopes[-1].append(local_t2p_l1835_90b486be38_1619)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1621 = local_t2p_l1835_90b486be38_1619
                                value_1622 = value_1621
                            value_1605 = value_1622
                        value_1623 = _Cell(value_1605)
                        _stmt_stack[-1].append(value_1623)
                        value_1624 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1588, value_1623)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1625 = local_t2p_l1820_ade621eb4f_1342
                        value_1626 = _Cell(value_1625)
                        _stmt_stack[-1].append(value_1626)
                        value_1627 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1627)
                        value_1628 = _Cell(value_1627)
                        _stmt_stack[-1].append(value_1628)
                        value_1629 = _Cell("children")
                        _stmt_stack[-1].append(value_1629)
                        value_1630 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1628, value_1629)
                        _stmt_stack[-1].append(value_1630)
                        value_1631 = _Cell(value_1630)
                        _stmt_stack[-1].append(value_1631)
                        with _roots.heap.scope_context:
                            try:
                                value_1632 = 0.0
                                value_1633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1632,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_1634)
                            value_1635 = value_1634
                        value_1636 = _Cell(value_1635)
                        _stmt_stack[-1].append(value_1636)
                        value_1637 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1631, value_1636)
                        value_1638 = not (value_1637)
                        value_1639 = value_1638
                        value_1640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1639,))
                        _stmt_stack[-1].append(value_1640)
                        value_1641 = _Cell(value_1640)
                        _stmt_stack[-1].append(value_1641)
                        value_1642 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1641)
                        if value_1642:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1644 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1644)
                                    local_t2p_l1836_728bf8f32b_1644 = value_1644
                                    _roots.scopes[-1].append(local_t2p_l1836_728bf8f32b_1644)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1646 = local_t2p_l1836_728bf8f32b_1644
                                    value_1647 = _Cell(value_1646)
                                    _stmt_stack[-1].append(value_1647)
                                    value_1648 = _Cell("children")
                                    _stmt_stack[-1].append(value_1648)
                                    value_1649 = local_t2p_l1735_548abfbf50_4.get()
                                    _stmt_stack[-1].append(value_1649)
                                    value_1650 = _Cell(value_1649)
                                    _stmt_stack[-1].append(value_1650)
                                    value_1651 = _Cell("children")
                                    _stmt_stack[-1].append(value_1651)
                                    value_1652 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1650, value_1651)
                                    _stmt_stack[-1].append(value_1652)
                                    value_1653 = _Cell(value_1652)
                                    _stmt_stack[-1].append(value_1653)
                                    value_1654 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1647, value_1648, value_1653)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1655 = local_t2p_l1836_728bf8f32b_1644
                                value_1656 = value_1655
                            value_1643 = value_1656
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1657 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1657)
                                    local_t2p_l1837_6226aaa3da_1657 = value_1657
                                    _roots.scopes[-1].append(local_t2p_l1837_6226aaa3da_1657)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1659 = local_t2p_l1837_6226aaa3da_1657
                                value_1660 = value_1659
                            value_1643 = value_1660
                        value_1661 = _Cell(value_1643)
                        _stmt_stack[-1].append(value_1661)
                        value_1662 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1626, value_1661)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1663 = local_t2p_l1820_ade621eb4f_1342
                        value_1664 = _Cell(value_1663)
                        _stmt_stack[-1].append(value_1664)
                        value_1665 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1665)
                        value_1666 = _Cell(value_1665)
                        _stmt_stack[-1].append(value_1666)
                        value_1667 = _Cell("store")
                        _stmt_stack[-1].append(value_1667)
                        value_1668 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1666, value_1667)
                        _stmt_stack[-1].append(value_1668)
                        value_1669 = _Cell(value_1668)
                        _stmt_stack[-1].append(value_1669)
                        with _roots.heap.scope_context:
                            try:
                                value_1670 = 0.0
                                value_1671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1670,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_1672)
                            value_1673 = value_1672
                        value_1674 = _Cell(value_1673)
                        _stmt_stack[-1].append(value_1674)
                        value_1675 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1669, value_1674)
                        value_1676 = not (value_1675)
                        value_1677 = value_1676
                        value_1678 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1677,))
                        _stmt_stack[-1].append(value_1678)
                        value_1679 = _Cell(value_1678)
                        _stmt_stack[-1].append(value_1679)
                        value_1680 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1679)
                        if value_1680:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1682 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1682)
                                    local_t2p_l1838_93c4bf17fb_1682 = value_1682
                                    _roots.scopes[-1].append(local_t2p_l1838_93c4bf17fb_1682)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1684 = local_t2p_l1838_93c4bf17fb_1682
                                    value_1685 = _Cell(value_1684)
                                    _stmt_stack[-1].append(value_1685)
                                    value_1686 = _Cell("store")
                                    _stmt_stack[-1].append(value_1686)
                                    value_1687 = local_t2p_l1735_548abfbf50_4.get()
                                    _stmt_stack[-1].append(value_1687)
                                    value_1688 = _Cell(value_1687)
                                    _stmt_stack[-1].append(value_1688)
                                    value_1689 = _Cell("store")
                                    _stmt_stack[-1].append(value_1689)
                                    value_1690 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1688, value_1689)
                                    _stmt_stack[-1].append(value_1690)
                                    value_1691 = _Cell(value_1690)
                                    _stmt_stack[-1].append(value_1691)
                                    value_1692 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1685, value_1686, value_1691)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1693 = local_t2p_l1838_93c4bf17fb_1682
                                value_1694 = value_1693
                            value_1681 = value_1694
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1695 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1695)
                                    local_t2p_l1839_d5e07013e0_1695 = value_1695
                                    _roots.scopes[-1].append(local_t2p_l1839_d5e07013e0_1695)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1697 = local_t2p_l1839_d5e07013e0_1695
                                value_1698 = value_1697
                            value_1681 = value_1698
                        value_1699 = _Cell(value_1681)
                        _stmt_stack[-1].append(value_1699)
                        value_1700 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1664, value_1699)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1701 = local_t2p_l1820_ade621eb4f_1342
                        value_1702 = _Cell(value_1701)
                        _stmt_stack[-1].append(value_1702)
                        value_1703 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1703)
                        value_1704 = _Cell(value_1703)
                        _stmt_stack[-1].append(value_1704)
                        value_1705 = _Cell("locale")
                        _stmt_stack[-1].append(value_1705)
                        value_1706 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1704, value_1705)
                        _stmt_stack[-1].append(value_1706)
                        value_1707 = _Cell(value_1706)
                        _stmt_stack[-1].append(value_1707)
                        with _roots.heap.scope_context:
                            try:
                                value_1708 = 0.0
                                value_1709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1708,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_1710)
                            value_1711 = value_1710
                        value_1712 = _Cell(value_1711)
                        _stmt_stack[-1].append(value_1712)
                        value_1713 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1707, value_1712)
                        value_1714 = not (value_1713)
                        value_1715 = value_1714
                        value_1716 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1715,))
                        _stmt_stack[-1].append(value_1716)
                        value_1717 = _Cell(value_1716)
                        _stmt_stack[-1].append(value_1717)
                        value_1718 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1717)
                        if value_1718:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1720 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1720)
                                    local_t2p_l1840_519ddbc968_1720 = value_1720
                                    _roots.scopes[-1].append(local_t2p_l1840_519ddbc968_1720)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1722 = local_t2p_l1840_519ddbc968_1720
                                    value_1723 = _Cell(value_1722)
                                    _stmt_stack[-1].append(value_1723)
                                    value_1724 = _Cell("locale")
                                    _stmt_stack[-1].append(value_1724)
                                    value_1725 = local_t2p_l1735_548abfbf50_4.get()
                                    _stmt_stack[-1].append(value_1725)
                                    value_1726 = _Cell(value_1725)
                                    _stmt_stack[-1].append(value_1726)
                                    value_1727 = _Cell("locale")
                                    _stmt_stack[-1].append(value_1727)
                                    value_1728 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1726, value_1727)
                                    _stmt_stack[-1].append(value_1728)
                                    value_1729 = _Cell(value_1728)
                                    _stmt_stack[-1].append(value_1729)
                                    value_1730 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1723, value_1724, value_1729)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1731 = local_t2p_l1840_519ddbc968_1720
                                value_1732 = value_1731
                            value_1719 = value_1732
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1733 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1733)
                                    local_t2p_l1841_37671b7c6f_1733 = value_1733
                                    _roots.scopes[-1].append(local_t2p_l1841_37671b7c6f_1733)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1735 = local_t2p_l1841_37671b7c6f_1733
                                value_1736 = value_1735
                            value_1719 = value_1736
                        value_1737 = _Cell(value_1719)
                        _stmt_stack[-1].append(value_1737)
                        value_1738 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1702, value_1737)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1739 = local_t2p_l1820_ade621eb4f_1342
                        value_1740 = _Cell(value_1739)
                        _stmt_stack[-1].append(value_1740)
                        value_1741 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1741)
                        value_1742 = _Cell(value_1741)
                        _stmt_stack[-1].append(value_1742)
                        value_1743 = _Cell("registrant")
                        _stmt_stack[-1].append(value_1743)
                        value_1744 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1742, value_1743)
                        _stmt_stack[-1].append(value_1744)
                        value_1745 = _Cell(value_1744)
                        _stmt_stack[-1].append(value_1745)
                        with _roots.heap.scope_context:
                            try:
                                value_1746 = 0.0
                                value_1747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1746,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_1748)
                            value_1749 = value_1748
                        value_1750 = _Cell(value_1749)
                        _stmt_stack[-1].append(value_1750)
                        value_1751 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1745, value_1750)
                        value_1752 = not (value_1751)
                        value_1753 = value_1752
                        value_1754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1753,))
                        _stmt_stack[-1].append(value_1754)
                        value_1755 = _Cell(value_1754)
                        _stmt_stack[-1].append(value_1755)
                        value_1756 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1755)
                        if value_1756:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1758 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1758)
                                    local_t2p_l1842_ea6b8f385e_1758 = value_1758
                                    _roots.scopes[-1].append(local_t2p_l1842_ea6b8f385e_1758)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1760 = local_t2p_l1842_ea6b8f385e_1758
                                    value_1761 = _Cell(value_1760)
                                    _stmt_stack[-1].append(value_1761)
                                    value_1762 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_1762)
                                    value_1763 = local_t2p_l1735_548abfbf50_4.get()
                                    _stmt_stack[-1].append(value_1763)
                                    value_1764 = _Cell(value_1763)
                                    _stmt_stack[-1].append(value_1764)
                                    value_1765 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_1765)
                                    value_1766 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1764, value_1765)
                                    _stmt_stack[-1].append(value_1766)
                                    value_1767 = _Cell(value_1766)
                                    _stmt_stack[-1].append(value_1767)
                                    value_1768 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1761, value_1762, value_1767)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1769 = local_t2p_l1842_ea6b8f385e_1758
                                value_1770 = value_1769
                            value_1757 = value_1770
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1771 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1771)
                                    local_t2p_l1843_a2928fea3d_1771 = value_1771
                                    _roots.scopes[-1].append(local_t2p_l1843_a2928fea3d_1771)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1773 = local_t2p_l1843_a2928fea3d_1771
                                value_1774 = value_1773
                            value_1757 = value_1774
                        value_1775 = _Cell(value_1757)
                        _stmt_stack[-1].append(value_1775)
                        value_1776 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1740, value_1775)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1777 = local_t2p_l1820_ade621eb4f_1342
                        value_1778 = _Cell(value_1777)
                        _stmt_stack[-1].append(value_1778)
                        value_1779 = local_t2p_l1735_548abfbf50_4.get()
                        _stmt_stack[-1].append(value_1779)
                        value_1780 = _Cell(value_1779)
                        _stmt_stack[-1].append(value_1780)
                        value_1781 = _Cell("module")
                        _stmt_stack[-1].append(value_1781)
                        value_1782 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1780, value_1781)
                        _stmt_stack[-1].append(value_1782)
                        value_1783 = _Cell(value_1782)
                        _stmt_stack[-1].append(value_1783)
                        with _roots.heap.scope_context:
                            try:
                                value_1784 = 0.0
                                value_1785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_1784,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_1786)
                            value_1787 = value_1786
                        value_1788 = _Cell(value_1787)
                        _stmt_stack[-1].append(value_1788)
                        value_1789 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1783, value_1788)
                        value_1790 = not (value_1789)
                        value_1791 = value_1790
                        value_1792 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1791,))
                        _stmt_stack[-1].append(value_1792)
                        value_1793 = _Cell(value_1792)
                        _stmt_stack[-1].append(value_1793)
                        value_1794 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1793)
                        if value_1794:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1796 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1796)
                                    local_t2p_l1844_94b0f3c920_1796 = value_1796
                                    _roots.scopes[-1].append(local_t2p_l1844_94b0f3c920_1796)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1798 = local_t2p_l1844_94b0f3c920_1796
                                    value_1799 = _Cell(value_1798)
                                    _stmt_stack[-1].append(value_1799)
                                    value_1800 = _Cell("module")
                                    _stmt_stack[-1].append(value_1800)
                                    value_1801 = local_t2p_l1735_548abfbf50_4.get()
                                    _stmt_stack[-1].append(value_1801)
                                    value_1802 = _Cell(value_1801)
                                    _stmt_stack[-1].append(value_1802)
                                    value_1803 = _Cell("module")
                                    _stmt_stack[-1].append(value_1803)
                                    value_1804 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1802, value_1803)
                                    _stmt_stack[-1].append(value_1804)
                                    value_1805 = _Cell(value_1804)
                                    _stmt_stack[-1].append(value_1805)
                                    value_1806 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_1799, value_1800, value_1805)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1807 = local_t2p_l1844_94b0f3c920_1796
                                value_1808 = value_1807
                            value_1795 = value_1808
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1809 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_1809)
                                    local_t2p_l1845_fb27d92f6e_1809 = value_1809
                                    _roots.scopes[-1].append(local_t2p_l1845_fb27d92f6e_1809)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1811 = local_t2p_l1845_fb27d92f6e_1809
                                value_1812 = value_1811
                            value_1795 = value_1812
                        value_1813 = _Cell(value_1795)
                        _stmt_stack[-1].append(value_1813)
                        value_1814 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_1778, value_1813)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1815 = local_t2p_l1820_ade621eb4f_1342
                    value_1816 = value_1815
                value_1817 = _Cell(value_1816)
                _stmt_stack[-1].append(value_1817)
                value_1818 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1341, value_1817)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1819 = local_t2p_l1742_86d2310fff_29
                value_1820 = _Cell(value_1819)
                _stmt_stack[-1].append(value_1820)
                with _roots.heap.scope_context:
                    try:
                        value_1821 = _Vector([], 0)
                        local_t2p_l1846_c34a4e86d0_1821 = _roots.bind(_Cell(value_1821))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1823 = _roots.keep(local_t2p_l1846_c34a4e86d0_1821)
                        value_1824 = _Cell(value_1823)
                        _stmt_stack[-1].append(value_1824)
                        value_1825 = local_t2p_l1737_c8d83a8490_9.get()
                        _stmt_stack[-1].append(value_1825)
                        value_1826 = _Cell(value_1825)
                        _stmt_stack[-1].append(value_1826)
                        value_1827 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1826)
                        _stmt_stack[-1].append(value_1827)
                        value_1828 = _Cell(value_1827)
                        _stmt_stack[-1].append(value_1828)
                        value_1829 = _Cell("entries")
                        _stmt_stack[-1].append(value_1829)
                        value_1830 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1828, value_1829)
                        _stmt_stack[-1].append(value_1830)
                        value_1831 = _Cell(value_1830)
                        _stmt_stack[-1].append(value_1831)
                        value_1832 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_1824, value_1831)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1833 = local_t2p_l1846_c34a4e86d0_1821.get()
                        _stmt_stack[-1].append(value_1833)
                        value_1834 = local_t2p_l1741_52cb2ec999_25
                        value_1835 = _Cell(value_1834)
                        _stmt_stack[-1].append(value_1835)
                        value_1836 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1835)
                        _stmt_stack[-1].append(value_1836)
                        value_1837 = value_1833.capacity
                        try:
                            value_1833.cells.append(_Cell(value_1836))
                            value_1838 = len(value_1833.cells)
                            value_1833.capacity = value_1837 if value_1838 <= value_1837 else max(value_1838, max(1, value_1837 * 2))
                            if value_1833.capacity != value_1837:
                                value_1833.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1839 = _roots.keep(local_t2p_l1846_c34a4e86d0_1821)
                    value_1840 = value_1839
                value_1841 = _Cell(value_1840)
                _stmt_stack[-1].append(value_1841)
                value_1842 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_1841)
                _stmt_stack[-1].append(value_1842)
                value_1843 = _Cell(value_1842)
                _stmt_stack[-1].append(value_1843)
                value_1844 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1820, value_1843)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1845 = local_t2p_l1742_86d2310fff_29
                        value_1846 = _Cell(value_1845)
                        _stmt_stack[-1].append(value_1846)
                        value_1847 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1846)
                        _stmt_stack[-1].append(value_1847)
                        local_t2p_l1847_695a0eb042_1847 = value_1847
                        _roots.scopes[-1].append(local_t2p_l1847_695a0eb042_1847)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1849 = local_t2p_l1847_695a0eb042_1847
                        value_1850 = _Cell(value_1849)
                        _stmt_stack[-1].append(value_1850)
                        value_1851 = "sort"
                        value_1852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1851,))
                        _stmt_stack[-1].append(value_1852)
                        value_1853 = _Cell(value_1852)
                        _stmt_stack[-1].append(value_1853)
                        value_1854 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1850, value_1853)
                        _stmt_stack[-1].append(value_1854)
                        local_t2p_l1848_9e43fe2c72_1854 = value_1854
                        _roots.scopes[-1].append(local_t2p_l1848_9e43fe2c72_1854)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1856 = local_t2p_l1847_695a0eb042_1847
                        value_1857 = _Cell(value_1856)
                        _stmt_stack[-1].append(value_1857)
                        value_1858 = local_t2p_l1848_9e43fe2c72_1854
                        value_1859 = _Cell(value_1858)
                        _stmt_stack[-1].append(value_1859)
                        value_1860 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1857, value_1859)
                        _stmt_stack[-1].append(value_1860)
                        local_t2p_l1849_0bfb7e6490_1860 = value_1860
                        _roots.scopes[-1].append(local_t2p_l1849_0bfb7e6490_1860)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1862 = local_t2p_l1849_0bfb7e6490_1860
                    value_1863 = _Cell(value_1862)
                    _stmt_stack[-1].append(value_1863)
                    value_1864 = local_t2p_l1847_695a0eb042_1847
                    value_1865 = _Cell(value_1864)
                    _stmt_stack[-1].append(value_1865)
                    value_1866 = local_t2p_l1848_9e43fe2c72_1854
                    value_1867 = _Cell(value_1866)
                    _stmt_stack[-1].append(value_1867)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1868 = local_t2p_l1738_b927b68822_13.get()
                                    _stmt_stack[-1].append(value_1868)
                                    value_1869 = _Cell(value_1868)
                                    _stmt_stack[-1].append(value_1869)
                                    value_1870 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1869)
                                    _stmt_stack[-1].append(value_1870)
                                    value_1871 = _Cell(value_1870)
                                    _stmt_stack[-1].append(value_1871)
                                    value_1872 = _Cell("kind")
                                    _stmt_stack[-1].append(value_1872)
                                    value_1873 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1871, value_1872)
                                    _stmt_stack[-1].append(value_1873)
                                    value_1874 = _Cell(value_1873)
                                    _stmt_stack[-1].append(value_1874)
                                    value_1875 = "list"
                                    value_1876 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1875,))
                                    _stmt_stack[-1].append(value_1876)
                                    value_1877 = _Cell(value_1876)
                                    _stmt_stack[-1].append(value_1877)
                                    value_1878 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1874, value_1877)
                                    value_1879 = value_1878
                                    value_1880 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1879,))
                                    _stmt_stack[-1].append(value_1880)
                                    local_t2p_l1850_2aec6ece6e_1880 = value_1880
                                    _roots.scopes[-1].append(local_t2p_l1850_2aec6ece6e_1880)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1882 = local_t2p_l1850_2aec6ece6e_1880
                                value_1883 = _Cell(value_1882)
                                _stmt_stack[-1].append(value_1883)
                                value_1884 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1883)
                                if value_1884:
                                    value_1886 = local_t2p_l1850_2aec6ece6e_1880
                                    value_1885 = value_1886
                                else:
                                    value_1887 = local_t2p_l1738_b927b68822_13.get()
                                    _stmt_stack[-1].append(value_1887)
                                    value_1888 = _Cell(value_1887)
                                    _stmt_stack[-1].append(value_1888)
                                    value_1889 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1888)
                                    _stmt_stack[-1].append(value_1889)
                                    value_1890 = _Cell(value_1889)
                                    _stmt_stack[-1].append(value_1890)
                                    value_1891 = _Cell("kind")
                                    _stmt_stack[-1].append(value_1891)
                                    value_1892 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1890, value_1891)
                                    _stmt_stack[-1].append(value_1892)
                                    value_1893 = _Cell(value_1892)
                                    _stmt_stack[-1].append(value_1893)
                                    value_1894 = "hoc"
                                    value_1895 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1894,))
                                    _stmt_stack[-1].append(value_1895)
                                    value_1896 = _Cell(value_1895)
                                    _stmt_stack[-1].append(value_1896)
                                    value_1897 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_1893, value_1896)
                                    value_1898 = value_1897
                                    value_1899 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_1898,))
                                    _stmt_stack[-1].append(value_1899)
                                    value_1885 = value_1899
                                value_1900 = _roots.keep(value_1885)
                            value_1901 = _Cell(value_1900)
                            _stmt_stack[-1].append(value_1901)
                            value_1902 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_1901)
                            if value_1902:
                                value_1904 = _Cell("")
                                _stmt_stack[-1].append(value_1904)
                                value_1905 = _Cell(2.0)
                                _stmt_stack[-1].append(value_1905)
                                value_1906 = _Cell("(a,b)=>(a.options.priority??0)-(b.options.priority??0)||(a.options.order??0)-(b.options.order??0)")
                                _stmt_stack[-1].append(value_1906)
                                value_1907 = _Cell(False)
                                _stmt_stack[-1].append(value_1907)
                                value_1908 = _Cell(True)
                                _stmt_stack[-1].append(value_1908)
                                value_1909 = local_t2p_l1731_c24e0893ea_0.get()
                                _stmt_stack[-1].append(value_1909)
                                value_1910 = _Cell(value_1909)
                                _stmt_stack[-1].append(value_1910)
                                def value_1911(capture0):
                                    def invoke(argument1, argument2, argument3, argument4):
                                        return unit_508c2b477129.fn_resource_0_mjs_t2p_call_13581____5120849d71(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_1912 = capture0.get()
                                        value_1913 = _Cell(value_1912)
                                        return value_1911(value_1913)
                                    return _Function(unit_508c2b477129.fn_resource_0_mjs_t2p_call_13581____5120849d71, invoke, clone, state._function_code(unit_508c2b477129.fn_resource_0_mjs_t2p_call_13581____5120849d71), (state, capture0,))
                                value_1914 = _roots.keep(value_1911(value_1910))
                                value_1915 = _Cell(value_1914)
                                _stmt_stack[-1].append(value_1915)
                                value_1916 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_1904, value_1905, value_1906, value_1907, value_1908, value_1915)
                                _stmt_stack[-1].append(value_1916)
                                value_1903 = value_1916
                            else:
                                value_1917 = _Cell("")
                                _stmt_stack[-1].append(value_1917)
                                value_1918 = _Cell(2.0)
                                _stmt_stack[-1].append(value_1918)
                                value_1919 = _Cell("(a,b)=>(a.options.priority??0)-(b.options.priority??0)")
                                _stmt_stack[-1].append(value_1919)
                                value_1920 = _Cell(False)
                                _stmt_stack[-1].append(value_1920)
                                value_1921 = _Cell(True)
                                _stmt_stack[-1].append(value_1921)
                                value_1922 = local_t2p_l1731_c24e0893ea_0.get()
                                _stmt_stack[-1].append(value_1922)
                                value_1923 = _Cell(value_1922)
                                _stmt_stack[-1].append(value_1923)
                                def value_1924(capture0):
                                    def invoke(argument1, argument2, argument3, argument4):
                                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_13679____db042e24c7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_1925 = capture0.get()
                                        value_1926 = _Cell(value_1925)
                                        return value_1924(value_1926)
                                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_13679____db042e24c7, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_13679____db042e24c7), (state, capture0,))
                                value_1927 = _roots.keep(value_1924(value_1923))
                                value_1928 = _Cell(value_1927)
                                _stmt_stack[-1].append(value_1928)
                                value_1929 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_1917, value_1918, value_1919, value_1920, value_1921, value_1928)
                                _stmt_stack[-1].append(value_1929)
                                value_1903 = value_1929
                            value_1930 = _Cell(value_1903)
                            _stmt_stack[-1].append(value_1930)
                            value_1931 = _roots.keep(_Vector([value_1930], 1))
                            local_t2p_l1851_a3abf82a2e_1931 = _roots.bind(_Cell(value_1931))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1933 = _roots.keep(local_t2p_l1851_a3abf82a2e_1931)
                        value_1934 = value_1933
                    value_1935 = _Cell(value_1934)
                    _stmt_stack[-1].append(value_1935)
                    value_1936 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1863, value_1865, value_1867, value_1935)
                    _stmt_stack[-1].append(value_1936)
                    value_1937 = value_1936
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1938 = local_t2p_l1737_c8d83a8490_9.get()
                        _stmt_stack[-1].append(value_1938)
                        value_1939 = _Cell(value_1938)
                        _stmt_stack[-1].append(value_1939)
                        value_1940 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1939)
                        _stmt_stack[-1].append(value_1940)
                        local_t2p_l1852_16a853ecf2_1940 = value_1940
                        _roots.scopes[-1].append(local_t2p_l1852_16a853ecf2_1940)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1942 = "entries"
                        value_1943 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1942,))
                        local_t2p_l1853_8f5ffdd6e7_1943 = value_1943
                        _roots.scopes[-1].append(local_t2p_l1853_8f5ffdd6e7_1943)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1945 = local_t2p_l1742_86d2310fff_29
                            value_1946 = _Cell(value_1945)
                            _stmt_stack[-1].append(value_1946)
                            value_1947 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1946)
                            _stmt_stack[-1].append(value_1947)
                            local_t2p_l1854_9627dafb4c_1947 = value_1947
                            _roots.scopes[-1].append(local_t2p_l1854_9627dafb4c_1947)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1949 = local_t2p_l1852_16a853ecf2_1940
                            value_1950 = _Cell(value_1949)
                            _stmt_stack[-1].append(value_1950)
                            value_1951 = local_t2p_l1853_8f5ffdd6e7_1943
                            value_1952 = _Cell(value_1951)
                            _stmt_stack[-1].append(value_1952)
                            value_1953 = local_t2p_l1854_9627dafb4c_1947
                            value_1954 = _Cell(value_1953)
                            _stmt_stack[-1].append(value_1954)
                            value_1955 = _Cell(True)
                            _stmt_stack[-1].append(value_1955)
                            value_1956 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_1950, value_1952, value_1954, value_1955)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1957 = local_t2p_l1854_9627dafb4c_1947
                        value_1958 = value_1957
                    value_1959 = _roots.keep(value_1958)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1960 = local_t2p_l1734_7752b93034_3.get()
                        local_t2p_l1855_109a78123b_1960 = value_1960
                        _roots.scopes[-1].append(local_t2p_l1855_109a78123b_1960)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1962 = local_t2p_l1855_109a78123b_1960
                        value_1963 = _Cell(value_1962)
                        _stmt_stack[-1].append(value_1963)
                        value_1964 = "markDirty"
                        value_1965 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1964,))
                        _stmt_stack[-1].append(value_1965)
                        value_1966 = _Cell(value_1965)
                        _stmt_stack[-1].append(value_1966)
                        value_1967 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_1963, value_1966)
                        _stmt_stack[-1].append(value_1967)
                        local_t2p_l1856_7b4f91d086_1967 = value_1967
                        _roots.scopes[-1].append(local_t2p_l1856_7b4f91d086_1967)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1969 = local_t2p_l1855_109a78123b_1960
                        value_1970 = _Cell(value_1969)
                        _stmt_stack[-1].append(value_1970)
                        value_1971 = local_t2p_l1856_7b4f91d086_1967
                        value_1972 = _Cell(value_1971)
                        _stmt_stack[-1].append(value_1972)
                        value_1973 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_1970, value_1972)
                        _stmt_stack[-1].append(value_1973)
                        local_t2p_l1857_e754516cbe_1973 = value_1973
                        _roots.scopes[-1].append(local_t2p_l1857_e754516cbe_1973)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1975 = local_t2p_l1857_e754516cbe_1973
                    value_1976 = _Cell(value_1975)
                    _stmt_stack[-1].append(value_1976)
                    value_1977 = local_t2p_l1855_109a78123b_1960
                    value_1978 = _Cell(value_1977)
                    _stmt_stack[-1].append(value_1978)
                    value_1979 = local_t2p_l1856_7b4f91d086_1967
                    value_1980 = _Cell(value_1979)
                    _stmt_stack[-1].append(value_1980)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1981 = local_t2p_l1735_548abfbf50_4.get()
                            _stmt_stack[-1].append(value_1981)
                            value_1982 = _Cell(value_1981)
                            _stmt_stack[-1].append(value_1982)
                            value_1983 = _Cell("name")
                            _stmt_stack[-1].append(value_1983)
                            value_1984 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1982, value_1983)
                            _stmt_stack[-1].append(value_1984)
                            value_1985 = _Cell(value_1984)
                            _stmt_stack[-1].append(value_1985)
                            value_1986 = local_t2p_l1737_c8d83a8490_9.get()
                            _stmt_stack[-1].append(value_1986)
                            value_1987 = _Cell(value_1986)
                            _stmt_stack[-1].append(value_1987)
                            value_1988 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1987)
                            _stmt_stack[-1].append(value_1988)
                            value_1989 = _Cell(value_1988)
                            _stmt_stack[-1].append(value_1989)
                            value_1990 = _roots.keep(_Vector([value_1985, value_1989], 2))
                            local_t2p_l1858_9f52d502c9_1990 = _roots.bind(_Cell(value_1990))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1992 = _roots.keep(local_t2p_l1858_9f52d502c9_1990)
                        value_1993 = value_1992
                    value_1994 = _Cell(value_1993)
                    _stmt_stack[-1].append(value_1994)
                    value_1995 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_1976, value_1978, value_1980, value_1994)
                    _stmt_stack[-1].append(value_1995)
                    value_1996 = value_1995
            except (_Return, _Thrown) as _stmt_error:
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
                value_1997 = local_t2p_l1735_548abfbf50_4.get()
                _stmt_stack[-1].append(value_1997)
                value_1998 = _Cell(value_1997)
                _stmt_stack[-1].append(value_1998)
                value_1999 = _Cell("children")
                _stmt_stack[-1].append(value_1999)
                value_2000 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_1998, value_1999)
                _stmt_stack[-1].append(value_2000)
                value_2001 = _Cell(value_2000)
                _stmt_stack[-1].append(value_2001)
                value_2002 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_2001)
                if value_2002:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2003 = _Cell("declarations")
                            _stmt_stack[-1].append(value_2003)
                            value_2004 = _Cell(False)
                            _stmt_stack[-1].append(value_2004)
                            value_2005 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_2003, value_2004)
                            _stmt_stack[-1].append(value_2005)
                            local_t2p_l1859_4515f94886_2005 = _roots.bind(_Cell(value_2005))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2007 = local_t2p_l1859_4515f94886_2005.get()
                            _stmt_stack[-1].append(value_2007)
                            value_2008 = _Cell(value_2007)
                            _stmt_stack[-1].append(value_2008)
                            with _roots.heap.scope_context:
                                try:
                                    value_2009 = _Vector([], 0)
                                    local_t2p_l1860_88df748d5e_2009 = _roots.bind(_Cell(value_2009))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_2011 = _roots.keep(local_t2p_l1860_88df748d5e_2009)
                                value_2012 = value_2011
                            value_2013 = _Cell(value_2012)
                            _stmt_stack[-1].append(value_2013)
                            value_2014 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_2013)
                            _stmt_stack[-1].append(value_2014)
                            value_2015 = _Cell(value_2014)
                            _stmt_stack[-1].append(value_2015)
                            value_2016 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2008, value_2015)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_2017 = _Cell("Object")
                                            _stmt_stack[-1].append(value_2017)
                                            value_2018 = _Cell(True)
                                            _stmt_stack[-1].append(value_2018)
                                            value_2019 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_2017, value_2018)
                                            _stmt_stack[-1].append(value_2019)
                                            local_t2p_l1861_7f3083a11d_2019 = value_2019
                                            _roots.scopes[-1].append(local_t2p_l1861_7f3083a11d_2019)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_2021 = local_t2p_l1861_7f3083a11d_2019
                                            value_2022 = _Cell(value_2021)
                                            _stmt_stack[-1].append(value_2022)
                                            value_2023 = "entries"
                                            value_2024 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2023,))
                                            _stmt_stack[-1].append(value_2024)
                                            value_2025 = _Cell(value_2024)
                                            _stmt_stack[-1].append(value_2025)
                                            value_2026 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_2022, value_2025)
                                            _stmt_stack[-1].append(value_2026)
                                            local_t2p_l1862_6ea945241b_2026 = value_2026
                                            _roots.scopes[-1].append(local_t2p_l1862_6ea945241b_2026)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_2028 = local_t2p_l1861_7f3083a11d_2019
                                            value_2029 = _Cell(value_2028)
                                            _stmt_stack[-1].append(value_2029)
                                            value_2030 = local_t2p_l1862_6ea945241b_2026
                                            value_2031 = _Cell(value_2030)
                                            _stmt_stack[-1].append(value_2031)
                                            value_2032 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_2029, value_2031)
                                            _stmt_stack[-1].append(value_2032)
                                            local_t2p_l1863_e76151f006_2032 = value_2032
                                            _roots.scopes[-1].append(local_t2p_l1863_e76151f006_2032)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_2034 = local_t2p_l1863_e76151f006_2032
                                        value_2035 = _Cell(value_2034)
                                        _stmt_stack[-1].append(value_2035)
                                        value_2036 = local_t2p_l1861_7f3083a11d_2019
                                        value_2037 = _Cell(value_2036)
                                        _stmt_stack[-1].append(value_2037)
                                        value_2038 = local_t2p_l1862_6ea945241b_2026
                                        value_2039 = _Cell(value_2038)
                                        _stmt_stack[-1].append(value_2039)
                                        def value_2040():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_2041 = local_t2p_l1735_548abfbf50_4.get()
                                                    _stmt_stack[-1].append(value_2041)
                                                    value_2042 = _Cell(value_2041)
                                                    _stmt_stack[-1].append(value_2042)
                                                    value_2043 = _Cell("children")
                                                    _stmt_stack[-1].append(value_2043)
                                                    value_2044 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_2042, value_2043)
                                                    _stmt_stack[-1].append(value_2044)
                                                    value_2045 = _Cell(value_2044)
                                                    _stmt_stack[-1].append(value_2045)
                                                    value_2046 = _roots.keep(_Vector([value_2045], 1))
                                                    local_t2p_l1864_a067946e3c_2046 = _roots.bind(_Cell(value_2046))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_2048 = _roots.keep(local_t2p_l1864_a067946e3c_2046)
                                                value_2049 = value_2048
                                            return value_2049
                                        value_2050 = _roots.keep(value_2040())
                                        value_2051 = _Cell(value_2050)
                                        _stmt_stack[-1].append(value_2051)
                                        value_2052 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_2035, value_2037, value_2039, value_2051)
                                        _stmt_stack[-1].append(value_2052)
                                        value_2053 = value_2052
                                    value_2054 = _Cell(value_2053)
                                    _stmt_stack[-1].append(value_2054)
                                    value_2055 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_2054)
                                    _stmt_stack[-1].append(value_2055)
                                    local_t2p_l1865_3054ec7dc7_2055 = _roots.bind(_Cell(value_2055))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_2057 = local_t2p_l1865_3054ec7dc7_2055.get()
                                    _stmt_stack[-1].append(value_2057)
                                    value_2058 = _Cell(value_2057)
                                    _stmt_stack[-1].append(value_2058)
                                    value_2059 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_2059)
                                    value_2060 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_2058, value_2059)
                                    local_t2p_l1866_e0aae943ee_2060 = value_2060
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_2062 = None
                                    try:
                                        try:
                                            def value_2064():
                                                nonlocal local_t2p_l1866_e0aae943ee_2060
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_2065 = local_t2p_l1866_e0aae943ee_2060
                                                            value_2066 = value_2065 >= 0.0
                                                            value_2067 = value_2066
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_2067:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_2068 = local_t2p_l1865_3054ec7dc7_2055.get()
                                                                    _stmt_stack[-1].append(value_2068)
                                                                    value_2069 = _Cell(value_2068)
                                                                    _stmt_stack[-1].append(value_2069)
                                                                    value_2070 = local_t2p_l1866_e0aae943ee_2060
                                                                    value_2071 = _Cell(value_2070)
                                                                    _stmt_stack[-1].append(value_2071)
                                                                    value_2072 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_2069, value_2071)
                                                                    _stmt_stack[-1].append(value_2072)
                                                                    value_2073 = _Cell(value_2072)
                                                                    _stmt_stack[-1].append(value_2073)
                                                                    value_2074 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_2073)
                                                                    _stmt_stack[-1].append(value_2074)
                                                                    local_t2p_l1867_e9ac9d80de_2074 = _roots.bind(_Cell(value_2074))
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l1868_f25c87dba6_2075 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_2077 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_2079 = local_t2p_l1867_e9ac9d80de_2074.get()
                                                                                        _stmt_stack[-1].append(value_2079)
                                                                                        value_2080 = _Cell(value_2079)
                                                                                        _stmt_stack[-1].append(value_2080)
                                                                                        value_2081 = _Cell(0.0)
                                                                                        _stmt_stack[-1].append(value_2081)
                                                                                        value_2082 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_2080, value_2081)
                                                                                        _stmt_stack[-1].append(value_2082)
                                                                                        value_2083 = _Cell(value_2082)
                                                                                        _stmt_stack[-1].append(value_2083)
                                                                                        value_2084 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_2083)
                                                                                        local_t2p_l1868_f25c87dba6_2075.value = value_2084
                                                                                except _Thrown as value_2078:
                                                                                    if value_2078.type_key == "_exception_1aae260824799b":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l1869_cfd063d77a_2084 = _roots.bind(_Cell(value_2078.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2086 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_2088():
                                                                                                            nonlocal local_t2p_l1866_e0aae943ee_2060
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2089 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_2091 = local_t2p_l1867_e9ac9d80de_2074.get()
                                                                                                                            _stmt_stack[-1].append(value_2091)
                                                                                                                            value_2092 = _Cell(value_2091)
                                                                                                                            _stmt_stack[-1].append(value_2092)
                                                                                                                            value_2093 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_2092)
                                                                                                                    except _Thrown as value_2090:
                                                                                                                        if value_2090.type_key == "_exception_1aae260824799b":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l1870_dd6130e573_2093 = _roots.bind(_Cell(value_2090.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_2090:
                                                                                                                    value_2089 = value_2090
                                                                                                                if not isinstance(value_2089, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_2089):
                                                                                                                            pass
                                                                                                                    except BaseException as value_2090:
                                                                                                                        value_2089 = value_2090
                                                                                                                if value_2089 is not None:
                                                                                                                    raise value_2089
                                                                                                        value_2088()
                                                                                                    except _Thrown as value_2087:
                                                                                                        if value_2087.type_key == "_exception_1aae260824799b":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l1871_31683406bd_2094 = _roots.bind(_Cell(value_2087.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_2087:
                                                                                                    value_2086 = value_2087
                                                                                                if not isinstance(value_2086, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_2086):
                                                                                                            pass
                                                                                                    except BaseException as value_2087:
                                                                                                        value_2086 = value_2087
                                                                                                if value_2086 is not None:
                                                                                                    raise value_2086
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2096 = local_t2p_l1869_cfd063d77a_2084.get()
                                                                                                _stmt_stack[-1].append(value_2096)
                                                                                                raise _Thrown("_exception_1aae260824799b", value_2096, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_2078:
                                                                                value_2077 = value_2078
                                                                            if not isinstance(value_2077, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_2077):
                                                                                        pass
                                                                                except BaseException as value_2078:
                                                                                    value_2077 = value_2078
                                                                            if value_2077 is not None:
                                                                                raise value_2077
                                                                        value_2097 = local_t2p_l1868_f25c87dba6_2075.get()
                                                                        value_2098 = _roots.keep(value_2097)
                                                                    local_t2p_l1872_ea13bd2ce0_2098 = value_2098
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l1873_5d89422a0c_2099 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_2101 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_2103 = local_t2p_l1867_e9ac9d80de_2074.get()
                                                                                        _stmt_stack[-1].append(value_2103)
                                                                                        value_2104 = _Cell(value_2103)
                                                                                        _stmt_stack[-1].append(value_2104)
                                                                                        value_2105 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_2105)
                                                                                        value_2106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_2104, value_2105)
                                                                                        _stmt_stack[-1].append(value_2106)
                                                                                        local_t2p_l1873_5d89422a0c_2099.value = value_2106
                                                                                except _Thrown as value_2102:
                                                                                    if value_2102.type_key == "_exception_1aae260824799b":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l1874_3c5f62cc84_2106 = _roots.bind(_Cell(value_2102.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2108 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_2110():
                                                                                                            nonlocal local_t2p_l1866_e0aae943ee_2060, local_t2p_l1872_ea13bd2ce0_2098
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2111 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_2113 = local_t2p_l1867_e9ac9d80de_2074.get()
                                                                                                                            _stmt_stack[-1].append(value_2113)
                                                                                                                            value_2114 = _Cell(value_2113)
                                                                                                                            _stmt_stack[-1].append(value_2114)
                                                                                                                            value_2115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_2114)
                                                                                                                    except _Thrown as value_2112:
                                                                                                                        if value_2112.type_key == "_exception_1aae260824799b":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l1875_b917b22da8_2115 = _roots.bind(_Cell(value_2112.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_2112:
                                                                                                                    value_2111 = value_2112
                                                                                                                if not isinstance(value_2111, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_2111):
                                                                                                                            pass
                                                                                                                    except BaseException as value_2112:
                                                                                                                        value_2111 = value_2112
                                                                                                                if value_2111 is not None:
                                                                                                                    raise value_2111
                                                                                                        value_2110()
                                                                                                    except _Thrown as value_2109:
                                                                                                        if value_2109.type_key == "_exception_1aae260824799b":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l1876_600a8ef9d1_2116 = _roots.bind(_Cell(value_2109.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_2109:
                                                                                                    value_2108 = value_2109
                                                                                                if not isinstance(value_2108, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_2108):
                                                                                                            pass
                                                                                                    except BaseException as value_2109:
                                                                                                        value_2108 = value_2109
                                                                                                if value_2108 is not None:
                                                                                                    raise value_2108
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2118 = local_t2p_l1874_3c5f62cc84_2106.get()
                                                                                                _stmt_stack[-1].append(value_2118)
                                                                                                raise _Thrown("_exception_1aae260824799b", value_2118, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_2102:
                                                                                value_2101 = value_2102
                                                                            if not isinstance(value_2101, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_2101):
                                                                                        pass
                                                                                except BaseException as value_2102:
                                                                                    value_2101 = value_2102
                                                                            if value_2101 is not None:
                                                                                raise value_2101
                                                                        value_2119 = local_t2p_l1873_5d89422a0c_2099.get()
                                                                        _stmt_stack[-1].append(value_2119)
                                                                        value_2120 = value_2119
                                                                    local_t2p_l1877_7db9bedb31_2120 = value_2120
                                                                    _roots.scopes[-1].append(local_t2p_l1877_7db9bedb31_2120)
                                                                with _roots.heap.statement_context:
                                                                    value_2122 = local_t2p_l1867_e9ac9d80de_2074.get()
                                                                    _stmt_stack[-1].append(value_2122)
                                                                    value_2123 = _Cell(value_2122)
                                                                    _stmt_stack[-1].append(value_2123)
                                                                    value_2124 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_2124)
                                                                    value_2125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_2123, value_2124)
                                                                with _roots.heap.statement_context:
                                                                    value_2126 = _Cell("childRec")
                                                                    _stmt_stack[-1].append(value_2126)
                                                                    value_2127 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_2127)
                                                                    value_2128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_2126, value_2127)
                                                                    _stmt_stack[-1].append(value_2128)
                                                                    local_t2p_l1878_8fe7fe1461_2128 = value_2128
                                                                    _roots.scopes[-1].append(local_t2p_l1878_8fe7fe1461_2128)
                                                                with _roots.heap.statement_context:
                                                                    value_2130 = local_t2p_l1878_8fe7fe1461_2128
                                                                    value_2131 = _Cell(value_2130)
                                                                    _stmt_stack[-1].append(value_2131)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_2132 = local_t2p_l1734_7752b93034_3.get()
                                                                            local_t2p_l1879_d1454baf46_2132 = value_2132
                                                                            _roots.scopes[-1].append(local_t2p_l1879_d1454baf46_2132)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_2134 = local_t2p_l1879_d1454baf46_2132
                                                                            value_2135 = _Cell(value_2134)
                                                                            _stmt_stack[-1].append(value_2135)
                                                                            value_2136 = "record"
                                                                            value_2137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2136,))
                                                                            _stmt_stack[-1].append(value_2137)
                                                                            value_2138 = _Cell(value_2137)
                                                                            _stmt_stack[-1].append(value_2138)
                                                                            value_2139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_2135, value_2138)
                                                                            _stmt_stack[-1].append(value_2139)
                                                                            local_t2p_l1880_657ac10569_2139 = value_2139
                                                                            _roots.scopes[-1].append(local_t2p_l1880_657ac10569_2139)
                                                                        with _roots.heap.statement_context:
                                                                            value_2141 = local_t2p_l1879_d1454baf46_2132
                                                                            value_2142 = _Cell(value_2141)
                                                                            _stmt_stack[-1].append(value_2142)
                                                                            value_2143 = local_t2p_l1880_657ac10569_2139
                                                                            value_2144 = _Cell(value_2143)
                                                                            _stmt_stack[-1].append(value_2144)
                                                                            value_2145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_2142, value_2144)
                                                                            _stmt_stack[-1].append(value_2145)
                                                                            local_t2p_l1881_7b0c7ba553_2145 = value_2145
                                                                            _roots.scopes[-1].append(local_t2p_l1881_7b0c7ba553_2145)
                                                                        value_2147 = local_t2p_l1881_7b0c7ba553_2145
                                                                        value_2148 = _Cell(value_2147)
                                                                        _stmt_stack[-1].append(value_2148)
                                                                        value_2149 = local_t2p_l1879_d1454baf46_2132
                                                                        value_2150 = _Cell(value_2149)
                                                                        _stmt_stack[-1].append(value_2150)
                                                                        value_2151 = local_t2p_l1880_657ac10569_2139
                                                                        value_2152 = _Cell(value_2151)
                                                                        _stmt_stack[-1].append(value_2152)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_2153 = local_t2p_l1872_ea13bd2ce0_2098
                                                                                value_2154 = value_2153
                                                                                value_2155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2154,))
                                                                                value_2156 = _Cell(value_2155)
                                                                                value_2157 = _Vector([value_2156], 1)
                                                                                local_t2p_l1882_24408d83c1_2157 = _roots.bind(_Cell(value_2157))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_2159 = _roots.keep(local_t2p_l1882_24408d83c1_2157)
                                                                            value_2160 = value_2159
                                                                        value_2161 = _Cell(value_2160)
                                                                        _stmt_stack[-1].append(value_2161)
                                                                        value_2162 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_2148, value_2150, value_2152, value_2161)
                                                                        _stmt_stack[-1].append(value_2162)
                                                                        value_2163 = value_2162
                                                                    value_2164 = _Cell(value_2163)
                                                                    _stmt_stack[-1].append(value_2164)
                                                                    value_2165 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2131, value_2164)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2166 = local_t2p_l1878_8fe7fe1461_2128
                                                                            value_2167 = _Cell(value_2166)
                                                                            _stmt_stack[-1].append(value_2167)
                                                                            value_2168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2167)
                                                                            _stmt_stack[-1].append(value_2168)
                                                                            local_t2p_l1883_7eedaf20ca_2168 = value_2168
                                                                            _roots.scopes[-1].append(local_t2p_l1883_7eedaf20ca_2168)
                                                                        try:
                                                                            value_2170 = "spec"
                                                                            value_2171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2170,))
                                                                            local_t2p_l1884_e2935acd67_2171 = value_2171
                                                                            _roots.scopes[-1].append(local_t2p_l1884_e2935acd67_2171)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_2173 = local_t2p_l1877_7db9bedb31_2120
                                                                                local_t2p_l1885_76ecdb8310_2173 = value_2173
                                                                                _roots.scopes[-1].append(local_t2p_l1885_76ecdb8310_2173)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_2175 = local_t2p_l1883_7eedaf20ca_2168
                                                                                value_2176 = _Cell(value_2175)
                                                                                _stmt_stack[-1].append(value_2176)
                                                                                value_2177 = local_t2p_l1884_e2935acd67_2171
                                                                                value_2178 = _Cell(value_2177)
                                                                                _stmt_stack[-1].append(value_2178)
                                                                                value_2179 = local_t2p_l1885_76ecdb8310_2173
                                                                                value_2180 = _Cell(value_2179)
                                                                                _stmt_stack[-1].append(value_2180)
                                                                                value_2181 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_2181)
                                                                                value_2182 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_2176, value_2178, value_2180, value_2181)
                                                                            value_2183 = local_t2p_l1885_76ecdb8310_2173
                                                                            value_2184 = value_2183
                                                                        value_2185 = _roots.keep(value_2184)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2186 = local_t2p_l1878_8fe7fe1461_2128
                                                                            value_2187 = _Cell(value_2186)
                                                                            _stmt_stack[-1].append(value_2187)
                                                                            value_2188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2187)
                                                                            _stmt_stack[-1].append(value_2188)
                                                                            local_t2p_l1886_7ac3c057ab_2188 = value_2188
                                                                            _roots.scopes[-1].append(local_t2p_l1886_7ac3c057ab_2188)
                                                                        try:
                                                                            value_2190 = "declaredBy"
                                                                            value_2191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2190,))
                                                                            local_t2p_l1887_e8d24eeff2_2191 = value_2191
                                                                            _roots.scopes[-1].append(local_t2p_l1887_e8d24eeff2_2191)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_2193 = local_t2p_l1735_548abfbf50_4.get()
                                                                                _stmt_stack[-1].append(value_2193)
                                                                                value_2194 = _Cell(value_2193)
                                                                                _stmt_stack[-1].append(value_2194)
                                                                                value_2195 = _Cell("name")
                                                                                _stmt_stack[-1].append(value_2195)
                                                                                value_2196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_2194, value_2195)
                                                                                _stmt_stack[-1].append(value_2196)
                                                                                value_2197 = _Cell(value_2196)
                                                                                _stmt_stack[-1].append(value_2197)
                                                                                value_2198 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_2197)
                                                                                value_2199 = "an entry in \"" + value_2198
                                                                                value_2200 = local_t2p_l1735_548abfbf50_4.get()
                                                                                _stmt_stack[-1].append(value_2200)
                                                                                value_2201 = _Cell(value_2200)
                                                                                _stmt_stack[-1].append(value_2201)
                                                                                value_2202 = _Cell("registrant")
                                                                                _stmt_stack[-1].append(value_2202)
                                                                                value_2203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_2201, value_2202)
                                                                                _stmt_stack[-1].append(value_2203)
                                                                                value_2204 = _Cell(value_2203)
                                                                                _stmt_stack[-1].append(value_2204)
                                                                                value_2205 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_2204)
                                                                                if value_2205:
                                                                                    value_2207 = local_t2p_l1735_548abfbf50_4.get()
                                                                                    _stmt_stack[-1].append(value_2207)
                                                                                    value_2208 = _Cell(value_2207)
                                                                                    _stmt_stack[-1].append(value_2208)
                                                                                    value_2209 = _Cell("registrant")
                                                                                    _stmt_stack[-1].append(value_2209)
                                                                                    value_2210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_2208, value_2209)
                                                                                    _stmt_stack[-1].append(value_2210)
                                                                                    value_2211 = _Cell(value_2210)
                                                                                    _stmt_stack[-1].append(value_2211)
                                                                                    value_2212 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_2211)
                                                                                    value_2213 = value_2212 + ")"
                                                                                    value_2214 = " (" + value_2213
                                                                                    value_2206 = value_2214
                                                                                else:
                                                                                    value_2206 = ""
                                                                                value_2215 = value_2206 + ""
                                                                                value_2216 = "\"" + value_2215
                                                                                value_2217 = value_2199 + value_2216
                                                                                value_2218 = value_2217
                                                                                value_2219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2218,))
                                                                                _stmt_stack[-1].append(value_2219)
                                                                                local_t2p_l1888_4a70e2bfc5_2219 = value_2219
                                                                                _roots.scopes[-1].append(local_t2p_l1888_4a70e2bfc5_2219)
                                                                            with _roots.heap.statement_context:
                                                                                value_2221 = local_t2p_l1886_7ac3c057ab_2188
                                                                                value_2222 = _Cell(value_2221)
                                                                                _stmt_stack[-1].append(value_2222)
                                                                                value_2223 = local_t2p_l1887_e8d24eeff2_2191
                                                                                value_2224 = _Cell(value_2223)
                                                                                _stmt_stack[-1].append(value_2224)
                                                                                value_2225 = local_t2p_l1888_4a70e2bfc5_2219
                                                                                value_2226 = _Cell(value_2225)
                                                                                _stmt_stack[-1].append(value_2226)
                                                                                value_2227 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_2227)
                                                                                value_2228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_2222, value_2224, value_2226, value_2227)
                                                                            value_2229 = local_t2p_l1888_4a70e2bfc5_2219
                                                                            value_2230 = value_2229
                                                                        value_2231 = _roots.keep(value_2230)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2232 = local_t2p_l1878_8fe7fe1461_2128
                                                                            value_2233 = _Cell(value_2232)
                                                                            _stmt_stack[-1].append(value_2233)
                                                                            value_2234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2233)
                                                                            _stmt_stack[-1].append(value_2234)
                                                                            local_t2p_l1889_15e4a43fb1_2234 = value_2234
                                                                            _roots.scopes[-1].append(local_t2p_l1889_15e4a43fb1_2234)
                                                                        try:
                                                                            value_2236 = "parent"
                                                                            value_2237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2236,))
                                                                            local_t2p_l1890_ed09ee3299_2237 = value_2237
                                                                            _roots.scopes[-1].append(local_t2p_l1890_ed09ee3299_2237)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_2239 = local_t2p_l1735_548abfbf50_4.get()
                                                                                _stmt_stack[-1].append(value_2239)
                                                                                value_2240 = _Cell(value_2239)
                                                                                _stmt_stack[-1].append(value_2240)
                                                                                value_2241 = _Cell("name")
                                                                                _stmt_stack[-1].append(value_2241)
                                                                                value_2242 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_2240, value_2241)
                                                                                _stmt_stack[-1].append(value_2242)
                                                                                local_t2p_l1891_a5f4bf42ff_2242 = value_2242
                                                                                _roots.scopes[-1].append(local_t2p_l1891_a5f4bf42ff_2242)
                                                                            with _roots.heap.statement_context:
                                                                                value_2244 = local_t2p_l1889_15e4a43fb1_2234
                                                                                value_2245 = _Cell(value_2244)
                                                                                _stmt_stack[-1].append(value_2245)
                                                                                value_2246 = local_t2p_l1890_ed09ee3299_2237
                                                                                value_2247 = _Cell(value_2246)
                                                                                _stmt_stack[-1].append(value_2247)
                                                                                value_2248 = local_t2p_l1891_a5f4bf42ff_2242
                                                                                value_2249 = _Cell(value_2248)
                                                                                _stmt_stack[-1].append(value_2249)
                                                                                value_2250 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_2250)
                                                                                value_2251 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_2245, value_2247, value_2249, value_2250)
                                                                            value_2252 = local_t2p_l1891_a5f4bf42ff_2242
                                                                            value_2253 = value_2252
                                                                        value_2254 = _roots.keep(value_2253)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2255 = local_t2p_l1878_8fe7fe1461_2128
                                                                            value_2256 = _Cell(value_2255)
                                                                            _stmt_stack[-1].append(value_2256)
                                                                            value_2257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2256)
                                                                            _stmt_stack[-1].append(value_2257)
                                                                            local_t2p_l1892_7e834fefd5_2257 = value_2257
                                                                            _roots.scopes[-1].append(local_t2p_l1892_7e834fefd5_2257)
                                                                        try:
                                                                            value_2259 = "declarationEpoch"
                                                                            value_2260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2259,))
                                                                            local_t2p_l1893_8b144a1ce0_2260 = value_2260
                                                                            _roots.scopes[-1].append(local_t2p_l1893_8b144a1ce0_2260)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_2262 = local_t2p_l1892_7e834fefd5_2257
                                                                                value_2263 = _Cell(value_2262)
                                                                                _stmt_stack[-1].append(value_2263)
                                                                                value_2264 = local_t2p_l1893_8b144a1ce0_2260
                                                                                value_2265 = _Cell(value_2264)
                                                                                _stmt_stack[-1].append(value_2265)
                                                                                value_2266 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_2263, value_2265)
                                                                                _stmt_stack[-1].append(value_2266)
                                                                                local_t2p_l1894_2c10ac8920_2266 = value_2266
                                                                                _roots.scopes[-1].append(local_t2p_l1894_2c10ac8920_2266)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_2268 = local_t2p_l1894_2c10ac8920_2266
                                                                                    value_2269 = _Cell(value_2268)
                                                                                    _stmt_stack[-1].append(value_2269)
                                                                                    value_2270 = 1.0
                                                                                    value_2271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_2270,))
                                                                                    _stmt_stack[-1].append(value_2271)
                                                                                    value_2272 = _Cell(value_2271)
                                                                                    _stmt_stack[-1].append(value_2272)
                                                                                    value_2273 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_2269, value_2272)
                                                                                    _stmt_stack[-1].append(value_2273)
                                                                                    local_t2p_l1895_7046e2934f_2273 = value_2273
                                                                                    _roots.scopes[-1].append(local_t2p_l1895_7046e2934f_2273)
                                                                                with _roots.heap.statement_context:
                                                                                    value_2275 = local_t2p_l1892_7e834fefd5_2257
                                                                                    value_2276 = _Cell(value_2275)
                                                                                    _stmt_stack[-1].append(value_2276)
                                                                                    value_2277 = local_t2p_l1893_8b144a1ce0_2260
                                                                                    value_2278 = _Cell(value_2277)
                                                                                    _stmt_stack[-1].append(value_2278)
                                                                                    value_2279 = local_t2p_l1895_7046e2934f_2273
                                                                                    value_2280 = _Cell(value_2279)
                                                                                    _stmt_stack[-1].append(value_2280)
                                                                                    value_2281 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_2281)
                                                                                    value_2282 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_2276, value_2278, value_2280, value_2281)
                                                                                value_2283 = local_t2p_l1895_7046e2934f_2273
                                                                                value_2284 = value_2283
                                                                            value_2285 = _roots.keep(value_2284)
                                                                        value_2286 = _roots.keep(value_2285)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2287 = local_t2p_l1859_4515f94886_2005.get()
                                                                            _stmt_stack[-1].append(value_2287)
                                                                            value_2288 = _Cell(value_2287)
                                                                            _stmt_stack[-1].append(value_2288)
                                                                            value_2289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2288)
                                                                            _stmt_stack[-1].append(value_2289)
                                                                            local_t2p_l1896_d8e19aa529_2289 = value_2289
                                                                            _roots.scopes[-1].append(local_t2p_l1896_d8e19aa529_2289)
                                                                        with _roots.heap.statement_context:
                                                                            value_2291 = local_t2p_l1896_d8e19aa529_2289
                                                                            value_2292 = _Cell(value_2291)
                                                                            _stmt_stack[-1].append(value_2292)
                                                                            value_2293 = "push"
                                                                            value_2294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2293,))
                                                                            _stmt_stack[-1].append(value_2294)
                                                                            value_2295 = _Cell(value_2294)
                                                                            _stmt_stack[-1].append(value_2295)
                                                                            value_2296 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_2292, value_2295)
                                                                            _stmt_stack[-1].append(value_2296)
                                                                            local_t2p_l1897_b3d2fb176d_2296 = value_2296
                                                                            _roots.scopes[-1].append(local_t2p_l1897_b3d2fb176d_2296)
                                                                        with _roots.heap.statement_context:
                                                                            value_2298 = local_t2p_l1896_d8e19aa529_2289
                                                                            value_2299 = _Cell(value_2298)
                                                                            _stmt_stack[-1].append(value_2299)
                                                                            value_2300 = local_t2p_l1897_b3d2fb176d_2296
                                                                            value_2301 = _Cell(value_2300)
                                                                            _stmt_stack[-1].append(value_2301)
                                                                            value_2302 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_2299, value_2301)
                                                                            _stmt_stack[-1].append(value_2302)
                                                                            local_t2p_l1898_567562dcd4_2302 = value_2302
                                                                            _roots.scopes[-1].append(local_t2p_l1898_567562dcd4_2302)
                                                                        value_2304 = local_t2p_l1898_567562dcd4_2302
                                                                        value_2305 = _Cell(value_2304)
                                                                        _stmt_stack[-1].append(value_2305)
                                                                        value_2306 = local_t2p_l1896_d8e19aa529_2289
                                                                        value_2307 = _Cell(value_2306)
                                                                        _stmt_stack[-1].append(value_2307)
                                                                        value_2308 = local_t2p_l1897_b3d2fb176d_2296
                                                                        value_2309 = _Cell(value_2308)
                                                                        _stmt_stack[-1].append(value_2309)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_2310 = local_t2p_l1872_ea13bd2ce0_2098
                                                                                        value_2311 = value_2310
                                                                                        value_2312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2311,))
                                                                                        _stmt_stack[-1].append(value_2312)
                                                                                        value_2313 = _Cell(value_2312)
                                                                                        _stmt_stack[-1].append(value_2313)
                                                                                        value_2314 = local_t2p_l1878_8fe7fe1461_2128
                                                                                        value_2315 = _Cell(value_2314)
                                                                                        _stmt_stack[-1].append(value_2315)
                                                                                        value_2316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2315)
                                                                                        _stmt_stack[-1].append(value_2316)
                                                                                        value_2317 = _Cell(value_2316)
                                                                                        _stmt_stack[-1].append(value_2317)
                                                                                        value_2318 = _roots.keep(_Vector([value_2313, value_2317], 2))
                                                                                        local_t2p_l1899_e0223ac5aa_2318 = _roots.bind(_Cell(value_2318))
                                                                                    value_2320 = _roots.keep(local_t2p_l1899_e0223ac5aa_2318)
                                                                                    value_2321 = value_2320
                                                                                value_2322 = _Cell(value_2321)
                                                                                _stmt_stack[-1].append(value_2322)
                                                                                value_2323 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_2322)
                                                                                _stmt_stack[-1].append(value_2323)
                                                                                value_2324 = _Cell(value_2323)
                                                                                _stmt_stack[-1].append(value_2324)
                                                                                value_2325 = _roots.keep(_Vector([value_2324], 1))
                                                                                local_t2p_l1900_6b9eb2f883_2325 = _roots.bind(_Cell(value_2325))
                                                                            value_2327 = _roots.keep(local_t2p_l1900_6b9eb2f883_2325)
                                                                            value_2328 = value_2327
                                                                        value_2329 = _Cell(value_2328)
                                                                        _stmt_stack[-1].append(value_2329)
                                                                        value_2330 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_2305, value_2307, value_2309, value_2329)
                                                                        _stmt_stack[-1].append(value_2330)
                                                                        value_2331 = value_2330
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_2332 = local_t2p_l1865_3054ec7dc7_2055.get()
                                                                _stmt_stack[-1].append(value_2332)
                                                                value_2333 = _Cell(value_2332)
                                                                _stmt_stack[-1].append(value_2333)
                                                                value_2334 = local_t2p_l1866_e0aae943ee_2060
                                                                value_2335 = value_2334 + 1.0
                                                                value_2336 = _Cell(value_2335)
                                                                _stmt_stack[-1].append(value_2336)
                                                                value_2337 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_2333, value_2336)
                                                                local_t2p_l1866_e0aae943ee_2060 = value_2337
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_2064()
                                        except _Thrown as value_2063:
                                            if value_2063.type_key == "_exception_1aae260824799b":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1901_1e9e4abafe_2337 = _roots.bind(_Cell(value_2063.value))
                                                    with _roots.heap.statement_context:
                                                        value_2339 = None
                                                        try:
                                                            try:
                                                                def value_2341():
                                                                    nonlocal local_t2p_l1866_e0aae943ee_2060
                                                                    with _roots.heap.statement_context:
                                                                        value_2342 = local_t2p_l1865_3054ec7dc7_2055.get()
                                                                        _stmt_stack[-1].append(value_2342)
                                                                        value_2343 = _Cell(value_2342)
                                                                        _stmt_stack[-1].append(value_2343)
                                                                        value_2344 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_2343)
                                                                value_2341()
                                                            except _Thrown as value_2340:
                                                                if value_2340.type_key == "_exception_1aae260824799b":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1902_d8903ce474_2344 = _roots.bind(_Cell(value_2340.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_2340:
                                                            value_2339 = value_2340
                                                        if not isinstance(value_2339, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_2339):
                                                                    pass
                                                            except BaseException as value_2340:
                                                                value_2339 = value_2340
                                                        if value_2339 is not None:
                                                            raise value_2339
                                                    with _roots.heap.statement_context:
                                                        value_2346 = local_t2p_l1901_1e9e4abafe_2337.get()
                                                        _stmt_stack[-1].append(value_2346)
                                                        raise _Thrown("_exception_1aae260824799b", value_2346, True)
                                            else:
                                                raise
                                    except BaseException as value_2063:
                                        value_2062 = value_2063
                                    if not isinstance(value_2062, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_2062):
                                                def value_2347():
                                                    nonlocal local_t2p_l1866_e0aae943ee_2060
                                                    with _roots.heap.statement_context:
                                                        value_2348 = local_t2p_l1865_3054ec7dc7_2055.get()
                                                        _stmt_stack[-1].append(value_2348)
                                                        value_2349 = _Cell(value_2348)
                                                        _stmt_stack[-1].append(value_2349)
                                                        value_2350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_2349)
                                                value_2347()
                                        except BaseException as value_2063:
                                            value_2062 = value_2063
                                    if value_2062 is not None:
                                        raise value_2062
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_2351 = local_t2p_l1859_4515f94886_2005.get()
                                    _stmt_stack[-1].append(value_2351)
                                    value_2352 = _Cell(value_2351)
                                    _stmt_stack[-1].append(value_2352)
                                    value_2353 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2352)
                                    _stmt_stack[-1].append(value_2353)
                                    value_2354 = _Cell(value_2353)
                                    _stmt_stack[-1].append(value_2354)
                                    value_2355 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_2354)
                                    _stmt_stack[-1].append(value_2355)
                                    local_t2p_l1903_468bfb5cb5_2355 = _roots.bind(_Cell(value_2355))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_2357 = local_t2p_l1903_468bfb5cb5_2355.get()
                                    _stmt_stack[-1].append(value_2357)
                                    value_2358 = _Cell(value_2357)
                                    _stmt_stack[-1].append(value_2358)
                                    value_2359 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_2359)
                                    value_2360 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_2358, value_2359)
                                    local_t2p_l1904_b6d0284e8d_2360 = value_2360
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_2362 = None
                                    try:
                                        try:
                                            def value_2364():
                                                nonlocal local_t2p_l1904_b6d0284e8d_2360
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_2365 = local_t2p_l1904_b6d0284e8d_2360
                                                            value_2366 = value_2365 >= 0.0
                                                            value_2367 = value_2366
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_2367:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_2368 = local_t2p_l1903_468bfb5cb5_2355.get()
                                                                    _stmt_stack[-1].append(value_2368)
                                                                    value_2369 = _Cell(value_2368)
                                                                    _stmt_stack[-1].append(value_2369)
                                                                    value_2370 = local_t2p_l1904_b6d0284e8d_2360
                                                                    value_2371 = _Cell(value_2370)
                                                                    _stmt_stack[-1].append(value_2371)
                                                                    value_2372 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_2369, value_2371)
                                                                    _stmt_stack[-1].append(value_2372)
                                                                    value_2373 = _Cell(value_2372)
                                                                    _stmt_stack[-1].append(value_2373)
                                                                    value_2374 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_2373)
                                                                    _stmt_stack[-1].append(value_2374)
                                                                    local_t2p_l1905_5545156cf8_2374 = _roots.bind(_Cell(value_2374))
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l1906_a90da381cf_2375 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_2377 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_2379 = local_t2p_l1905_5545156cf8_2374.get()
                                                                                        _stmt_stack[-1].append(value_2379)
                                                                                        value_2380 = _Cell(value_2379)
                                                                                        _stmt_stack[-1].append(value_2380)
                                                                                        value_2381 = _Cell(0.0)
                                                                                        _stmt_stack[-1].append(value_2381)
                                                                                        value_2382 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_2380, value_2381)
                                                                                        _stmt_stack[-1].append(value_2382)
                                                                                        local_t2p_l1906_a90da381cf_2375.value = value_2382
                                                                                except _Thrown as value_2378:
                                                                                    if value_2378.type_key == "_exception_1aae260824799b":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l1907_0528553063_2382 = _roots.bind(_Cell(value_2378.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2384 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_2386():
                                                                                                            nonlocal local_t2p_l1904_b6d0284e8d_2360
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2387 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_2389 = local_t2p_l1905_5545156cf8_2374.get()
                                                                                                                            _stmt_stack[-1].append(value_2389)
                                                                                                                            value_2390 = _Cell(value_2389)
                                                                                                                            _stmt_stack[-1].append(value_2390)
                                                                                                                            value_2391 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_2390)
                                                                                                                    except _Thrown as value_2388:
                                                                                                                        if value_2388.type_key == "_exception_1aae260824799b":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l1908_5cafaa0419_2391 = _roots.bind(_Cell(value_2388.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_2388:
                                                                                                                    value_2387 = value_2388
                                                                                                                if not isinstance(value_2387, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_2387):
                                                                                                                            pass
                                                                                                                    except BaseException as value_2388:
                                                                                                                        value_2387 = value_2388
                                                                                                                if value_2387 is not None:
                                                                                                                    raise value_2387
                                                                                                        value_2386()
                                                                                                    except _Thrown as value_2385:
                                                                                                        if value_2385.type_key == "_exception_1aae260824799b":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l1909_ee6cc7fb0c_2392 = _roots.bind(_Cell(value_2385.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_2385:
                                                                                                    value_2384 = value_2385
                                                                                                if not isinstance(value_2384, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_2384):
                                                                                                            pass
                                                                                                    except BaseException as value_2385:
                                                                                                        value_2384 = value_2385
                                                                                                if value_2384 is not None:
                                                                                                    raise value_2384
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2394 = local_t2p_l1907_0528553063_2382.get()
                                                                                                _stmt_stack[-1].append(value_2394)
                                                                                                raise _Thrown("_exception_1aae260824799b", value_2394, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_2378:
                                                                                value_2377 = value_2378
                                                                            if not isinstance(value_2377, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_2377):
                                                                                        pass
                                                                                except BaseException as value_2378:
                                                                                    value_2377 = value_2378
                                                                            if value_2377 is not None:
                                                                                raise value_2377
                                                                        value_2395 = local_t2p_l1906_a90da381cf_2375.get()
                                                                        _stmt_stack[-1].append(value_2395)
                                                                        value_2396 = value_2395
                                                                    local_t2p_l1910_b534dde5ce_2396 = value_2396
                                                                    _roots.scopes[-1].append(local_t2p_l1910_b534dde5ce_2396)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l1911_b649cd1f4c_2397 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_2399 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_2401 = local_t2p_l1905_5545156cf8_2374.get()
                                                                                        _stmt_stack[-1].append(value_2401)
                                                                                        value_2402 = _Cell(value_2401)
                                                                                        _stmt_stack[-1].append(value_2402)
                                                                                        value_2403 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_2403)
                                                                                        value_2404 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_2402, value_2403)
                                                                                        _stmt_stack[-1].append(value_2404)
                                                                                        local_t2p_l1911_b649cd1f4c_2397.value = value_2404
                                                                                except _Thrown as value_2400:
                                                                                    if value_2400.type_key == "_exception_1aae260824799b":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l1912_3acad03da0_2404 = _roots.bind(_Cell(value_2400.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2406 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_2408():
                                                                                                            nonlocal local_t2p_l1904_b6d0284e8d_2360
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2409 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_2411 = local_t2p_l1905_5545156cf8_2374.get()
                                                                                                                            _stmt_stack[-1].append(value_2411)
                                                                                                                            value_2412 = _Cell(value_2411)
                                                                                                                            _stmt_stack[-1].append(value_2412)
                                                                                                                            value_2413 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_2412)
                                                                                                                    except _Thrown as value_2410:
                                                                                                                        if value_2410.type_key == "_exception_1aae260824799b":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l1913_c6d270a1f2_2413 = _roots.bind(_Cell(value_2410.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_2410:
                                                                                                                    value_2409 = value_2410
                                                                                                                if not isinstance(value_2409, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_2409):
                                                                                                                            pass
                                                                                                                    except BaseException as value_2410:
                                                                                                                        value_2409 = value_2410
                                                                                                                if value_2409 is not None:
                                                                                                                    raise value_2409
                                                                                                        value_2408()
                                                                                                    except _Thrown as value_2407:
                                                                                                        if value_2407.type_key == "_exception_1aae260824799b":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l1914_35bf4bfbae_2414 = _roots.bind(_Cell(value_2407.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_2407:
                                                                                                    value_2406 = value_2407
                                                                                                if not isinstance(value_2406, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_2406):
                                                                                                            pass
                                                                                                    except BaseException as value_2407:
                                                                                                        value_2406 = value_2407
                                                                                                if value_2406 is not None:
                                                                                                    raise value_2406
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2416 = local_t2p_l1912_3acad03da0_2404.get()
                                                                                                _stmt_stack[-1].append(value_2416)
                                                                                                raise _Thrown("_exception_1aae260824799b", value_2416, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_2400:
                                                                                value_2399 = value_2400
                                                                            if not isinstance(value_2399, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_2399):
                                                                                        pass
                                                                                except BaseException as value_2400:
                                                                                    value_2399 = value_2400
                                                                            if value_2399 is not None:
                                                                                raise value_2399
                                                                        value_2417 = local_t2p_l1911_b649cd1f4c_2397.get()
                                                                        _stmt_stack[-1].append(value_2417)
                                                                        value_2418 = value_2417
                                                                    local_t2p_l1915_3f4f0d543f_2418 = value_2418
                                                                    _roots.scopes[-1].append(local_t2p_l1915_3f4f0d543f_2418)
                                                                with _roots.heap.statement_context:
                                                                    value_2420 = local_t2p_l1905_5545156cf8_2374.get()
                                                                    _stmt_stack[-1].append(value_2420)
                                                                    value_2421 = _Cell(value_2420)
                                                                    _stmt_stack[-1].append(value_2421)
                                                                    value_2422 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_2422)
                                                                    value_2423 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_2421, value_2422)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_2424 = local_t2p_l1734_7752b93034_3.get()
                                                                            local_t2p_l1916_6e9684e532_2424 = value_2424
                                                                            _roots.scopes[-1].append(local_t2p_l1916_6e9684e532_2424)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_2426 = local_t2p_l1916_6e9684e532_2424
                                                                            value_2427 = _Cell(value_2426)
                                                                            _stmt_stack[-1].append(value_2427)
                                                                            value_2428 = "markDirty"
                                                                            value_2429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2428,))
                                                                            _stmt_stack[-1].append(value_2429)
                                                                            value_2430 = _Cell(value_2429)
                                                                            _stmt_stack[-1].append(value_2430)
                                                                            value_2431 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_2427, value_2430)
                                                                            _stmt_stack[-1].append(value_2431)
                                                                            local_t2p_l1917_77e9bf6a1a_2431 = value_2431
                                                                            _roots.scopes[-1].append(local_t2p_l1917_77e9bf6a1a_2431)
                                                                        with _roots.heap.statement_context:
                                                                            value_2433 = local_t2p_l1916_6e9684e532_2424
                                                                            value_2434 = _Cell(value_2433)
                                                                            _stmt_stack[-1].append(value_2434)
                                                                            value_2435 = local_t2p_l1917_77e9bf6a1a_2431
                                                                            value_2436 = _Cell(value_2435)
                                                                            _stmt_stack[-1].append(value_2436)
                                                                            value_2437 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_2434, value_2436)
                                                                            _stmt_stack[-1].append(value_2437)
                                                                            local_t2p_l1918_cd59199580_2437 = value_2437
                                                                            _roots.scopes[-1].append(local_t2p_l1918_cd59199580_2437)
                                                                        value_2439 = local_t2p_l1918_cd59199580_2437
                                                                        value_2440 = _Cell(value_2439)
                                                                        _stmt_stack[-1].append(value_2440)
                                                                        value_2441 = local_t2p_l1916_6e9684e532_2424
                                                                        value_2442 = _Cell(value_2441)
                                                                        _stmt_stack[-1].append(value_2442)
                                                                        value_2443 = local_t2p_l1917_77e9bf6a1a_2431
                                                                        value_2444 = _Cell(value_2443)
                                                                        _stmt_stack[-1].append(value_2444)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_2445 = local_t2p_l1910_b534dde5ce_2396
                                                                                value_2446 = _Cell(value_2445)
                                                                                value_2447 = local_t2p_l1915_3f4f0d543f_2418
                                                                                value_2448 = _Cell(value_2447)
                                                                                value_2449 = _Vector([value_2446, value_2448], 2)
                                                                                local_t2p_l1919_245eb2d1b6_2449 = _roots.bind(_Cell(value_2449))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_2451 = _roots.keep(local_t2p_l1919_245eb2d1b6_2449)
                                                                            value_2452 = value_2451
                                                                        value_2453 = _Cell(value_2452)
                                                                        _stmt_stack[-1].append(value_2453)
                                                                        value_2454 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_2440, value_2442, value_2444, value_2453)
                                                                        _stmt_stack[-1].append(value_2454)
                                                                        value_2455 = value_2454
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_2456 = local_t2p_l1903_468bfb5cb5_2355.get()
                                                                _stmt_stack[-1].append(value_2456)
                                                                value_2457 = _Cell(value_2456)
                                                                _stmt_stack[-1].append(value_2457)
                                                                value_2458 = local_t2p_l1904_b6d0284e8d_2360
                                                                value_2459 = value_2458 + 1.0
                                                                value_2460 = _Cell(value_2459)
                                                                _stmt_stack[-1].append(value_2460)
                                                                value_2461 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_2457, value_2460)
                                                                local_t2p_l1904_b6d0284e8d_2360 = value_2461
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_2364()
                                        except _Thrown as value_2363:
                                            if value_2363.type_key == "_exception_1aae260824799b":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1920_54b69cf605_2461 = _roots.bind(_Cell(value_2363.value))
                                                    with _roots.heap.statement_context:
                                                        value_2463 = None
                                                        try:
                                                            try:
                                                                def value_2465():
                                                                    nonlocal local_t2p_l1904_b6d0284e8d_2360
                                                                    with _roots.heap.statement_context:
                                                                        value_2466 = local_t2p_l1903_468bfb5cb5_2355.get()
                                                                        _stmt_stack[-1].append(value_2466)
                                                                        value_2467 = _Cell(value_2466)
                                                                        _stmt_stack[-1].append(value_2467)
                                                                        value_2468 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_2467)
                                                                value_2465()
                                                            except _Thrown as value_2464:
                                                                if value_2464.type_key == "_exception_1aae260824799b":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1921_250bb7ad7b_2468 = _roots.bind(_Cell(value_2464.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_2464:
                                                            value_2463 = value_2464
                                                        if not isinstance(value_2463, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_2463):
                                                                    pass
                                                            except BaseException as value_2464:
                                                                value_2463 = value_2464
                                                        if value_2463 is not None:
                                                            raise value_2463
                                                    with _roots.heap.statement_context:
                                                        value_2470 = local_t2p_l1920_54b69cf605_2461.get()
                                                        _stmt_stack[-1].append(value_2470)
                                                        raise _Thrown("_exception_1aae260824799b", value_2470, True)
                                            else:
                                                raise
                                    except BaseException as value_2363:
                                        value_2362 = value_2363
                                    if not isinstance(value_2362, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_2362):
                                                def value_2471():
                                                    nonlocal local_t2p_l1904_b6d0284e8d_2360
                                                    with _roots.heap.statement_context:
                                                        value_2472 = local_t2p_l1903_468bfb5cb5_2355.get()
                                                        _stmt_stack[-1].append(value_2472)
                                                        value_2473 = _Cell(value_2472)
                                                        _stmt_stack[-1].append(value_2473)
                                                        value_2474 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_2473)
                                                value_2471()
                                        except BaseException as value_2363:
                                            value_2362 = value_2363
                                    if value_2362 is not None:
                                        raise value_2362
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_2475 = local_t2p_l1859_4515f94886_2005.get()
                                    _stmt_stack[-1].append(value_2475)
                                    value_2476 = _Cell(value_2475)
                                    _stmt_stack[-1].append(value_2476)
                                    value_2477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2476)
                                    _stmt_stack[-1].append(value_2477)
                                    value_2478 = _Cell(value_2477)
                                    _stmt_stack[-1].append(value_2478)
                                    value_2479 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_2478)
                                    _stmt_stack[-1].append(value_2479)
                                    local_t2p_l1922_623a4edd21_2479 = _roots.bind(_Cell(value_2479))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_2481 = local_t2p_l1922_623a4edd21_2479.get()
                                    _stmt_stack[-1].append(value_2481)
                                    value_2482 = _Cell(value_2481)
                                    _stmt_stack[-1].append(value_2482)
                                    value_2483 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_2483)
                                    value_2484 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_2482, value_2483)
                                    local_t2p_l1923_213ce400fc_2484 = value_2484
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_2486 = None
                                    try:
                                        try:
                                            def value_2488():
                                                nonlocal local_t2p_l1923_213ce400fc_2484
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_2489 = local_t2p_l1923_213ce400fc_2484
                                                            value_2490 = value_2489 >= 0.0
                                                            value_2491 = value_2490
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_2491:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_2492 = local_t2p_l1922_623a4edd21_2479.get()
                                                                    _stmt_stack[-1].append(value_2492)
                                                                    value_2493 = _Cell(value_2492)
                                                                    _stmt_stack[-1].append(value_2493)
                                                                    value_2494 = local_t2p_l1923_213ce400fc_2484
                                                                    value_2495 = _Cell(value_2494)
                                                                    _stmt_stack[-1].append(value_2495)
                                                                    value_2496 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_2493, value_2495)
                                                                    _stmt_stack[-1].append(value_2496)
                                                                    value_2497 = _Cell(value_2496)
                                                                    _stmt_stack[-1].append(value_2497)
                                                                    value_2498 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_2497)
                                                                    _stmt_stack[-1].append(value_2498)
                                                                    local_t2p_l1924_9bae484bcf_2498 = _roots.bind(_Cell(value_2498))
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            local_t2p_l1925_6dd74d721f_2499 = _roots.bind(_Cell(None, False))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_2501 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_2503 = local_t2p_l1924_9bae484bcf_2498.get()
                                                                                        _stmt_stack[-1].append(value_2503)
                                                                                        value_2504 = _Cell(value_2503)
                                                                                        _stmt_stack[-1].append(value_2504)
                                                                                        value_2505 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_2505)
                                                                                        value_2506 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_2504, value_2505)
                                                                                        _stmt_stack[-1].append(value_2506)
                                                                                        local_t2p_l1925_6dd74d721f_2499.value = value_2506
                                                                                except _Thrown as value_2502:
                                                                                    if value_2502.type_key == "_exception_1aae260824799b":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l1926_14e96e0839_2506 = _roots.bind(_Cell(value_2502.value))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2508 = None
                                                                                                try:
                                                                                                    try:
                                                                                                        def value_2510():
                                                                                                            nonlocal local_t2p_l1923_213ce400fc_2484
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2511 = None
                                                                                                                try:
                                                                                                                    try:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_2513 = local_t2p_l1924_9bae484bcf_2498.get()
                                                                                                                            _stmt_stack[-1].append(value_2513)
                                                                                                                            value_2514 = _Cell(value_2513)
                                                                                                                            _stmt_stack[-1].append(value_2514)
                                                                                                                            value_2515 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_2514)
                                                                                                                    except _Thrown as value_2512:
                                                                                                                        if value_2512.type_key == "_exception_1aae260824799b":
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                local_t2p_l1927_99582d3672_2515 = _roots.bind(_Cell(value_2512.value))
                                                                                                                        else:
                                                                                                                            raise
                                                                                                                except BaseException as value_2512:
                                                                                                                    value_2511 = value_2512
                                                                                                                if not isinstance(value_2511, (_Exit, _Abort)):
                                                                                                                    try:
                                                                                                                        with _Unwinding(state, value_2511):
                                                                                                                            pass
                                                                                                                    except BaseException as value_2512:
                                                                                                                        value_2511 = value_2512
                                                                                                                if value_2511 is not None:
                                                                                                                    raise value_2511
                                                                                                        value_2510()
                                                                                                    except _Thrown as value_2509:
                                                                                                        if value_2509.type_key == "_exception_1aae260824799b":
                                                                                                            with _roots.heap.scope_context:
                                                                                                                local_t2p_l1928_f233828936_2516 = _roots.bind(_Cell(value_2509.value))
                                                                                                        else:
                                                                                                            raise
                                                                                                except BaseException as value_2509:
                                                                                                    value_2508 = value_2509
                                                                                                if not isinstance(value_2508, (_Exit, _Abort)):
                                                                                                    try:
                                                                                                        with _Unwinding(state, value_2508):
                                                                                                            pass
                                                                                                    except BaseException as value_2509:
                                                                                                        value_2508 = value_2509
                                                                                                if value_2508 is not None:
                                                                                                    raise value_2508
                                                                                            with _roots.heap.statement_context:
                                                                                                value_2518 = local_t2p_l1926_14e96e0839_2506.get()
                                                                                                _stmt_stack[-1].append(value_2518)
                                                                                                raise _Thrown("_exception_1aae260824799b", value_2518, True)
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_2502:
                                                                                value_2501 = value_2502
                                                                            if not isinstance(value_2501, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_2501):
                                                                                        pass
                                                                                except BaseException as value_2502:
                                                                                    value_2501 = value_2502
                                                                            if value_2501 is not None:
                                                                                raise value_2501
                                                                        value_2519 = local_t2p_l1925_6dd74d721f_2499.get()
                                                                        _stmt_stack[-1].append(value_2519)
                                                                        value_2520 = value_2519
                                                                    local_t2p_l1929_4085aa7148_2520 = value_2520
                                                                    _roots.scopes[-1].append(local_t2p_l1929_4085aa7148_2520)
                                                                with _roots.heap.statement_context:
                                                                    value_2522 = local_t2p_l1924_9bae484bcf_2498.get()
                                                                    _stmt_stack[-1].append(value_2522)
                                                                    value_2523 = _Cell(value_2522)
                                                                    _stmt_stack[-1].append(value_2523)
                                                                    value_2524 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_2524)
                                                                    value_2525 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_2523, value_2524)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_2526 = local_t2p_l1734_7752b93034_3.get()
                                                                            local_t2p_l1930_d101fcf8e2_2526 = value_2526
                                                                            _roots.scopes[-1].append(local_t2p_l1930_d101fcf8e2_2526)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_2528 = local_t2p_l1930_d101fcf8e2_2526
                                                                            value_2529 = _Cell(value_2528)
                                                                            _stmt_stack[-1].append(value_2529)
                                                                            value_2530 = "notifyDeclaration"
                                                                            value_2531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_2530,))
                                                                            _stmt_stack[-1].append(value_2531)
                                                                            value_2532 = _Cell(value_2531)
                                                                            _stmt_stack[-1].append(value_2532)
                                                                            value_2533 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_2529, value_2532)
                                                                            _stmt_stack[-1].append(value_2533)
                                                                            local_t2p_l1931_a8be34675c_2533 = value_2533
                                                                            _roots.scopes[-1].append(local_t2p_l1931_a8be34675c_2533)
                                                                        with _roots.heap.statement_context:
                                                                            value_2535 = local_t2p_l1930_d101fcf8e2_2526
                                                                            value_2536 = _Cell(value_2535)
                                                                            _stmt_stack[-1].append(value_2536)
                                                                            value_2537 = local_t2p_l1931_a8be34675c_2533
                                                                            value_2538 = _Cell(value_2537)
                                                                            _stmt_stack[-1].append(value_2538)
                                                                            value_2539 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_2536, value_2538)
                                                                            _stmt_stack[-1].append(value_2539)
                                                                            local_t2p_l1932_807f741944_2539 = value_2539
                                                                            _roots.scopes[-1].append(local_t2p_l1932_807f741944_2539)
                                                                        value_2541 = local_t2p_l1932_807f741944_2539
                                                                        value_2542 = _Cell(value_2541)
                                                                        _stmt_stack[-1].append(value_2542)
                                                                        value_2543 = local_t2p_l1930_d101fcf8e2_2526
                                                                        value_2544 = _Cell(value_2543)
                                                                        _stmt_stack[-1].append(value_2544)
                                                                        value_2545 = local_t2p_l1931_a8be34675c_2533
                                                                        value_2546 = _Cell(value_2545)
                                                                        _stmt_stack[-1].append(value_2546)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_2547 = local_t2p_l1929_4085aa7148_2520
                                                                                value_2548 = _Cell(value_2547)
                                                                                value_2549 = _Vector([value_2548], 1)
                                                                                local_t2p_l1933_0e7d03d5a6_2549 = _roots.bind(_Cell(value_2549))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_2551 = _roots.keep(local_t2p_l1933_0e7d03d5a6_2549)
                                                                            value_2552 = value_2551
                                                                        value_2553 = _Cell(value_2552)
                                                                        _stmt_stack[-1].append(value_2553)
                                                                        value_2554 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_2542, value_2544, value_2546, value_2553)
                                                                        _stmt_stack[-1].append(value_2554)
                                                                        value_2555 = value_2554
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_2556 = local_t2p_l1922_623a4edd21_2479.get()
                                                                _stmt_stack[-1].append(value_2556)
                                                                value_2557 = _Cell(value_2556)
                                                                _stmt_stack[-1].append(value_2557)
                                                                value_2558 = local_t2p_l1923_213ce400fc_2484
                                                                value_2559 = value_2558 + 1.0
                                                                value_2560 = _Cell(value_2559)
                                                                _stmt_stack[-1].append(value_2560)
                                                                value_2561 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_2557, value_2560)
                                                                local_t2p_l1923_213ce400fc_2484 = value_2561
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_2488()
                                        except _Thrown as value_2487:
                                            if value_2487.type_key == "_exception_1aae260824799b":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1934_a5aa7af499_2561 = _roots.bind(_Cell(value_2487.value))
                                                    with _roots.heap.statement_context:
                                                        value_2563 = None
                                                        try:
                                                            try:
                                                                def value_2565():
                                                                    nonlocal local_t2p_l1923_213ce400fc_2484
                                                                    with _roots.heap.statement_context:
                                                                        value_2566 = local_t2p_l1922_623a4edd21_2479.get()
                                                                        _stmt_stack[-1].append(value_2566)
                                                                        value_2567 = _Cell(value_2566)
                                                                        _stmt_stack[-1].append(value_2567)
                                                                        value_2568 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_2567)
                                                                value_2565()
                                                            except _Thrown as value_2564:
                                                                if value_2564.type_key == "_exception_1aae260824799b":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1935_873eb7d470_2568 = _roots.bind(_Cell(value_2564.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_2564:
                                                            value_2563 = value_2564
                                                        if not isinstance(value_2563, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_2563):
                                                                    pass
                                                            except BaseException as value_2564:
                                                                value_2563 = value_2564
                                                        if value_2563 is not None:
                                                            raise value_2563
                                                    with _roots.heap.statement_context:
                                                        value_2570 = local_t2p_l1934_a5aa7af499_2561.get()
                                                        _stmt_stack[-1].append(value_2570)
                                                        raise _Thrown("_exception_1aae260824799b", value_2570, True)
                                            else:
                                                raise
                                    except BaseException as value_2487:
                                        value_2486 = value_2487
                                    if not isinstance(value_2486, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_2486):
                                                def value_2571():
                                                    nonlocal local_t2p_l1923_213ce400fc_2484
                                                    with _roots.heap.statement_context:
                                                        value_2572 = local_t2p_l1922_623a4edd21_2479.get()
                                                        _stmt_stack[-1].append(value_2572)
                                                        value_2573 = _Cell(value_2572)
                                                        _stmt_stack[-1].append(value_2573)
                                                        value_2574 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_2573)
                                                value_2571()
                                        except BaseException as value_2487:
                                            value_2486 = value_2487
                                    if value_2486 is not None:
                                        raise value_2486
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_2575 = _Cell("")
                _stmt_stack[-1].append(value_2575)
                value_2576 = _Cell(0.0)
                _stmt_stack[-1].append(value_2576)
                value_2577 = _Cell("()=>{if(!rec.entries.includes(entry))return;rec.entries=rec.entries.filter(e=>e!==entry);this.markDirty(options.name,rec);this.releaseEntry(entry)}")
                _stmt_stack[-1].append(value_2577)
                value_2578 = _Cell(False)
                _stmt_stack[-1].append(value_2578)
                value_2579 = _Cell(True)
                _stmt_stack[-1].append(value_2579)
                value_2580 = local_t2p_l1731_c24e0893ea_0.get()
                _stmt_stack[-1].append(value_2580)
                value_2581 = _Cell(value_2580)
                _stmt_stack[-1].append(value_2581)
                value_2582 = local_t2p_l1734_7752b93034_3.get()
                _stmt_stack[-1].append(value_2582)
                value_2583 = _Cell(value_2582)
                _stmt_stack[-1].append(value_2583)
                value_2584 = local_t2p_l1735_548abfbf50_4.get()
                _stmt_stack[-1].append(value_2584)
                value_2585 = _Cell(value_2584)
                _stmt_stack[-1].append(value_2585)
                value_2586 = local_t2p_l1737_c8d83a8490_9.get()
                _stmt_stack[-1].append(value_2586)
                value_2587 = _Cell(value_2586)
                _stmt_stack[-1].append(value_2587)
                value_2588 = local_t2p_l1741_52cb2ec999_25
                value_2589 = _Cell(value_2588)
                _stmt_stack[-1].append(value_2589)
                def value_2590(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_14308____3e90986a53(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_2591 = capture0.get()
                        value_2592 = _Cell(value_2591)
                        value_2593 = capture1.get()
                        value_2594 = _storage._copy_1aae260824799b(value_2593, True)
                        value_2595 = _Cell(value_2594)
                        value_2596 = capture2.get()
                        value_2597 = _storage._copy_1aae260824799b(value_2596, True)
                        value_2598 = _Cell(value_2597)
                        value_2599 = capture3.get()
                        value_2600 = _Cell(value_2599)
                        value_2601 = capture4.get()
                        value_2602 = _Cell(value_2601)
                        return value_2590(value_2592, value_2595, value_2598, value_2600, value_2602)
                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_14308____3e90986a53, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_14308____3e90986a53), (state, capture0, capture1, capture2, capture3, capture4,))
                value_2603 = _roots.keep(value_2590(value_2581, value_2583, value_2585, value_2587, value_2589))
                value_2604 = _Cell(value_2603)
                _stmt_stack[-1].append(value_2604)
                value_2605 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_2575, value_2576, value_2577, value_2578, value_2579, value_2604)
                _stmt_stack[-1].append(value_2605)
                raise _Return(value_2605)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_2606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_2606)
                raise _Return(value_2606)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_18288____1296a99dca = False
def fn_resource_0_mjs_t2p_call_18288____1296a99dca(state, local_t2p_l2680_bff87c0e41_0, local_t2p_l2681_1849d71306_1, local_t2p_l2682_caff49f910_2, local_t2p_l2683_2c4d508d0a_3, local_t2p_l2684_a256f8fb03_4):
    "Generated function: fn_resource_0_mjs_t2p_call_18288____1296a99dca"
    global _linked_fn_resource_0_mjs_t2p_call_18288____1296a99dca, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_18288____1296a99dca:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_18288____1296a99dca = True
    with state._heap.frame(state, (local_t2p_l2680_bff87c0e41_0, local_t2p_l2681_1849d71306_1, local_t2p_l2682_caff49f910_2, local_t2p_l2683_2c4d508d0a_3, local_t2p_l2684_a256f8fb03_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2680_bff87c0e41_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2681_1849d71306_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2682_caff49f910_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2683_2c4d508d0a_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2684_a256f8fb03_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_method_18288____6b45d7c848(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_19136____c32d541042 = False
def fn_resource_0_mjs_t2p_method_19136____c32d541042(state, local_t2p_l2748_e8f13c4662_0, local_t2p_l2749_60afa86d19_1, local_t2p_l2750_14e7bdb24f_2, local_t2p_l2751_aff6bbbb2e_3, local_t2p_l2752_685f9fc9f1_4):
    "Generated function: fn_resource_0_mjs_t2p_method_19136____c32d541042"
    global _linked_fn_resource_0_mjs_t2p_method_19136____c32d541042, unit_3d0c4d3b503e, unit_4c2ce7d21b60, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_resource_0_mjs_t2p_method_19136____c32d541042:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_resource_0_mjs_t2p_method_19136____c32d541042 = True
    with state._heap.frame(state, (local_t2p_l2748_e8f13c4662_0, local_t2p_l2749_60afa86d19_1, local_t2p_l2750_14e7bdb24f_2, local_t2p_l2751_aff6bbbb2e_3, local_t2p_l2752_685f9fc9f1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2752_685f9fc9f1_4.get()
                        local_t2p_l2753_88e58148f8_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2753_88e58148f8_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "version"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_8,))
                        local_t2p_l2754_1df047e3be_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2754_1df047e3be_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2753_88e58148f8_6
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l2754_1df047e3be_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_12, value_14)
                            _stmt_stack[-1].append(value_15)
                            local_t2p_l2755_79742ea864_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l2755_79742ea864_15)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_17 = local_t2p_l2755_79742ea864_15
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = 1.0
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_18, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l2756_a687941855_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2756_a687941855_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l2753_88e58148f8_6
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l2754_1df047e3be_9
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l2756_a687941855_22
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
                            value_32 = local_t2p_l2756_a687941855_22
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
                        value_47 = local_t2p_l2748_e8f13c4662_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l2752_685f9fc9f1_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        def value_51(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19194____0538a07fab(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_52 = capture0.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture1.get()
                                value_55 = _storage._copy_1aae260824799b(value_54, True)
                                value_56 = _Cell(value_55)
                                return value_51(value_53, value_56)
                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19194____0538a07fab, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19194____0538a07fab), (state, capture0, capture1,))
                        value_57 = _roots.keep(value_51(value_48, value_50))
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_42, value_43, value_44, value_45, value_46, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _roots.keep(_Vector([value_60], 1))
                        local_t2p_l2757_7ba9223c18_61 = _roots.bind(_Cell(value_61))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l2757_7ba9223c18_61)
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

_linked_fn_resource_0_mjs_t2p_call_19517____9002791049 = False
def fn_resource_0_mjs_t2p_call_19517____9002791049(state, local_t2p_l2850_d0c9530586_0, local_t2p_l2851_bdb525e834_1, local_t2p_l2852_530140f03a_2, local_t2p_l2853_07ca7b0b3b_3, local_t2p_l2854_057b14c808_4):
    "Generated function: fn_resource_0_mjs_t2p_call_19517____9002791049"
    global _linked_fn_resource_0_mjs_t2p_call_19517____9002791049, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_19517____9002791049:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_19517____9002791049 = True
    with state._heap.frame(state, (local_t2p_l2850_d0c9530586_0, local_t2p_l2851_bdb525e834_1, local_t2p_l2852_530140f03a_2, local_t2p_l2853_07ca7b0b3b_3, local_t2p_l2854_057b14c808_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2850_d0c9530586_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2851_bdb525e834_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2852_530140f03a_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2853_07ca7b0b3b_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_19517____27500a9b8c(state, value_7, value_9, value_11, value_13)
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
