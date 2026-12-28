# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_fn_451____baf98cbceb = False
def fn_chunk_react_virtual_mjs_t2p_fn_451____baf98cbceb(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l58_6c79e4146d_5, local_t2p_l59_1390630493_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_451____baf98cbceb"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_451____baf98cbceb, unit_010ddc700f9b, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_451____baf98cbceb:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_451____baf98cbceb = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l58_6c79e4146d_5, local_t2p_l59_1390630493_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("cache")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l60_9f8a8b22eb_10 = value_10
                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l60_9f8a8b22eb_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("Array")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l57_b6d032597d_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l61_2f58a2b6a6_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l61_2f58a2b6a6_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsConstruct_92419____48d17ca086(state, value_17, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("Proxy")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l60_9f8a8b22eb_10
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectNew_20822____96d4441577(state)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l62_b3013a9588_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l62_b3013a9588_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l62_b3013a9588_36
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell("get")
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell("get")
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(3.0)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("get(target,prop,receiver){if(typeof prop===`string`){const c=prop.charCodeAt(0);if(c>=48&&c<=57){const i=+prop;if(Number.isInteger(i)&&i>=0&&i<count){let v=target[i];if(!v){const s=flat[i*2];v=target[i]={index:i,key:getItemKey(i),start:s,size:flat[i*2+1],end:s+flat[i*2+1],lane:0}}return v}}if(prop===`length`)return count}return Reflect.get(target,prop,receiver)}")
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(False)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(True)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l57_b6d032597d_4.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l58_6c79e4146d_5.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l59_1390630493_6.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                def value_52(capture0, capture1, capture2):
                                    def invoke(argument3, argument4, argument5, argument6):
                                        return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_53 = capture0.get()
                                        value_54 = _storage._copy_1aae260824799b(value_53, True)
                                        value_55 = _Cell(value_54)
                                        value_56 = capture1.get()
                                        value_57 = _storage._copy_1aae260824799b(value_56, True)
                                        value_58 = _Cell(value_57)
                                        value_59 = capture2.get()
                                        value_60 = _storage._copy_1aae260824799b(value_59, True)
                                        value_61 = _Cell(value_60)
                                        return value_52(value_55, value_58, value_61)
                                    return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_563____4c95d73f8e), (state, capture0, capture1, capture2,))
                                value_62 = _roots.keep(value_52(value_47, value_49, value_51))
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSourceCallable_69130____6efd203900(state, value_41, value_42, value_43, value_44, value_45, value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_39, value_40, value_65)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_67 = local_t2p_l62_b3013a9588_36
                            value_68 = value_67
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _roots.keep(_Vector([value_35, value_69], 2))
                        local_t2p_l63_db453540ac_70 = _roots.bind(_Cell(value_70))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l63_db453540ac_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsConstruct_92419____48d17ca086(state, value_31, value_74)
                _stmt_stack[-1].append(value_75)
                _roots.operands[0].append(value_75)
                return value_75
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_76)
                return value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635 = False
def fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635, unit_9e9201baafa1, unit_f27a6b9cd6f7
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635 = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l146_e0c98ecf34_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l143_6d81c35155_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l144_afba9a0f90_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l145_0cd52f4c23_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l146_e0c98ecf34_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l146_e0c98ecf34_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l146_e0c98ecf34_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(2.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_930____bdd5495a7f(state, value_6, value_8, value_10, value_12, value_17, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df = False
def fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df(state, local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, local_t2p_l172_329f1406cf_2, local_t2p_l173_06567c6827_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df, unit_30ef3e2726d9, unit_f27a6b9cd6f7
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df = True
    with state._heap.frame(state, (local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, local_t2p_l172_329f1406cf_2, local_t2p_l173_06567c6827_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l173_06567c6827_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l170_ee05324780_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l171_a234491217_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l172_329f1406cf_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l173_06567c6827_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l173_06567c6827_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l173_06567c6827_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(2.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb(state, value_6, value_8, value_10, value_12, value_17, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_33063____5435268a3a = False
def fn_chunk_react_virtual_mjs_t2p_fn_33063____5435268a3a(state, local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, local_t2p_l296_e9b6d1fa5b_2, local_t2p_l297_2848b409cc_3, local_t2p_l298_485020c907_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_33063____5435268a3a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_33063____5435268a3a, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_33063____5435268a3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_33063____5435268a3a = True
    with state._heap.frame(state, (local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, local_t2p_l296_e9b6d1fa5b_2, local_t2p_l297_2848b409cc_3, local_t2p_l298_485020c907_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("state")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l299_75376850f1_8 = value_8
                _roots.scopes[-1].append(local_t2p_l299_75376850f1_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("totalSize")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l300_5837fcac6d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l299_75376850f1_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l294_45012bf809_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("current")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = local_t2p_l299_75376850f1_8
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("enabled")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_30)
                        value_32 = not (value_31)
                        value_33 = value_32
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l301_ffbfeb1fe0_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l301_ffbfeb1fe0_34
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_37)
                    if value_38:
                        value_40 = local_t2p_l301_ffbfeb1fe0_34
                        value_39 = value_40
                    else:
                        value_41 = local_t2p_l299_75376850f1_8
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("container")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_47)
                        value_49 = not (value_48)
                        value_50 = value_49
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_39 = value_51
                    value_52 = _roots.keep(value_39)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_53)
                if value_54:
                    try:
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_55)
                        return value_55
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
                value_56 = local_t2p_l300_5837fcac6d_12
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = local_t2p_l298_485020c907_4.get()
                        local_t2p_l302_10e8864d93_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l302_10e8864d93_58)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l302_10e8864d93_58
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = "getTotalSize"
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_61, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l303_3e82642130_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l303_3e82642130_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l302_10e8864d93_58
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l303_3e82642130_65
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_68, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l304_f7bf752b09_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = local_t2p_l304_f7bf752b09_71
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = local_t2p_l302_10e8864d93_58
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l303_3e82642130_65
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    with _roots.heap.scope_context:
                        try:
                            value_79 = _Vector([], 0)
                            local_t2p_l305_b60955803d_79 = _roots.bind(_Cell(value_79))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_81 = _roots.keep(local_t2p_l305_b60955803d_79)
                        value_82 = value_81
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_74, value_76, value_78, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l300_5837fcac6d_12
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l299_75376850f1_8
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("lastSize")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_91, value_98)
                value_100 = not (value_99)
                value_101 = value_100
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_101,))
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_103)
                if value_104:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_105 = _Cell("sizeAxis")
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(False)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_105, value_106)
                            _stmt_stack[-1].append(value_107)
                            local_t2p_l306_e215249c92_107 = value_107
                            _roots.scopes[-1].append(local_t2p_l306_e215249c92_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_109 = local_t2p_l299_75376850f1_8
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    local_t2p_l307_165bfd6498_111 = value_111
                                    _roots.scopes[-1].append(local_t2p_l307_165bfd6498_111)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_113 = "lastSize"
                                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_113,))
                                    local_t2p_l308_3e54626ab3_114 = value_114
                                    _roots.scopes[-1].append(local_t2p_l308_3e54626ab3_114)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_116 = local_t2p_l300_5837fcac6d_12
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                        _stmt_stack[-1].append(value_118)
                                        local_t2p_l309_1a90556cb8_118 = value_118
                                        _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_118)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l307_165bfd6498_111
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l308_3e54626ab3_114
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = local_t2p_l309_1a90556cb8_118
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = _Cell(True)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_121, value_123, value_125, value_126)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_128 = local_t2p_l309_1a90556cb8_118
                                    value_129 = value_128
                                value_130 = _roots.keep(value_129)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_131 = local_t2p_l306_e215249c92_107
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l298_485020c907_4.get()
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell("options")
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_134, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell("horizontal")
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_137, value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_140)
                            if value_141:
                                value_143 = "width"
                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_143,))
                                _stmt_stack[-1].append(value_144)
                                value_142 = value_144
                            else:
                                value_145 = "height"
                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_145,))
                                _stmt_stack[-1].append(value_146)
                                value_142 = value_146
                            value_147 = _Cell(value_142)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_147)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_149 = local_t2p_l299_75376850f1_8
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell("container")
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_152, value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell("style")
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_155, value_156)
                                    _stmt_stack[-1].append(value_157)
                                    local_t2p_l310_3975a271aa_157 = value_157
                                    _roots.scopes[-1].append(local_t2p_l310_3975a271aa_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l306_e215249c92_107
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_160)
                                    _stmt_stack[-1].append(value_161)
                                    local_t2p_l311_53ad2dc0e0_161 = value_161
                                    _roots.scopes[-1].append(local_t2p_l311_53ad2dc0e0_161)
                                except (_Return, _Thrown) as _stmt_error:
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
                                        value_163 = ""
                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_163,))
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = local_t2p_l300_5837fcac6d_12
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_169)
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = "px"
                                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_172,))
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_171, value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_165, value_176)
                                        _stmt_stack[-1].append(value_177)
                                        local_t2p_l312_ab6f8b126c_177 = value_177
                                        _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_177)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_179 = local_t2p_l310_3975a271aa_157
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = local_t2p_l311_53ad2dc0e0_161
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = local_t2p_l312_ab6f8b126c_177
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell(True)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_180, value_182, value_184, value_185)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_187 = local_t2p_l312_ab6f8b126c_177
                                    value_188 = value_187
                                value_189 = _roots.keep(value_188)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_190)
                return value_190
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b = False
def fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b(state, local_t2p_l597_1c17ea01e4_0, local_t2p_l598_9c43c683aa_1, local_t2p_l599_5709d435a3_2, local_t2p_l600_fe6a3b0fe8_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b, unit_4b904c3060f4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_35752___b3f4bda97b = True
    with state._heap.frame(state, (local_t2p_l597_1c17ea01e4_0, local_t2p_l598_9c43c683aa_1, local_t2p_l599_5709d435a3_2, local_t2p_l600_fe6a3b0fe8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l600_fe6a3b0fe8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l597_1c17ea01e4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l598_9c43c683aa_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b(state, value_6, value_8, value_10)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc = False
def fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc(state, local_t2p_l1410_94bf5acd57_0, local_t2p_l1411_4909ad9f3c_1, local_t2p_l1412_ae748a23bd_2, local_t2p_l1413_db7f8324f5_3, local_t2p_l1414_bb53569d08_4, local_t2p_l1415_7f79b0c548_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc, unit_4e31027b0653
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        _linked_fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc = True
    with state._heap.frame(state, (local_t2p_l1410_94bf5acd57_0, local_t2p_l1411_4909ad9f3c_1, local_t2p_l1412_ae748a23bd_2, local_t2p_l1413_db7f8324f5_3, local_t2p_l1414_bb53569d08_4, local_t2p_l1415_7f79b0c548_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1410_94bf5acd57_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1411_4909ad9f3c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1415_7f79b0c548_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1412_ae748a23bd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1413_db7f8324f5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_6688____a3a70904b1(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_10646____8af3d4dc87 = False
def fn_chunk_react_virtual_mjs_t2p_fn_10646____8af3d4dc87(state, local_t2p_l1809_c7c1522d57_0, local_t2p_l1810_149d83d473_1, local_t2p_l1811_fc8bc43709_2, local_t2p_l1812_08ddfd15f3_3, local_t2p_l1813_869e7240c7_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_10646____8af3d4dc87"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_10646____8af3d4dc87, unit_ac2a4879f67a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_10646____8af3d4dc87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_10646____8af3d4dc87 = True
    with state._heap.frame(state, (local_t2p_l1809_c7c1522d57_0, local_t2p_l1810_149d83d473_1, local_t2p_l1811_fc8bc43709_2, local_t2p_l1812_08ddfd15f3_3, local_t2p_l1813_869e7240c7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1810_149d83d473_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("options")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("debug")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

def fn_chunk_react_virtual_mjs_t2p_call_10646___223e9f8e32(state, local_t2p_l1814_a6b4e07565_0, local_t2p_l1815_54b1aa7ace_1, local_t2p_l1816_4de8ee08d1_2, local_t2p_l1817_f1d8fe27b6_3, local_t2p_l1818_e739cb0fcb_4, local_t2p_l1819_a9f6c5765b_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10646___223e9f8e32"
    with state._heap.frame(state, (local_t2p_l1814_a6b4e07565_0, local_t2p_l1815_54b1aa7ace_1, local_t2p_l1816_4de8ee08d1_2, local_t2p_l1817_f1d8fe27b6_3, local_t2p_l1818_e739cb0fcb_4, local_t2p_l1819_a9f6c5765b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1814_a6b4e07565_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1815_54b1aa7ace_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1819_a9f6c5765b_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1816_4de8ee08d1_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1817_f1d8fe27b6_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_chunk_react_virtual_mjs_t2p_fn_10646____8af3d4dc87(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676 = False
def fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676(state, local_t2p_l1899_e0223ac5aa_0, local_t2p_l1900_6b9eb2f883_1, local_t2p_l1901_1e9e4abafe_2, local_t2p_l1902_d8903ce474_3, local_t2p_l1903_468bfb5cb5_4, local_t2p_l1904_b6d0284e8d_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676, unit_4b904c3060f4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_11216___cfa089a676 = True
    with state._heap.frame(state, (local_t2p_l1899_e0223ac5aa_0, local_t2p_l1900_6b9eb2f883_1, local_t2p_l1901_1e9e4abafe_2, local_t2p_l1902_d8903ce474_3, local_t2p_l1903_468bfb5cb5_4, local_t2p_l1904_b6d0284e8d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1899_e0223ac5aa_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1900_6b9eb2f883_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1904_b6d0284e8d_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1901_1e9e4abafe_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1902_d8903ce474_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1 = False
def fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1(state, local_t2p_l2235_c0d4f60c97_0, local_t2p_l2236_4678a28fb0_1, local_t2p_l2237_6750f387a5_2, local_t2p_l2238_9b79c57cb6_3, local_t2p_l2239_37526dad64_4, local_t2p_l2240_ef94eb23d6_5, local_t2p_l2241_fc2f39dc5b_6, local_t2p_l2242_5801068fa5_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1 = True
    with state._heap.frame(state, (local_t2p_l2235_c0d4f60c97_0, local_t2p_l2236_4678a28fb0_1, local_t2p_l2237_6750f387a5_2, local_t2p_l2238_9b79c57cb6_3, local_t2p_l2239_37526dad64_4, local_t2p_l2240_ef94eb23d6_5, local_t2p_l2241_fc2f39dc5b_6, local_t2p_l2242_5801068fa5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2235_c0d4f60c97_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2236_4678a28fb0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2237_6750f387a5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2238_9b79c57cb6_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2242_5801068fa5_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2239_37526dad64_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2240_ef94eb23d6_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_11255____5db003e51b(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_15105____64116b68ce = False
def fn_chunk_react_virtual_mjs_t2p_fn_15105____64116b68ce(state, local_t2p_l2322_7ee6a8643f_0, local_t2p_l2323_73a0d0e405_1, local_t2p_l2324_3ca9a449fc_2, local_t2p_l2325_789cbcde28_3, local_t2p_l2326_9b686c294e_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_15105____64116b68ce"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_15105____64116b68ce, unit_73e301235121, unit_ac2a4879f67a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_15105____64116b68ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_15105____64116b68ce = True
    with state._heap.frame(state, (local_t2p_l2322_7ee6a8643f_0, local_t2p_l2323_73a0d0e405_1, local_t2p_l2324_3ca9a449fc_2, local_t2p_l2325_789cbcde28_3, local_t2p_l2326_9b686c294e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2323_73a0d0e405_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("options")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("count")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2323_73a0d0e405_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("options")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("paddingStart")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2323_73a0d0e405_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("options")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("scrollMargin")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l2323_73a0d0e405_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("options")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("getItemKey")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l2323_73a0d0e405_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("options")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("enabled")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l2323_73a0d0e405_1.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("options")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("lanes")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l2323_73a0d0e405_1.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("options")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("laneAssignmentMode")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l2323_73a0d0e405_1.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell("options")
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_63, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("gap")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _roots.keep(_Vector([value_13, value_21, value_29, value_37, value_45, value_53, value_61, value_69], 8))
                        local_t2p_l2327_98267f3242_70 = _roots.bind(_Cell(value_70))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l2327_98267f3242_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_63846____2787535973(state, value_74)
                _stmt_stack[-1].append(value_75)
                _roots.operands[0].append(value_75)
                return value_75
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_23254____1ea0548407 = False
def fn_chunk_react_virtual_mjs_t2p_fn_23254____1ea0548407(state, local_t2p_l3068_29f7341b4e_0, local_t2p_l3069_82e2dd8596_1, local_t2p_l3070_3c97677913_2, local_t2p_l3071_13aeff033f_3, local_t2p_l3072_0e774b8190_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_23254____1ea0548407"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_23254____1ea0548407, unit_ac2a4879f67a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_23254____1ea0548407:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_23254____1ea0548407 = True
    with state._heap.frame(state, (local_t2p_l3068_29f7341b4e_0, local_t2p_l3069_82e2dd8596_1, local_t2p_l3070_3c97677913_2, local_t2p_l3071_13aeff033f_3, local_t2p_l3072_0e774b8190_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3069_82e2dd8596_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("options")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("debug")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_25500____74db1f8ec6 = False
def fn_chunk_react_virtual_mjs_t2p_fn_25500____74db1f8ec6(state, local_t2p_l3306_19165e2f02_0, local_t2p_l3307_40083859ad_1, local_t2p_l3308_b3a8b36d9a_2, local_t2p_l3309_9f67228dee_3, local_t2p_l3310_6abd56cffb_4, local_t2p_l3311_1e7ef4ad66_5, local_t2p_l3312_45632b74b8_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_25500____74db1f8ec6"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_25500____74db1f8ec6, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_25500____74db1f8ec6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_25500____74db1f8ec6 = True
    with state._heap.frame(state, (local_t2p_l3306_19165e2f02_0, local_t2p_l3307_40083859ad_1, local_t2p_l3308_b3a8b36d9a_2, local_t2p_l3309_9f67228dee_3, local_t2p_l3310_6abd56cffb_4, local_t2p_l3311_1e7ef4ad66_5, local_t2p_l3312_45632b74b8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l3312_45632b74b8_6.get()
                        local_t2p_l3313_2444d29389_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l3313_2444d29389_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l3313_2444d29389_8
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._equal_1aae260824799b(value_10, value_11)
                    if value_12:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectNew_20822____96d4441577(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l3314_2cf82e7b8c_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l3314_2cf82e7b8c_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = local_t2p_l3314_2cf82e7b8c_14
                            value_17 = value_16
                        value_13 = value_17
                    else:
                        value_18 = local_t2p_l3313_2444d29389_8
                        value_13 = value_18
                    value_19 = _roots.keep(value_13)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDestructurable_388332___8b00f69b7c(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l3315_861362f56d_21 = value_21
                _roots.scopes[-1].append(local_t2p_l3315_861362f56d_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_23 = local_t2p_l3315_861362f56d_21
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("align")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l3316_a145409be9_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l3316_a145409be9_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l3316_a145409be9_26
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_29)
                    value_30 = _storage._equal_1aae260824799b(value_28, value_29)
                    if value_30:
                        value_32 = "start"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_31 = value_33
                    else:
                        value_34 = local_t2p_l3316_a145409be9_26
                        value_31 = value_34
                    value_35 = _roots.keep(value_31)
                local_t2p_l3317_e2ce9b9b63_35 = value_35
                _roots.scopes[-1].append(local_t2p_l3317_e2ce9b9b63_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_37 = local_t2p_l3315_861362f56d_21
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("behavior")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l3318_b6e4c7e105_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l3318_b6e4c7e105_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l3318_b6e4c7e105_40
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_43)
                    value_44 = _storage._equal_1aae260824799b(value_42, value_43)
                    if value_44:
                        value_46 = "auto"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_46,))
                        _stmt_stack[-1].append(value_47)
                        value_45 = value_47
                    else:
                        value_48 = local_t2p_l3318_b6e4c7e105_40
                        value_45 = value_48
                    value_49 = _roots.keep(value_45)
                local_t2p_l3319_f8c299f28e_49 = value_49
                _roots.scopes[-1].append(local_t2p_l3319_f8c299f28e_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = _Cell("offset")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l3320_0f29162ea1_53 = value_53
                _roots.scopes[-1].append(local_t2p_l3320_0f29162ea1_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = _Cell("now")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(False)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l3321_1313c503ec_57 = value_57
                _roots.scopes[-1].append(local_t2p_l3321_1313c503ec_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_59 = local_t2p_l3307_40083859ad_1.get()
                        local_t2p_l3322_67e6dba040_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l3322_67e6dba040_59)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_61 = "_iosDeferredAdjustment"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_61,))
                        local_t2p_l3323_94f13788cc_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l3323_94f13788cc_62)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_64 = 0.0
                            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_64,))
                            local_t2p_l3324_37eb72f12d_65 = value_65
                            _roots.scopes[-1].append(local_t2p_l3324_37eb72f12d_65)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_67 = local_t2p_l3322_67e6dba040_59
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l3323_94f13788cc_62
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l3324_37eb72f12d_65
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(True)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_68, value_70, value_72, value_73)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = local_t2p_l3324_37eb72f12d_65
                        value_76 = value_75
                    value_77 = _roots.keep(value_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l3320_0f29162ea1_53
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                with _roots.heap.scope_context:
                    try:
                        value_80 = local_t2p_l3307_40083859ad_1.get()
                        local_t2p_l3325_9e6930b6bb_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l3325_9e6930b6bb_80)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l3325_9e6930b6bb_80
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = "getOffsetForAlignment"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_83, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l3326_d331f9726f_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l3326_d331f9726f_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l3325_9e6930b6bb_80
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l3326_d331f9726f_87
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_90, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l3327_91aa1147b3_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l3327_91aa1147b3_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_95 = local_t2p_l3327_91aa1147b3_93
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l3325_9e6930b6bb_80
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = local_t2p_l3326_d331f9726f_87
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    with _roots.heap.scope_context:
                        try:
                            value_101 = local_t2p_l3311_1e7ef4ad66_5.get()
                            value_102 = _Cell(value_101)
                            value_103 = local_t2p_l3317_e2ce9b9b63_35
                            value_104 = _Cell(value_103)
                            value_105 = _Vector([value_102, value_104], 2)
                            local_t2p_l3328_9ad2bfd0f0_105 = _roots.bind(_Cell(value_105))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_107 = _roots.keep(local_t2p_l3328_9ad2bfd0f0_105)
                        value_108 = value_107
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_96, value_98, value_100, value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_112)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l3321_1313c503ec_57
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                with _roots.heap.scope_context:
                    try:
                        value_116 = local_t2p_l3307_40083859ad_1.get()
                        local_t2p_l3329_6352c0c9cb_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l3329_6352c0c9cb_116)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l3329_6352c0c9cb_116
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = "now"
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_120,))
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_119, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l3330_5e325d9e76_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l3330_5e325d9e76_123)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l3329_6352c0c9cb_116
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l3330_5e325d9e76_123
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_126, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l3331_e95f03ea3f_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l3331_e95f03ea3f_129)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = local_t2p_l3331_e95f03ea3f_129
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = local_t2p_l3329_6352c0c9cb_116
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = local_t2p_l3330_5e325d9e76_123
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    with _roots.heap.scope_context:
                        try:
                            value_137 = _Vector([], 0)
                            local_t2p_l3332_52e6bf1c59_137 = _roots.bind(_Cell(value_137))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = _roots.keep(local_t2p_l3332_52e6bf1c59_137)
                        value_140 = value_139
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_132, value_134, value_136, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_144)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_146 = local_t2p_l3307_40083859ad_1.get()
                        local_t2p_l3333_71fb1aca8e_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l3333_71fb1aca8e_146)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_148 = "scrollState"
                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_148,))
                        local_t2p_l3334_6023e9d619_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l3334_6023e9d619_149)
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
                                    value_151 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectNew_20822____96d4441577(state)
                                    _stmt_stack[-1].append(value_151)
                                    local_t2p_l3335_fc2ee58157_151 = value_151
                                    _roots.scopes[-1].append(local_t2p_l3335_fc2ee58157_151)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_153 = local_t2p_l3335_fc2ee58157_151
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell("index")
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_154, value_155, value_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l3335_fc2ee58157_151
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell("align")
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = local_t2p_l3317_e2ce9b9b63_35
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_160, value_161, value_163)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_165 = local_t2p_l3335_fc2ee58157_151
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = local_t2p_l3319_f8c299f28e_49
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_166, value_167, value_169)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_171 = local_t2p_l3335_fc2ee58157_151
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell("startedAt")
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = local_t2p_l3321_1313c503ec_57
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_172, value_173, value_177)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_179 = local_t2p_l3335_fc2ee58157_151
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell("lastTargetOffset")
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = local_t2p_l3320_0f29162ea1_53
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_180, value_181, value_185)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_187 = local_t2p_l3335_fc2ee58157_151
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell("stableFrames")
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = 0.0
                                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_190,))
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_188, value_189, value_192)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_194 = local_t2p_l3335_fc2ee58157_151
                                value_195 = value_194
                            local_t2p_l3336_39d487ea1c_195 = value_195
                            _roots.scopes[-1].append(local_t2p_l3336_39d487ea1c_195)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_197 = local_t2p_l3333_71fb1aca8e_146
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l3334_6023e9d619_149
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = local_t2p_l3336_39d487ea1c_195
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(True)
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_198, value_200, value_202, value_203)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_205 = local_t2p_l3336_39d487ea1c_195
                        value_206 = value_205
                    value_207 = _roots.keep(value_206)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_208 = local_t2p_l3307_40083859ad_1.get()
                        local_t2p_l3337_33c6651242_208 = value_208
                        _roots.scopes[-1].append(local_t2p_l3337_33c6651242_208)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_210 = local_t2p_l3337_33c6651242_208
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = "_scrollToOffset"
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_212,))
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_211, value_214)
                        _stmt_stack[-1].append(value_215)
                        local_t2p_l3338_42aff3d467_215 = value_215
                        _roots.scopes[-1].append(local_t2p_l3338_42aff3d467_215)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_217 = local_t2p_l3337_33c6651242_208
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = local_t2p_l3338_42aff3d467_215
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_218, value_220)
                        _stmt_stack[-1].append(value_221)
                        local_t2p_l3339_92be4676c5_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l3339_92be4676c5_221)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_223 = local_t2p_l3339_92be4676c5_221
                    value_224 = _Cell(value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = local_t2p_l3337_33c6651242_208
                    value_226 = _Cell(value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = local_t2p_l3338_42aff3d467_215
                    value_228 = _Cell(value_227)
                    _stmt_stack[-1].append(value_228)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_229 = local_t2p_l3320_0f29162ea1_53
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_233 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectNew_20822____96d4441577(state)
                                    _stmt_stack[-1].append(value_233)
                                    local_t2p_l3340_d54da8f489_233 = value_233
                                    _roots.scopes[-1].append(local_t2p_l3340_d54da8f489_233)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_235 = local_t2p_l3340_d54da8f489_233
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _Cell("adjustments")
                                    _stmt_stack[-1].append(value_237)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_238 = 0.0
                                            value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_238,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = value_240
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_236, value_237, value_242)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l3340_d54da8f489_233
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = local_t2p_l3319_f8c299f28e_49
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDefine_35656____bc5564aeb1(state, value_245, value_246, value_248)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_250 = local_t2p_l3340_d54da8f489_233
                                value_251 = value_250
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = _roots.keep(_Vector([value_232, value_252], 2))
                            local_t2p_l3341_d35751435c_253 = _roots.bind(_Cell(value_253))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_255 = _roots.keep(local_t2p_l3341_d35751435c_253)
                        value_256 = value_255
                    value_257 = _Cell(value_256)
                    _stmt_stack[-1].append(value_257)
                    value_258 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_224, value_226, value_228, value_257)
                    _stmt_stack[-1].append(value_258)
                    value_259 = value_258
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_260 = local_t2p_l3307_40083859ad_1.get()
                        local_t2p_l3342_12ec423b7e_260 = value_260
                        _roots.scopes[-1].append(local_t2p_l3342_12ec423b7e_260)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_262 = local_t2p_l3342_12ec423b7e_260
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = "scheduleScrollReconcile"
                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_264,))
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_263, value_266)
                        _stmt_stack[-1].append(value_267)
                        local_t2p_l3343_17f29730df_267 = value_267
                        _roots.scopes[-1].append(local_t2p_l3343_17f29730df_267)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_269 = local_t2p_l3342_12ec423b7e_260
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = local_t2p_l3343_17f29730df_267
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_270, value_272)
                        _stmt_stack[-1].append(value_273)
                        local_t2p_l3344_46a6be13f7_273 = value_273
                        _roots.scopes[-1].append(local_t2p_l3344_46a6be13f7_273)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_275 = local_t2p_l3344_46a6be13f7_273
                    value_276 = _Cell(value_275)
                    _stmt_stack[-1].append(value_276)
                    value_277 = local_t2p_l3342_12ec423b7e_260
                    value_278 = _Cell(value_277)
                    _stmt_stack[-1].append(value_278)
                    value_279 = local_t2p_l3343_17f29730df_267
                    value_280 = _Cell(value_279)
                    _stmt_stack[-1].append(value_280)
                    with _roots.heap.scope_context:
                        try:
                            value_281 = _Vector([], 0)
                            local_t2p_l3345_f8a30502d6_281 = _roots.bind(_Cell(value_281))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_283 = _roots.keep(local_t2p_l3345_f8a30502d6_281)
                        value_284 = value_283
                    value_285 = _Cell(value_284)
                    _stmt_stack[-1].append(value_285)
                    value_286 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_276, value_278, value_280, value_285)
                    _stmt_stack[-1].append(value_286)
                    value_287 = value_286
            except (_Return, _Thrown) as _stmt_error:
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
                value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_288)
                return value_288
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_class_expres_7239f5bcef = False
def fn_chunk_react_virtual_mjs_t2p_class_expres_7239f5bcef(state, local_t2p_l3904_b9f590ac35_0, local_t2p_l3905_2e8af64e2f_1, local_t2p_l3906_1172a91ae2_2, local_t2p_l3907_0850f2baa0_3, local_t2p_l3908_6be419af5f_4, local_t2p_l3909_e2848e50b3_5, local_t2p_l3910_2e4c3c1aa8_6, local_t2p_l3911_20bfdce5d1_7, local_t2p_l3912_86faad46af_8, local_t2p_l3913_4074147eed_9, local_t2p_l3914_bae625b1bc_10):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_class_expres_7239f5bcef"
    global _linked_fn_chunk_react_virtual_mjs_t2p_class_expres_7239f5bcef, unit_30ef3e2726d9, unit_408a44ecdc23, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f5afe0c4ff8d, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_class_expres_7239f5bcef:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_class_expres_7239f5bcef = True
    with state._heap.frame(state, (local_t2p_l3904_b9f590ac35_0, local_t2p_l3905_2e8af64e2f_1, local_t2p_l3906_1172a91ae2_2, local_t2p_l3907_0850f2baa0_3, local_t2p_l3908_6be419af5f_4, local_t2p_l3909_e2848e50b3_5, local_t2p_l3910_2e4c3c1aa8_6, local_t2p_l3911_20bfdce5d1_7, local_t2p_l3912_86faad46af_8, local_t2p_l3913_4074147eed_9, local_t2p_l3914_bae625b1bc_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Virtualizer")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l3915_bdf819814d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l3915_bdf819814d_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l3916_7db7851cf3_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l3916_7db7851cf3_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("Virtualizer")
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l3915_bdf819814d_14
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l3904_b9f590ac35_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l3905_2e8af64e2f_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l3906_1172a91ae2_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l3907_0850f2baa0_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3908_6be419af5f_4.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l3909_e2848e50b3_5.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l3910_2e4c3c1aa8_6.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l3911_20bfdce5d1_7.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l3912_86faad46af_8.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l3913_4074147eed_9.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l3914_bae625b1bc_10.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12, argument13, argument14):
                                return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12), _Cell(argument13), _Cell(argument14))
                            def clone():
                                value_44 = capture0.get()
                                value_45 = _Cell(value_44)
                                value_46 = capture1.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture2.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture3.get()
                                value_51 = _Cell(value_50)
                                value_52 = capture4.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture5.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture6.get()
                                value_57 = _Cell(value_56)
                                value_58 = capture7.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture8.get()
                                value_61 = _Cell(value_60)
                                value_62 = capture9.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture10.get()
                                value_65 = _Cell(value_64)
                                value_66 = capture11.get()
                                value_67 = _Cell(value_66)
                                return value_43(value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67)
                            return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_68 = _roots.keep(value_43(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l3916_7db7851cf3_16
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceClassNew_84960____b82cfcc0af(state, value_18, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l3917_4b74573181_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l3917_4b74573181_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l3917_4b74573181_72
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("prototype")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_75, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l3918_19034430cf_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l3918_19034430cf_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l3918_19034430cf_77
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("applyScrollAdjustment")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("applyScrollAdjustment")
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(2.0)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l3915_bdf819814d_14
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l3904_b9f590ac35_0.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l3905_2e8af64e2f_1.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l3906_1172a91ae2_2.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l3907_0850f2baa0_3.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l3908_6be419af5f_4.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l3909_e2848e50b3_5.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l3910_2e4c3c1aa8_6.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l3911_20bfdce5d1_7.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l3912_86faad46af_8.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l3913_4074147eed_9.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l3914_bae625b1bc_10.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        def value_108(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12, argument13):
                                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_28211___a4613d266e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12), _Cell(argument13))
                            def clone():
                                value_109 = capture0.get()
                                value_110 = _Cell(value_109)
                                value_111 = capture1.get()
                                value_112 = _Cell(value_111)
                                value_113 = capture2.get()
                                value_114 = _Cell(value_113)
                                value_115 = capture3.get()
                                value_116 = _Cell(value_115)
                                value_117 = capture4.get()
                                value_118 = _Cell(value_117)
                                value_119 = capture5.get()
                                value_120 = _Cell(value_119)
                                value_121 = capture6.get()
                                value_122 = _Cell(value_121)
                                value_123 = capture7.get()
                                value_124 = _Cell(value_123)
                                value_125 = capture8.get()
                                value_126 = _Cell(value_125)
                                value_127 = capture9.get()
                                value_128 = _Cell(value_127)
                                value_129 = capture10.get()
                                value_130 = _Cell(value_129)
                                value_131 = capture11.get()
                                value_132 = _Cell(value_131)
                                return value_108(value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130, value_132)
                            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_28211___a4613d266e, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_28211___a4613d266e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_133 = _roots.keep(value_108(value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107))
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_82, value_83, value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_80, value_81, value_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l3918_19034430cf_77
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("scheduleScrollReconcile")
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("scheduleScrollReconcile")
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(0.0)
                        _stmt_stack[-1].append(value_142)
                        value_143 = local_t2p_l3915_bdf819814d_14
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = local_t2p_l3904_b9f590ac35_0.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l3905_2e8af64e2f_1.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l3906_1172a91ae2_2.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l3907_0850f2baa0_3.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l3908_6be419af5f_4.get()
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = local_t2p_l3909_e2848e50b3_5.get()
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = local_t2p_l3910_2e4c3c1aa8_6.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = local_t2p_l3911_20bfdce5d1_7.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l3912_86faad46af_8.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = local_t2p_l3913_4074147eed_9.get()
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l3914_bae625b1bc_10.get()
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        def value_167(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12, argument13):
                                return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12), _Cell(argument13))
                            def clone():
                                value_168 = capture0.get()
                                value_169 = _Cell(value_168)
                                value_170 = capture1.get()
                                value_171 = _Cell(value_170)
                                value_172 = capture2.get()
                                value_173 = _Cell(value_172)
                                value_174 = capture3.get()
                                value_175 = _Cell(value_174)
                                value_176 = capture4.get()
                                value_177 = _Cell(value_176)
                                value_178 = capture5.get()
                                value_179 = _Cell(value_178)
                                value_180 = capture6.get()
                                value_181 = _Cell(value_180)
                                value_182 = capture7.get()
                                value_183 = _Cell(value_182)
                                value_184 = capture8.get()
                                value_185 = _Cell(value_184)
                                value_186 = capture9.get()
                                value_187 = _Cell(value_186)
                                value_188 = capture10.get()
                                value_189 = _Cell(value_188)
                                value_190 = capture11.get()
                                value_191 = _Cell(value_190)
                                return value_167(value_169, value_171, value_173, value_175, value_177, value_179, value_181, value_183, value_185, value_187, value_189, value_191)
                            return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_192 = _roots.keep(value_167(value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166))
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_141, value_142, value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_139, value_140, value_195)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_197 = local_t2p_l3918_19034430cf_77
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("reconcileScroll")
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell("reconcileScroll")
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(0.0)
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l3915_bdf819814d_14
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = local_t2p_l3904_b9f590ac35_0.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = local_t2p_l3905_2e8af64e2f_1.get()
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = local_t2p_l3906_1172a91ae2_2.get()
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = local_t2p_l3907_0850f2baa0_3.get()
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l3908_6be419af5f_4.get()
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = local_t2p_l3909_e2848e50b3_5.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = local_t2p_l3910_2e4c3c1aa8_6.get()
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l3911_20bfdce5d1_7.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = local_t2p_l3912_86faad46af_8.get()
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l3913_4074147eed_9.get()
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = local_t2p_l3914_bae625b1bc_10.get()
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        def value_226(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12, argument13):
                                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12), _Cell(argument13))
                            def clone():
                                value_227 = capture0.get()
                                value_228 = _Cell(value_227)
                                value_229 = capture1.get()
                                value_230 = _Cell(value_229)
                                value_231 = capture2.get()
                                value_232 = _Cell(value_231)
                                value_233 = capture3.get()
                                value_234 = _Cell(value_233)
                                value_235 = capture4.get()
                                value_236 = _Cell(value_235)
                                value_237 = capture5.get()
                                value_238 = _Cell(value_237)
                                value_239 = capture6.get()
                                value_240 = _Cell(value_239)
                                value_241 = capture7.get()
                                value_242 = _Cell(value_241)
                                value_243 = capture8.get()
                                value_244 = _Cell(value_243)
                                value_245 = capture9.get()
                                value_246 = _Cell(value_245)
                                value_247 = capture10.get()
                                value_248 = _Cell(value_247)
                                value_249 = capture11.get()
                                value_250 = _Cell(value_249)
                                return value_226(value_228, value_230, value_232, value_234, value_236, value_238, value_240, value_242, value_244, value_246, value_248, value_250)
                            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_28862___a5bd464bb2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_251 = _roots.keep(value_226(value_203, value_205, value_207, value_209, value_211, value_213, value_215, value_217, value_219, value_221, value_223, value_225))
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_200, value_201, value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_198, value_199, value_254)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_256 = local_t2p_l3915_bdf819814d_14
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = local_t2p_l3917_4b74573181_72
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_257, value_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_261 = local_t2p_l3917_4b74573181_72
                    value_262 = value_261
                _roots.operands[0].append(value_262)
                return value_262
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222 = False
def fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222(state, local_t2p_l3957_33d20604dc_0, local_t2p_l3958_6094eb2180_1, local_t2p_l3959_19b7942f9d_2, local_t2p_l3960_972edace4e_3, local_t2p_l3961_f2dc350e73_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222, unit_9e9201baafa1
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222 = True
    with state._heap.frame(state, (local_t2p_l3957_33d20604dc_0, local_t2p_l3958_6094eb2180_1, local_t2p_l3959_19b7942f9d_2, local_t2p_l3960_972edace4e_3, local_t2p_l3961_f2dc350e73_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3957_33d20604dc_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3961_f2dc350e73_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3958_6094eb2180_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3959_19b7942f9d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_32013____cff4f0f5c2(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9 = False
def fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9(state, local_t2p_l4083_183ff34114_0, local_t2p_l4084_e120cd5edc_1, local_t2p_l4085_ac4baa924a_2, local_t2p_l4086_c47bb3c511_3, local_t2p_l4087_a7fe9473eb_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9 = True
    with state._heap.frame(state, (local_t2p_l4083_183ff34114_0, local_t2p_l4084_e120cd5edc_1, local_t2p_l4085_ac4baa924a_2, local_t2p_l4086_c47bb3c511_3, local_t2p_l4087_a7fe9473eb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4083_183ff34114_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4087_a7fe9473eb_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4084_e120cd5edc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4085_ac4baa924a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_32518____73345f827b(state, value_7, value_9, value_11, value_13)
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
