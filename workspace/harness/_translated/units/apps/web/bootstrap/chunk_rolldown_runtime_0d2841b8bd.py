# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d = False
def fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("window")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(True)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("__ModuleLoader__")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l1_135d58562b_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1_135d58562b_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "load"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2_2f5406a576_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2_2f5406a576_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1_135d58562b_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2_2f5406a576_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l3_4724bf89c3_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l3_4724bf89c3_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l1_135d58562b_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2_2f5406a576_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l4_683efe3e44_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l4_683efe3e44_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l4_683efe3e44_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("id")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = "@deepseek-ai/dsh-client-ui-react"
                                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_30, value_31, value_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l4_683efe3e44_27
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("chunk")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = "client.rolldown-runtime.js"
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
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
                                    value_43 = local_t2p_l4_683efe3e44_27
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("factory")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("factory")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("require=>{var module={exports:{}};var exports=module.exports;var __create=Object.create;var __defProp=Object.defineProperty;var __getOwnPropDesc=Object.getOwnPropertyDescriptor;var __getOwnPropNames=Object.getOwnPropertyNames;var __getProtoOf=Object.getPrototypeOf;var __hasOwnProp=Object.prototype.hasOwnProperty;var __commonJSMin=(cb,mod)=>()=>(mod||(cb((mod={exports:{}}).exports,mod),cb=null),mod.exports);var __exportAll=(all,no_symbols)=>{let target={};for(var name in all){__defProp(target,name,{get:all[name],enumerable:true})}if(!no_symbols){__defProp(target,Symbol.toStringTag,{value:`Module`})}return target};var __copyProps=(to,from,except,desc)=>{if(from&&typeof from===`object`||typeof from===`function`){for(var keys=__getOwnPropNames(from),i=0,n=keys.length,key;i<n;i++){key=keys[i];if(!__hasOwnProp.call(to,key)&&key!==except){__defProp(to,key,{get:(k=>from[k]).bind(null,key),enumerable:!(desc=__getOwnPropDesc(from,key))||desc.enumerable})}}}return to};var __toESM=(mod,isNodeMode,target)=>(target=mod!=null?__create(__getProtoOf(mod)):{},__copyProps(isNodeMode||!mod||!mod.__esModule?__defProp(target,`default`,{value:mod,enumerable:true}):target,mod));Object.defineProperty(exports,\"n\",{enumerable:true,get:function(){return __exportAll}});Object.defineProperty(exports,\"r\",{enumerable:true,get:function(){return __toESM}});Object.defineProperty(exports,\"t\",{enumerable:true,get:function(){return __commonJSMin}});return module.exports}")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(False)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(True)
                                    _stmt_stack[-1].append(value_50)
                                    def value_51():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_51()
                                        return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737), (state, ))
                                    value_52 = _roots.keep(value_51())
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_46, value_47, value_48, value_49, value_50, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_44, value_45, value_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = local_t2p_l4_683efe3e44_27
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_59], 1))
                            local_t2p_l5_b0cb50bf84_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l5_b0cb50bf84_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_64)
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
            return None
        except _Return as returned:
            return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_top_1573__b24907b22e(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_top_1573__b24907b22e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d(state)
                local_t2p_l6_67104717c4_1 = value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = fn_chunk_rolldown_runtime_mjs_t2p_top_1573__b24907b22e(state)
                local_t2p_l7_cf2c831fd4_3 = value_3
            except (_Return, _Thrown) as _stmt_error:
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

def fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7"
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_module_ev_c17a380ae8 = False
def fn_chunk_rolldown_runtime_mjs_t2p_module_ev_c17a380ae8(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_ev_c17a380ae8"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_module_ev_c17a380ae8, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_module_ev_c17a380ae8:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_module_ev_c17a380ae8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557.get()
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
                value_4 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557.get()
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
                value_7 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557.get()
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

def fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l9_48b1474cb7_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l9_48b1474cb7_1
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

def fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa"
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l12_ce5cecb714_1.get()
                                if value_6 is None:
                                    raise PortableFault(1, None)
                                value_7 = value_6.get()
                                local_t2p_l16_0ee134e0ea_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_7)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = local_t2p_l16_0ee134e0ea_7
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                            if value_11:
                                value_13 = local_t2p_l16_0ee134e0ea_7
                                value_12 = value_13
                            else:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_14 = local_t2p_l11_3de17e38ad_0.get()
                                        _stmt_stack[-1].append(value_14)
                                        if value_14 is None:
                                            raise PortableFault(1, None)
                                        value_15 = value_14.get()
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = _Cell(value_15)
                                        _stmt_stack[-1].append(value_16)
                                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = _Cell(value_17)
                                        _stmt_stack[-1].append(value_18)
                                        def value_19():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                        _stmt_stack[-1].append(value_20)
                                                                        local_t2p_l17_abcbcd630c_20 = value_20
                                                                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_20)
                                                                    with _roots.heap.statement_context:
                                                                        value_22 = local_t2p_l17_abcbcd630c_20
                                                                        value_23 = _Cell(value_22)
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = _Cell("exports")
                                                                        _stmt_stack[-1].append(value_24)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                _stmt_stack[-1].append(value_25)
                                                                                local_t2p_l18_8601e4b9fd_25 = value_25
                                                                                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_25)
                                                                            value_27 = local_t2p_l18_8601e4b9fd_25
                                                                            value_28 = value_27
                                                                        value_29 = _Cell(value_28)
                                                                        _stmt_stack[-1].append(value_29)
                                                                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_23, value_24, value_29)
                                                                    value_31 = local_t2p_l17_abcbcd630c_20
                                                                    value_32 = value_31
                                                                local_t2p_l19_4c1a73dcb3_32 = value_32
                                                                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_32)
                                                            try:
                                                                value_34 = local_t2p_l12_ce5cecb714_1.get()
                                                                value_35 = local_t2p_l19_4c1a73dcb3_32
                                                                if value_34 is None:
                                                                    raise PortableFault(1, None)
                                                                value_34.value = value_35
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_36 = local_t2p_l19_4c1a73dcb3_32
                                                            value_37 = value_36
                                                        value_38 = _roots.keep(value_37)
                                                    value_39 = _Cell(value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _Cell("exports")
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = _Cell(value_41)
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = local_t2p_l12_ce5cecb714_1.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    if value_43 is None:
                                                        raise PortableFault(1, None)
                                                    value_44 = value_43.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = _roots.keep(_Vector([value_42, value_45], 2))
                                                    local_t2p_l20_414de710bd_46 = _roots.bind(_Cell(value_46))
                                                value_48 = _roots.keep(local_t2p_l20_414de710bd_46)
                                                value_49 = value_48
                                            return value_49
                                        value_50 = _roots.keep(value_19())
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell("cb")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(True)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_51, value_52, value_53)
                                        _stmt_stack[-1].append(value_54)
                                    with _roots.heap.scope_context:
                                        def value_55():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    local_t2p_l21_5df930dc86_56 = value_56
                                                    _roots.scopes[-1].append(local_t2p_l21_5df930dc86_56)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_58 = local_t2p_l11_3de17e38ad_0.get()
                                                    value_59 = local_t2p_l21_5df930dc86_56
                                                    if value_58 is None:
                                                        raise PortableFault(1, None)
                                                    value_58.value = value_59
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_60 = local_t2p_l21_5df930dc86_56
                                                value_61 = value_60
                                            return value_61
                                        value_62 = _roots.keep(value_55())
                                        value_63 = value_62
                                    value_64 = _roots.keep(value_63)
                                value_12 = value_64
                            value_65 = _roots.keep(value_12)
                    value_66 = local_t2p_l12_ce5cecb714_1.get()
                    _stmt_stack[-1].append(value_66)
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell("exports")
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = value_70
                _roots.operands[0].append(value_71)
                return value_71
            return None
        except _Return as returned:
            return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4, local_t2p_l27_bbe1d21ecf_5):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578"
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4, local_t2p_l27_bbe1d21ecf_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l23_70c7383ef8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l27_bbe1d21ecf_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l24_80c640f929_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l25_e68f9c066f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e, unit_4d89f1d7a209
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("()=>(mod||(cb((mod={exports:{}}).exports,mod),cb=null),mod.exports)")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _roots.keep(local_t2p_l31_c45a39a612_3)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _roots.keep(local_t2p_l32_adacdc6612_4)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_15(value_17, value_19)
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578), (state, capture0, capture1,))
                value_20 = _roots.keep(value_15(value_12, value_14))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_7, value_8, value_9, value_10, value_21)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9, unit_c5fed1039dd5
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3, local_t2p_l41_2e65edf862_4, local_t2p_l42_cf6373f4d7_5):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3, local_t2p_l41_2e65edf862_4, local_t2p_l42_cf6373f4d7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("target")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l43_afdf41e8b9_9 = value_9
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("name")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l44_98e87f3811_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l44_98e87f3811_13.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_20 = local_t2p_l43_afdf41e8b9_9
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l45_43479e4ff3_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l45_43479e4ff3_22
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l41_2e65edf862_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForInStart_311467____f42141f7ad(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l46_1d7e83e9bb_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_32 = local_t2p_l46_1d7e83e9bb_30
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsForInNext_315269____5691483638(state, value_33)
                                value_35 = value_34
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_35:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l44_98e87f3811_13.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = local_t2p_l46_1d7e83e9bb_30
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInValue_315845____2378904798(state, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_37, value_41)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_43 = local_t2p_l37_91a9f6584d_0.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_49 = local_t2p_l43_afdf41e8b9_9
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = local_t2p_l44_98e87f3811_13.get()
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            def value_57():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_58 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_58)
                                                        local_t2p_l47_e24738c294_58 = value_58
                                                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_58)
                                                    with _roots.heap.statement_context:
                                                        value_60 = local_t2p_l47_e24738c294_58
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell("get")
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l41_2e65edf862_4.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = _Cell(value_63)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = local_t2p_l44_98e87f3811_13.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_64, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_61, value_62, value_70)
                                                    with _roots.heap.statement_context:
                                                        value_72 = local_t2p_l47_e24738c294_58
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell("enumerable")
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = True
                                                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_73, value_74, value_77)
                                                    value_79 = local_t2p_l47_e24738c294_58
                                                    value_80 = value_79
                                                return value_80
                                            value_81 = _roots.keep(value_57())
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _roots.keep(_Vector([value_52, value_56, value_82], 3))
                                            local_t2p_l48_6e13c3f6c3_83 = _roots.bind(_Cell(value_83))
                                        value_85 = _roots.keep(local_t2p_l48_6e13c3f6c3_83)
                                        value_86 = value_85
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell("__defProp")
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(True)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_46, value_48, value_87, value_88, value_89)
                                    _stmt_stack[-1].append(value_90)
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
                value_91 = local_t2p_l42_cf6373f4d7_5.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_92)
                value_94 = not (value_93)
                value_95 = value_94
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l37_91a9f6584d_0.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l43_afdf41e8b9_9
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(True)
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_109, value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell("toStringTag")
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_112, value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_116 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_116)
                                        local_t2p_l49_dfa465f779_116 = value_116
                                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_116)
                                    with _roots.heap.statement_context:
                                        value_118 = local_t2p_l49_dfa465f779_116
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell("value")
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = "Module"
                                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_119, value_120, value_123)
                                    value_125 = local_t2p_l49_dfa465f779_116
                                    value_126 = value_125
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _roots.keep(_Vector([value_108, value_115, value_127], 3))
                                local_t2p_l50_a93244f920_128 = _roots.bind(_Cell(value_128))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_130 = _roots.keep(local_t2p_l50_a93244f920_128)
                            value_131 = value_130
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("__defProp")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(True)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_102, value_104, value_132, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l43_afdf41e8b9_9
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                _stmt_stack[-1].append(value_138)
                _roots.operands[0].append(value_138)
                return value_138
            except (_Return, _Thrown) as _stmt_error:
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
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_139)
                return value_139
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, local_t2p_l55_88de113ff7_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405, unit_c5fed1039dd5
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405 = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, local_t2p_l55_88de113ff7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l51_495981ac44_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l55_88de113ff7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l52_4223434bf1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l53_5fc9cb59f5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l55_88de113ff7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l55_88de113ff7_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4, unit_8bbb157562b1
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4 = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l60_9f8a8b22eb_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_7, value_9)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, local_t2p_l65_f9c133897b_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006, unit_c5fed1039dd5
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006 = True
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, local_t2p_l65_f9c133897b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l61_2f58a2b6a6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l65_f9c133897b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l62_b3013a9588_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l63_db453540ac_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l65_f9c133897b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4, local_t2p_l71_410ee583b3_5, local_t2p_l72_8a8b358134_6, local_t2p_l73_0c46b7f83c_7, local_t2p_l74_dfd2936577_8, local_t2p_l75_8904cfc5f1_9, local_t2p_l76_7abea40ec6_10):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e = True
    with state._heap.frame(state, (local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4, local_t2p_l71_410ee583b3_5, local_t2p_l72_8a8b358134_6, local_t2p_l73_0c46b7f83c_7, local_t2p_l74_dfd2936577_8, local_t2p_l75_8904cfc5f1_9, local_t2p_l76_7abea40ec6_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("keys")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l77_93acd82ba8_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l77_93acd82ba8_14.get()
                _stmt_stack[-1].append(value_16)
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
                value_21 = _Cell("i")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l78_74f2c69a00_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l78_74f2c69a00_23.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = _Cell("n")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l79_e582939d8a_32 = value_32
                _roots.scopes[-1].append(local_t2p_l79_e582939d8a_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l79_e582939d8a_32
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = _Cell("key")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l80_57d75c6e32_41 = _roots.bind(_Cell(value_41))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l80_57d75c6e32_41.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_48 = local_t2p_l74_dfd2936577_8.get()
                                local_t2p_l81_ac80d6242e_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_48)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_50 = local_t2p_l81_ac80d6242e_48
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                            if value_52:
                                value_54 = local_t2p_l74_dfd2936577_8.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_55)
                                value_57 = value_56
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = "object"
                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_59, value_62)
                                value_64 = value_63
                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                                _stmt_stack[-1].append(value_65)
                                value_53 = value_65
                            else:
                                value_66 = local_t2p_l81_ac80d6242e_48
                                value_53 = value_66
                            value_67 = _roots.keep(value_53)
                        local_t2p_l82_620cd159b2_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = local_t2p_l82_620cd159b2_67
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                    if value_71:
                        value_73 = local_t2p_l82_620cd159b2_67
                        value_72 = value_73
                    else:
                        value_74 = local_t2p_l74_dfd2936577_8.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_75)
                        value_77 = value_76
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = "function"
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_79, value_82)
                        value_84 = value_83
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_72 = value_85
                    value_86 = _roots.keep(value_72)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_87)
                if value_88:
                    with _roots.heap.statement_context:
                        _stmt_stack.append([])
                        try:
                            value_89 = local_t2p_l77_93acd82ba8_14.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l68_7c1e8a52bd_2.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            with _roots.heap.scope_context:
                                try:
                                    value_97 = local_t2p_l74_dfd2936577_8.get()
                                    value_98 = _Cell(value_97)
                                    value_99 = _Vector([value_98], 1)
                                    local_t2p_l83_8862fa430a_99 = _roots.bind(_Cell(value_99))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_101 = _roots.keep(local_t2p_l83_8862fa430a_99)
                                value_102 = value_101
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell("__getOwnPropNames")
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(True)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_94, value_96, value_103, value_104, value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_90, value_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l78_74f2c69a00_23.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = 0.0
                            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_111,))
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_110, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_115 = local_t2p_l79_e582939d8a_32
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l77_93acd82ba8_14.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell("length")
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_116, value_123)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_125 = local_t2p_l78_74f2c69a00_23.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = local_t2p_l79_e582939d8a_32
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell("Lt")
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_128, value_132, value_133)
                                    value_135 = value_134
                                    value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                                    value_139 = value_138
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_139:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        def value_140():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_141 = local_t2p_l77_93acd82ba8_14.get()
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = local_t2p_l78_74f2c69a00_23.get()
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = _Cell(value_145)
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_144, value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        local_t2p_l84_b80febd6a6_149 = value_149
                                                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_149)
                                                    with _roots.heap.statement_context:
                                                        value_151 = local_t2p_l80_57d75c6e32_41.get()
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _Cell(value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l84_b80febd6a6_149
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_152, value_154)
                                                    value_156 = local_t2p_l84_b80febd6a6_149
                                                    value_157 = value_156
                                                value_158 = _roots.keep(value_157)
                                            return value_158
                                        value_159 = _roots.keep(value_140())
                                    with _roots.heap.statement_context:
                                        def value_160():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_161 = local_t2p_l69_b7c6e616fa_3.get()
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = _Cell(value_161)
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            local_t2p_l85_d19e62c43f_163 = value_163
                                                            _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_163)
                                                        with _roots.heap.statement_context:
                                                            value_165 = local_t2p_l85_d19e62c43f_163
                                                            value_166 = _Cell(value_165)
                                                            _stmt_stack[-1].append(value_166)
                                                            value_167 = "call"
                                                            value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = _Cell(value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_166, value_169)
                                                            _stmt_stack[-1].append(value_170)
                                                            local_t2p_l86_e42fdd540d_170 = value_170
                                                            _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_170)
                                                        with _roots.heap.statement_context:
                                                            value_172 = local_t2p_l85_d19e62c43f_163
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = local_t2p_l86_e42fdd540d_170
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_173, value_175)
                                                            _stmt_stack[-1].append(value_176)
                                                            local_t2p_l87_b8501ed3b0_176 = value_176
                                                            _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_176)
                                                        value_178 = local_t2p_l87_b8501ed3b0_176
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = local_t2p_l85_d19e62c43f_163
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = local_t2p_l86_e42fdd540d_170
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l73_0c46b7f83c_7.get()
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = local_t2p_l80_57d75c6e32_41.get()
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = _roots.keep(_Vector([value_185, value_189], 2))
                                                                local_t2p_l88_53a4f681e3_190 = _roots.bind(_Cell(value_190))
                                                            value_192 = _roots.keep(local_t2p_l88_53a4f681e3_190)
                                                            value_193 = value_192
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_179, value_181, value_183, value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = value_195
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_197)
                                                    value_199 = not (value_198)
                                                    value_200 = value_199
                                                    value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_200,))
                                                    _stmt_stack[-1].append(value_201)
                                                    local_t2p_l89_8ab40717a2_201 = value_201
                                                    _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_201)
                                                value_203 = local_t2p_l89_8ab40717a2_201
                                                value_204 = _Cell(value_203)
                                                _stmt_stack[-1].append(value_204)
                                                value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_204)
                                                if value_205:
                                                    value_207 = local_t2p_l80_57d75c6e32_41.get()
                                                    _stmt_stack[-1].append(value_207)
                                                    value_208 = _Cell(value_207)
                                                    _stmt_stack[-1].append(value_208)
                                                    value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = _Cell(value_209)
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = local_t2p_l75_8904cfc5f1_9.get()
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = _Cell(value_211)
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_210, value_212)
                                                    value_214 = not (value_213)
                                                    value_215 = value_214
                                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_215,))
                                                    _stmt_stack[-1].append(value_216)
                                                    value_206 = value_216
                                                else:
                                                    value_217 = local_t2p_l89_8ab40717a2_201
                                                    value_206 = value_217
                                                value_218 = _roots.keep(value_206)
                                            return value_218
                                        value_219 = _roots.keep(value_160())
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_220)
                                        if value_221:
                                            def value_222():
                                                with _roots.heap.statement_context:
                                                    value_223 = local_t2p_l66_5e235f308e_0.get()
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = _Cell(value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = _Cell(value_227)
                                                    _stmt_stack[-1].append(value_228)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_229 = local_t2p_l73_0c46b7f83c_7.get()
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = local_t2p_l80_57d75c6e32_41.get()
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = _Cell(value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232)
                                                            _stmt_stack[-1].append(value_233)
                                                            value_234 = _Cell(value_233)
                                                            _stmt_stack[-1].append(value_234)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_235 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    local_t2p_l90_7eadb0def4_235 = value_235
                                                                    _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_235)
                                                                with _roots.heap.statement_context:
                                                                    value_237 = local_t2p_l90_7eadb0def4_235
                                                                    value_238 = _Cell(value_237)
                                                                    _stmt_stack[-1].append(value_238)
                                                                    value_239 = _Cell("get")
                                                                    _stmt_stack[-1].append(value_239)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_240 = _Cell("")
                                                                            _stmt_stack[-1].append(value_240)
                                                                            value_241 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_241)
                                                                            value_242 = _Cell("k=>from[k]")
                                                                            _stmt_stack[-1].append(value_242)
                                                                            value_243 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_243)
                                                                            value_244 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_244)
                                                                            value_245 = local_t2p_l74_dfd2936577_8.get()
                                                                            _stmt_stack[-1].append(value_245)
                                                                            value_246 = _Cell(value_245)
                                                                            _stmt_stack[-1].append(value_246)
                                                                            def value_247(capture0):
                                                                                def invoke(argument1, argument2, argument3, argument4):
                                                                                    return fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                def clone():
                                                                                    value_248 = capture0.get()
                                                                                    value_249 = _storage._copy_e18b50ad06c684(value_248, True)
                                                                                    value_250 = _Cell(value_249)
                                                                                    return value_247(value_250)
                                                                                return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006), (state, capture0,))
                                                                            value_251 = _roots.keep(value_247(value_246))
                                                                            value_252 = _Cell(value_251)
                                                                            _stmt_stack[-1].append(value_252)
                                                                            value_253 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_240, value_241, value_242, value_243, value_244, value_252)
                                                                            _stmt_stack[-1].append(value_253)
                                                                            local_t2p_l91_73f9084c56_253 = value_253
                                                                            _roots.scopes[-1].append(local_t2p_l91_73f9084c56_253)
                                                                        with _roots.heap.statement_context:
                                                                            value_255 = local_t2p_l91_73f9084c56_253
                                                                            value_256 = _Cell(value_255)
                                                                            _stmt_stack[-1].append(value_256)
                                                                            value_257 = "bind"
                                                                            value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                                                                            _stmt_stack[-1].append(value_258)
                                                                            value_259 = _Cell(value_258)
                                                                            _stmt_stack[-1].append(value_259)
                                                                            value_260 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_256, value_259)
                                                                            _stmt_stack[-1].append(value_260)
                                                                            local_t2p_l92_887e886a3b_260 = value_260
                                                                            _roots.scopes[-1].append(local_t2p_l92_887e886a3b_260)
                                                                        with _roots.heap.statement_context:
                                                                            value_262 = local_t2p_l91_73f9084c56_253
                                                                            value_263 = _Cell(value_262)
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = local_t2p_l92_887e886a3b_260
                                                                            value_265 = _Cell(value_264)
                                                                            _stmt_stack[-1].append(value_265)
                                                                            value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_263, value_265)
                                                                            _stmt_stack[-1].append(value_266)
                                                                            local_t2p_l93_bae8f70828_266 = value_266
                                                                            _roots.scopes[-1].append(local_t2p_l93_bae8f70828_266)
                                                                        value_268 = local_t2p_l93_bae8f70828_266
                                                                        value_269 = _Cell(value_268)
                                                                        _stmt_stack[-1].append(value_269)
                                                                        value_270 = local_t2p_l91_73f9084c56_253
                                                                        value_271 = _Cell(value_270)
                                                                        _stmt_stack[-1].append(value_271)
                                                                        value_272 = local_t2p_l92_887e886a3b_260
                                                                        value_273 = _Cell(value_272)
                                                                        _stmt_stack[-1].append(value_273)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                _stmt_stack[-1].append(value_274)
                                                                                value_275 = _Cell(value_274)
                                                                                _stmt_stack[-1].append(value_275)
                                                                                value_276 = local_t2p_l80_57d75c6e32_41.get()
                                                                                _stmt_stack[-1].append(value_276)
                                                                                value_277 = _Cell(value_276)
                                                                                _stmt_stack[-1].append(value_277)
                                                                                value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277)
                                                                                _stmt_stack[-1].append(value_278)
                                                                                value_279 = _Cell(value_278)
                                                                                _stmt_stack[-1].append(value_279)
                                                                                value_280 = _roots.keep(_Vector([value_275, value_279], 2))
                                                                                local_t2p_l94_457d2acd90_280 = _roots.bind(_Cell(value_280))
                                                                            value_282 = _roots.keep(local_t2p_l94_457d2acd90_280)
                                                                            value_283 = value_282
                                                                        value_284 = _Cell(value_283)
                                                                        _stmt_stack[-1].append(value_284)
                                                                        value_285 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_269, value_271, value_273, value_284)
                                                                        _stmt_stack[-1].append(value_285)
                                                                        value_286 = value_285
                                                                    value_287 = _Cell(value_286)
                                                                    _stmt_stack[-1].append(value_287)
                                                                    value_288 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_238, value_239, value_287)
                                                                with _roots.heap.statement_context:
                                                                    value_289 = local_t2p_l90_7eadb0def4_235
                                                                    value_290 = _Cell(value_289)
                                                                    _stmt_stack[-1].append(value_290)
                                                                    value_291 = _Cell("enumerable")
                                                                    _stmt_stack[-1].append(value_291)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_292 = local_t2p_l67_c324e1f797_1.get()
                                                                                        _stmt_stack[-1].append(value_292)
                                                                                        value_293 = _Cell(value_292)
                                                                                        _stmt_stack[-1].append(value_293)
                                                                                        value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_293)
                                                                                        _stmt_stack[-1].append(value_294)
                                                                                        value_295 = _Cell(value_294)
                                                                                        _stmt_stack[-1].append(value_295)
                                                                                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                        _stmt_stack[-1].append(value_296)
                                                                                        value_297 = _Cell(value_296)
                                                                                        _stmt_stack[-1].append(value_297)
                                                                                        def value_298():
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_299 = local_t2p_l74_dfd2936577_8.get()
                                                                                                    _stmt_stack[-1].append(value_299)
                                                                                                    value_300 = _Cell(value_299)
                                                                                                    _stmt_stack[-1].append(value_300)
                                                                                                    value_301 = local_t2p_l80_57d75c6e32_41.get()
                                                                                                    _stmt_stack[-1].append(value_301)
                                                                                                    value_302 = _Cell(value_301)
                                                                                                    _stmt_stack[-1].append(value_302)
                                                                                                    value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302)
                                                                                                    _stmt_stack[-1].append(value_303)
                                                                                                    value_304 = _Cell(value_303)
                                                                                                    _stmt_stack[-1].append(value_304)
                                                                                                    value_305 = _roots.keep(_Vector([value_300, value_304], 2))
                                                                                                    local_t2p_l95_83189293b8_305 = _roots.bind(_Cell(value_305))
                                                                                                value_307 = _roots.keep(local_t2p_l95_83189293b8_305)
                                                                                                value_308 = value_307
                                                                                            return value_308
                                                                                        value_309 = _roots.keep(value_298())
                                                                                        value_310 = _Cell(value_309)
                                                                                        _stmt_stack[-1].append(value_310)
                                                                                        value_311 = _Cell("__getOwnPropDesc")
                                                                                        _stmt_stack[-1].append(value_311)
                                                                                        value_312 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_312)
                                                                                        value_313 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_295, value_297, value_310, value_311, value_312)
                                                                                        _stmt_stack[-1].append(value_313)
                                                                                        local_t2p_l96_15cb31a92e_313 = value_313
                                                                                        _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_313)
                                                                                    try:
                                                                                        value_315 = local_t2p_l96_15cb31a92e_313
                                                                                        local_t2p_l76_7abea40ec6_10.value = value_315
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_316 = local_t2p_l96_15cb31a92e_313
                                                                                    value_317 = value_316
                                                                                value_318 = _roots.keep(value_317)
                                                                            value_319 = _Cell(value_318)
                                                                            _stmt_stack[-1].append(value_319)
                                                                            value_320 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_319)
                                                                            value_321 = not (value_320)
                                                                            value_322 = value_321
                                                                            value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_322,))
                                                                            _stmt_stack[-1].append(value_323)
                                                                            local_t2p_l97_710aa6b62f_323 = value_323
                                                                            _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_323)
                                                                        value_325 = local_t2p_l97_710aa6b62f_323
                                                                        value_326 = _Cell(value_325)
                                                                        _stmt_stack[-1].append(value_326)
                                                                        value_327 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_326)
                                                                        if value_327:
                                                                            value_329 = local_t2p_l97_710aa6b62f_323
                                                                            value_328 = value_329
                                                                        else:
                                                                            value_330 = local_t2p_l76_7abea40ec6_10.get()
                                                                            _stmt_stack[-1].append(value_330)
                                                                            value_331 = _Cell(value_330)
                                                                            _stmt_stack[-1].append(value_331)
                                                                            value_332 = _Cell("enumerable")
                                                                            _stmt_stack[-1].append(value_332)
                                                                            value_333 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_331, value_332)
                                                                            _stmt_stack[-1].append(value_333)
                                                                            value_328 = value_333
                                                                        value_334 = _roots.keep(value_328)
                                                                    value_335 = _Cell(value_334)
                                                                    _stmt_stack[-1].append(value_335)
                                                                    value_336 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_290, value_291, value_335)
                                                                value_337 = local_t2p_l90_7eadb0def4_235
                                                                value_338 = value_337
                                                            value_339 = _Cell(value_338)
                                                            _stmt_stack[-1].append(value_339)
                                                            value_340 = _roots.keep(_Vector([value_230, value_234, value_339], 3))
                                                            local_t2p_l98_fb80d8a83a_340 = _roots.bind(_Cell(value_340))
                                                        value_342 = _roots.keep(local_t2p_l98_fb80d8a83a_340)
                                                        value_343 = value_342
                                                    value_344 = _Cell(value_343)
                                                    _stmt_stack[-1].append(value_344)
                                                    value_345 = _Cell("__defProp")
                                                    _stmt_stack[-1].append(value_345)
                                                    value_346 = _Cell(True)
                                                    _stmt_stack[-1].append(value_346)
                                                    value_347 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_226, value_228, value_344, value_345, value_346)
                                                    _stmt_stack[-1].append(value_347)
                                            value_222()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        def value_348():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_349 = local_t2p_l78_74f2c69a00_23.get()
                                                    _stmt_stack[-1].append(value_349)
                                                    value_350 = _Cell(value_349)
                                                    _stmt_stack[-1].append(value_350)
                                                    value_351 = _Cell("i")
                                                    _stmt_stack[-1].append(value_351)
                                                    value_352 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_350, value_351)
                                                    _stmt_stack[-1].append(value_352)
                                                    value_353 = _Cell(value_352)
                                                    _stmt_stack[-1].append(value_353)
                                                    value_354 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_353)
                                                    _stmt_stack[-1].append(value_354)
                                                    local_t2p_l99_92f082e013_354 = value_354
                                                    _roots.scopes[-1].append(local_t2p_l99_92f082e013_354)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_356 = local_t2p_l99_92f082e013_354
                                                    value_357 = _Cell(value_356)
                                                    _stmt_stack[-1].append(value_357)
                                                    value_358 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_358)
                                                    value_359 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_357, value_358)
                                                    _stmt_stack[-1].append(value_359)
                                                    local_t2p_l100_b145b592de_359 = value_359
                                                    _roots.scopes[-1].append(local_t2p_l100_b145b592de_359)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_361 = local_t2p_l78_74f2c69a00_23.get()
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = _Cell(value_361)
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = local_t2p_l100_b145b592de_359
                                                    value_364 = _Cell(value_363)
                                                    _stmt_stack[-1].append(value_364)
                                                    value_365 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_362, value_364)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_366 = local_t2p_l99_92f082e013_354
                                                value_367 = value_366
                                            return value_367
                                        value_368 = _roots.keep(value_348())
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_369 = local_t2p_l73_0c46b7f83c_7.get()
                _roots.operands[0].append(value_369)
                return value_369
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_370)
                return value_370
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, local_t2p_l105_94afa48e74_4, local_t2p_l106_ce297db04e_5, local_t2p_l107_4e12ac27c8_6, local_t2p_l108_d9cd7b3475_7):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e, unit_c5fed1039dd5
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, local_t2p_l105_94afa48e74_4, local_t2p_l106_ce297db04e_5, local_t2p_l107_4e12ac27c8_6, local_t2p_l108_d9cd7b3475_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l103_c6600a5705_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l104_7e36effbcb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l108_d9cd7b3475_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l105_94afa48e74_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l106_ce297db04e_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l108_d9cd7b3475_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l108_d9cd7b3475_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l108_d9cd7b3475_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l108_d9cd7b3475_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(3.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27, value_32, value_37, value_42)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4, local_t2p_l114_c1b047f1d0_5, local_t2p_l115_7d3eede67d_6, local_t2p_l116_1b5eaeac14_7, local_t2p_l117_eddef7ff3e_8, local_t2p_l118_0f6ac37989_9):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a = True
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4, local_t2p_l114_c1b047f1d0_5, local_t2p_l115_7d3eede67d_6, local_t2p_l116_1b5eaeac14_7, local_t2p_l117_eddef7ff3e_8, local_t2p_l118_0f6ac37989_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_11 = local_t2p_l116_1b5eaeac14_7.get()
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell(value_11)
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_12, value_14)
                                    value_16 = not (value_15)
                                    value_17 = value_16
                                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                                    if value_20:
                                        value_22 = local_t2p_l109_9cb708f1bd_0.get()
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = _Cell(value_22)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        def value_28():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_29 = local_t2p_l111_90fcc95819_2.get()
                                                    _stmt_stack[-1].append(value_29)
                                                    value_30 = _Cell(value_29)
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = _Cell(value_31)
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_33)
                                                    value_34 = _Cell(value_33)
                                                    _stmt_stack[-1].append(value_34)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_35 = local_t2p_l116_1b5eaeac14_7.get()
                                                            value_36 = _Cell(value_35)
                                                            value_37 = _Vector([value_36], 1)
                                                            local_t2p_l119_ee62bc8e3f_37 = _roots.bind(_Cell(value_37))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_39 = _roots.keep(local_t2p_l119_ee62bc8e3f_37)
                                                        value_40 = value_39
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = _Cell("__getProtoOf")
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = _Cell(True)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_32, value_34, value_41, value_42, value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = _roots.keep(_Vector([value_45], 1))
                                                    local_t2p_l120_83e9545801_46 = _roots.bind(_Cell(value_46))
                                                value_48 = _roots.keep(local_t2p_l120_83e9545801_46)
                                                value_49 = value_48
                                            return value_49
                                        value_50 = _roots.keep(value_28())
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell("__create")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(True)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_51, value_52, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_21 = value_54
                                    else:
                                        def value_55():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_56)
                                                    local_t2p_l121_e79894b9e9_56 = value_56
                                                    _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_56)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_58 = local_t2p_l121_e79894b9e9_56
                                                value_59 = value_58
                                            return value_59
                                        value_60 = _roots.keep(value_55())
                                        value_21 = value_60
                                    local_t2p_l122_6062ad4e09_60 = value_21
                                    _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_60)
                                try:
                                    value_62 = local_t2p_l122_6062ad4e09_60
                                    local_t2p_l118_0f6ac37989_9.value = value_62
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_63 = local_t2p_l122_6062ad4e09_60
                                value_64 = value_63
                            value_65 = _roots.keep(value_64)
                    value_66 = local_t2p_l112_d2555c70f0_3.get()
                    _stmt_stack[-1].append(value_66)
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_70)
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_72 = local_t2p_l117_eddef7ff3e_8.get()
                                    local_t2p_l123_b768544202_72 = _roots.bind(_Cell(value_72))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_74 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_74:
                                            break
                                        try:
                                            def value_75():
                                                with _roots.heap.statement_context:
                                                    value_76 = local_t2p_l123_b768544202_72.get()
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_77)
                                                    value_79 = not (value_78)
                                                    if value_79:
                                                        with _roots.heap.statement_context:
                                                            value_80 = local_t2p_l116_1b5eaeac14_7.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = _Cell(value_80)
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_81)
                                                            value_83 = not (value_82)
                                                            value_84 = value_83
                                                            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
                                                            _stmt_stack[-1].append(value_85)
                                                            local_t2p_l123_b768544202_72.value = value_85
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_86 = local_t2p_l123_b768544202_72.get()
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_87)
                                                    value_89 = not (value_88)
                                                    if value_89:
                                                        with _roots.heap.statement_context:
                                                            value_90 = local_t2p_l116_1b5eaeac14_7.get()
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = _Cell("__esModule")
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell(value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_94)
                                                            value_96 = not (value_95)
                                                            value_97 = value_96
                                                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                                                            _stmt_stack[-1].append(value_98)
                                                            local_t2p_l123_b768544202_72.value = value_98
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
                                            value_75()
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
                                value_99 = local_t2p_l123_b768544202_72.get()
                                _stmt_stack[-1].append(value_99)
                                value_100 = value_99
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                            if value_102:
                                value_104 = local_t2p_l110_ea352cdc7a_1.get()
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_110 = local_t2p_l118_0f6ac37989_9.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = "default"
                                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        def value_115():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_116 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_116)
                                                    local_t2p_l124_90f030d837_116 = value_116
                                                    _roots.scopes[-1].append(local_t2p_l124_90f030d837_116)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_118 = local_t2p_l124_90f030d837_116
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _Cell("value")
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = local_t2p_l116_1b5eaeac14_7.get()
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_119, value_120, value_122)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_124 = local_t2p_l124_90f030d837_116
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _Cell("enumerable")
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = True
                                                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_127,))
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = _Cell(value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_129)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_131 = local_t2p_l124_90f030d837_116
                                                value_132 = value_131
                                            return value_132
                                        value_133 = _roots.keep(value_115())
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _roots.keep(_Vector([value_111, value_114, value_134], 3))
                                        local_t2p_l125_dfc203f750_135 = _roots.bind(_Cell(value_135))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_137 = _roots.keep(local_t2p_l125_dfc203f750_135)
                                    value_138 = value_137
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell("__defProp")
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(True)
                                _stmt_stack[-1].append(value_141)
                                value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_107, value_109, value_139, value_140, value_141)
                                _stmt_stack[-1].append(value_142)
                                value_103 = value_142
                            else:
                                value_143 = local_t2p_l118_0f6ac37989_9.get()
                                _stmt_stack[-1].append(value_143)
                                value_103 = value_143
                            value_144 = _Cell(value_103)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l116_1b5eaeac14_7.get()
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _roots.keep(_Vector([value_144, value_146], 2))
                            local_t2p_l126_a538c967b7_147 = _roots.bind(_Cell(value_147))
                        value_149 = _roots.keep(local_t2p_l126_a538c967b7_147)
                        value_150 = value_149
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = _Cell("__copyProps")
                    _stmt_stack[-1].append(value_152)
                    value_153 = _Cell(True)
                    _stmt_stack[-1].append(value_153)
                    value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_69, value_71, value_151, value_152, value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = value_154
                _roots.operands[0].append(value_155)
                return value_155
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, local_t2p_l132_5f21fb8a24_5, local_t2p_l133_93c8fd8dd5_6, local_t2p_l134_a802cd0be7_7):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117, unit_c5fed1039dd5
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117 = True
    with state._heap.frame(state, (local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, local_t2p_l132_5f21fb8a24_5, local_t2p_l133_93c8fd8dd5_6, local_t2p_l134_a802cd0be7_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l127_ca7e0756c7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l128_3a025aedb1_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l129_56603719a4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l130_57da4bd172_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l134_a802cd0be7_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l131_8161343142_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l132_5f21fb8a24_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l134_a802cd0be7_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l134_a802cd0be7_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l134_a802cd0be7_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27, value_32, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, local_t2p_l138_ca7e7b6362_3, local_t2p_l139_5521bc3a57_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27 = True
    with state._heap.frame(state, (local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, local_t2p_l138_ca7e7b6362_3, local_t2p_l139_5521bc3a57_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l135_096085a258_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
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
            try:
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

def fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7"
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l144_afba9a0f90_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l141_870182163f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l142_7614050236_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l143_6d81c35155_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531 = True
    with state._heap.frame(state, (local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l145_0cd52f4c23_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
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
            try:
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

def fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51"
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
                value_14 = local_t2p_l153_32630c5be0_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, local_t2p_l159_6525af1b89_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3 = True
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, local_t2p_l159_6525af1b89_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l155_a896252f35_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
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
            try:
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

def fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e"
    with state._heap.frame(state, (local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l160_dba3228c45_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l164_eedf7b2887_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l161_56399994a4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l162_8080691cd2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l163_2b47db7f96_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a = True
    with state._heap.frame(state, (local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3,)) as _roots:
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
                local_t2p_l169_cfb1510321_7 = value_7
                _roots.scopes[-1].append(local_t2p_l169_cfb1510321_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l169_cfb1510321_7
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
                value_14 = _Cell("exports")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l170_ee05324780_16 = value_16
                _roots.scopes[-1].append(local_t2p_l170_ee05324780_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l170_ee05324780_16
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
                value_23 = _Cell("__create")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l171_a234491217_25 = value_25
                _roots.scopes[-1].append(local_t2p_l171_a234491217_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l171_a234491217_25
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
                value_32 = _Cell("__defProp")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l172_329f1406cf_34 = value_34
                _roots.scopes[-1].append(local_t2p_l172_329f1406cf_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l172_329f1406cf_34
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
                value_41 = _Cell("__getOwnPropDesc")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l173_06567c6827_43 = value_43
                _roots.scopes[-1].append(local_t2p_l173_06567c6827_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l173_06567c6827_43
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
                value_50 = _Cell("__getOwnPropNames")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l174_40543aba3e_52 = value_52
                _roots.scopes[-1].append(local_t2p_l174_40543aba3e_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l174_40543aba3e_52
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
                value_59 = _Cell("__getProtoOf")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l175_9a4619eb6b_61 = value_61
                _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l175_9a4619eb6b_61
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
                value_68 = _Cell("__hasOwnProp")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l176_e12fe5541c_70 = value_70
                _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l176_e12fe5541c_70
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
                value_77 = _Cell("__commonJSMin")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l177_6943ff4e80_79 = value_79
                _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l177_6943ff4e80_79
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
                value_86 = _Cell("__exportAll")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l178_3fae759af4_88 = value_88
                _roots.scopes[-1].append(local_t2p_l178_3fae759af4_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l178_3fae759af4_88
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
                value_95 = _Cell("__copyProps")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                local_t2p_l179_3f91bb9e57_97 = value_97
                _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l179_3f91bb9e57_97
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
                value_104 = _Cell("__toESM")
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(True)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_104, value_105)
                _stmt_stack[-1].append(value_106)
                local_t2p_l180_1b5db7117d_106 = value_106
                _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_106)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_108 = local_t2p_l180_1b5db7117d_106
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
                value_113 = local_t2p_l169_cfb1510321_7
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_115 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l181_d33c509333_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l181_d33c509333_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l181_d33c509333_115
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("exports")
                        _stmt_stack[-1].append(value_119)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_120 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l182_cadb927072_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l182_cadb927072_120)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_122 = local_t2p_l182_cadb927072_120
                            value_123 = value_122
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_118, value_119, value_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = local_t2p_l181_d33c509333_115
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_114, value_128)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l170_ee05324780_16
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l169_cfb1510321_7
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("exports")
                _stmt_stack[-1].append(value_136)
                value_137 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_131, value_138)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = local_t2p_l171_a234491217_25
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("Object")
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(True)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_142, value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("create")
                _stmt_stack[-1].append(value_146)
                value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_141, value_148)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l172_329f1406cf_34
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("Object")
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(True)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_152, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_156)
                value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_155, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_151, value_158)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l173_06567c6827_43
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("Object")
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(True)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_162, value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("getOwnPropertyDescriptor")
                _stmt_stack[-1].append(value_166)
                value_167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_165, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_161, value_168)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l174_40543aba3e_52
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("Object")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(True)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_172, value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell("getOwnPropertyNames")
                _stmt_stack[-1].append(value_176)
                value_177 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_175, value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_171, value_178)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_180 = local_t2p_l175_9a4619eb6b_61
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("Object")
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(True)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_182, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_186)
                value_187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_185, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_181, value_188)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_190 = local_t2p_l176_e12fe5541c_70
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("Object")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(True)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_192, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("prototype")
                _stmt_stack[-1].append(value_196)
                value_197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_195, value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_199)
                value_200 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_198, value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_191, value_201)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_203 = local_t2p_l177_6943ff4e80_79
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("__commonJSMin")
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(2.0)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("(cb,mod)=>()=>(mod||(cb((mod={exports:{}}).exports,mod),cb=null),mod.exports)")
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(False)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(True)
                _stmt_stack[-1].append(value_209)
                def value_210():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_210()
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9), (state, ))
                value_211 = _roots.keep(value_210())
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_205, value_206, value_207, value_208, value_209, value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_204, value_214)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_216 = local_t2p_l178_3fae759af4_88
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell("__exportAll")
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(2.0)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("(all,no_symbols)=>{let target={};for(var name in all){__defProp(target,name,{get:all[name],enumerable:true})}if(!no_symbols){__defProp(target,Symbol.toStringTag,{value:`Module`})}return target}")
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(False)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(True)
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l172_329f1406cf_34
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                def value_225(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_226 = capture0.get()
                        value_227 = _Cell(value_226)
                        return value_225(value_227)
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405), (state, capture0,))
                value_228 = _roots.keep(value_225(value_224))
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_218, value_219, value_220, value_221, value_222, value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_217, value_231)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_233 = local_t2p_l179_3f91bb9e57_97
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("__copyProps")
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(4.0)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell("(to,from,except,desc)=>{if(from&&typeof from===`object`||typeof from===`function`){for(var keys=__getOwnPropNames(from),i=0,n=keys.length,key;i<n;i++){key=keys[i];if(!__hasOwnProp.call(to,key)&&key!==except){__defProp(to,key,{get:(k=>from[k]).bind(null,key),enumerable:!(desc=__getOwnPropDesc(from,key))||desc.enumerable})}}}return to}")
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell(False)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(True)
                _stmt_stack[-1].append(value_239)
                value_240 = local_t2p_l172_329f1406cf_34
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = local_t2p_l173_06567c6827_43
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = local_t2p_l174_40543aba3e_52
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = local_t2p_l176_e12fe5541c_70
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                def value_248(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_249 = capture0.get()
                        value_250 = _Cell(value_249)
                        value_251 = capture1.get()
                        value_252 = _Cell(value_251)
                        value_253 = capture2.get()
                        value_254 = _Cell(value_253)
                        value_255 = capture3.get()
                        value_256 = _Cell(value_255)
                        return value_248(value_250, value_252, value_254, value_256)
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e), (state, capture0, capture1, capture2, capture3,))
                value_257 = _roots.keep(value_248(value_241, value_243, value_245, value_247))
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_235, value_236, value_237, value_238, value_239, value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_234, value_260)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_262 = local_t2p_l180_1b5db7117d_106
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("__toESM")
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(3.0)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell("(mod,isNodeMode,target)=>(target=mod!=null?__create(__getProtoOf(mod)):{},__copyProps(isNodeMode||!mod||!mod.__esModule?__defProp(target,`default`,{value:mod,enumerable:true}):target,mod))")
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(False)
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(True)
                _stmt_stack[-1].append(value_268)
                value_269 = local_t2p_l171_a234491217_25
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l172_329f1406cf_34
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = local_t2p_l175_9a4619eb6b_61
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = local_t2p_l179_3f91bb9e57_97
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                def value_277(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_278 = capture0.get()
                        value_279 = _Cell(value_278)
                        value_280 = capture1.get()
                        value_281 = _Cell(value_280)
                        value_282 = capture2.get()
                        value_283 = _Cell(value_282)
                        value_284 = capture3.get()
                        value_285 = _Cell(value_284)
                        return value_277(value_279, value_281, value_283, value_285)
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117), (state, capture0, capture1, capture2, capture3,))
                value_286 = _roots.keep(value_277(value_270, value_272, value_274, value_276))
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_264, value_265, value_266, value_267, value_268, value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_263, value_289)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_291 = _Cell("Object")
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(True)
                        _stmt_stack[-1].append(value_292)
                        value_293 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_291, value_292)
                        _stmt_stack[-1].append(value_293)
                        local_t2p_l183_c8ce4b4dfb_293 = value_293
                        _roots.scopes[-1].append(local_t2p_l183_c8ce4b4dfb_293)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_295 = local_t2p_l183_c8ce4b4dfb_293
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = "defineProperty"
                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_297,))
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_296, value_299)
                        _stmt_stack[-1].append(value_300)
                        local_t2p_l184_b59a86a168_300 = value_300
                        _roots.scopes[-1].append(local_t2p_l184_b59a86a168_300)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l183_c8ce4b4dfb_293
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = local_t2p_l184_b59a86a168_300
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_303, value_305)
                        _stmt_stack[-1].append(value_306)
                        local_t2p_l185_cf50a3ed13_306 = value_306
                        _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_306)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_308 = local_t2p_l185_cf50a3ed13_306
                    value_309 = _Cell(value_308)
                    _stmt_stack[-1].append(value_309)
                    value_310 = local_t2p_l183_c8ce4b4dfb_293
                    value_311 = _Cell(value_310)
                    _stmt_stack[-1].append(value_311)
                    value_312 = local_t2p_l184_b59a86a168_300
                    value_313 = _Cell(value_312)
                    _stmt_stack[-1].append(value_313)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_314 = local_t2p_l170_ee05324780_16
                            value_315 = _Cell(value_314)
                            _stmt_stack[-1].append(value_315)
                            value_316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = _Cell(value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = "n"
                            value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
                            _stmt_stack[-1].append(value_319)
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_321 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_321)
                                    local_t2p_l186_9ff616a9ae_321 = value_321
                                    _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_321)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_323 = local_t2p_l186_9ff616a9ae_321
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _Cell("enumerable")
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = True
                                    value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_326,))
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_324, value_325, value_328)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_330 = local_t2p_l186_9ff616a9ae_321
                                    value_331 = _Cell(value_330)
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell("get")
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = _Cell("get")
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = _Cell("function(){return __exportAll}")
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(True)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(True)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = local_t2p_l178_3fae759af4_88
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    def value_340(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_341 = capture0.get()
                                            value_342 = _Cell(value_341)
                                            return value_340(value_342)
                                        return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7), (state, capture0,))
                                    value_343 = _roots.keep(value_340(value_339))
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_333, value_334, value_335, value_336, value_337, value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = _Cell(value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_331, value_332, value_346)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_348 = local_t2p_l186_9ff616a9ae_321
                                value_349 = value_348
                            value_350 = _Cell(value_349)
                            _stmt_stack[-1].append(value_350)
                            value_351 = _roots.keep(_Vector([value_317, value_320, value_350], 3))
                            local_t2p_l187_a8ac76b31e_351 = _roots.bind(_Cell(value_351))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_353 = _roots.keep(local_t2p_l187_a8ac76b31e_351)
                        value_354 = value_353
                    value_355 = _Cell(value_354)
                    _stmt_stack[-1].append(value_355)
                    value_356 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_309, value_311, value_313, value_355)
                    _stmt_stack[-1].append(value_356)
                    value_357 = value_356
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_358 = _Cell("Object")
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell(True)
                        _stmt_stack[-1].append(value_359)
                        value_360 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_358, value_359)
                        _stmt_stack[-1].append(value_360)
                        local_t2p_l188_42f5e9db0d_360 = value_360
                        _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_360)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_362 = local_t2p_l188_42f5e9db0d_360
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = "defineProperty"
                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_364,))
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_363, value_366)
                        _stmt_stack[-1].append(value_367)
                        local_t2p_l189_8a5c294126_367 = value_367
                        _roots.scopes[-1].append(local_t2p_l189_8a5c294126_367)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_369 = local_t2p_l188_42f5e9db0d_360
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = local_t2p_l189_8a5c294126_367
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_370, value_372)
                        _stmt_stack[-1].append(value_373)
                        local_t2p_l190_f685e4f0ec_373 = value_373
                        _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_373)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_375 = local_t2p_l190_f685e4f0ec_373
                    value_376 = _Cell(value_375)
                    _stmt_stack[-1].append(value_376)
                    value_377 = local_t2p_l188_42f5e9db0d_360
                    value_378 = _Cell(value_377)
                    _stmt_stack[-1].append(value_378)
                    value_379 = local_t2p_l189_8a5c294126_367
                    value_380 = _Cell(value_379)
                    _stmt_stack[-1].append(value_380)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_381 = local_t2p_l170_ee05324780_16
                            value_382 = _Cell(value_381)
                            _stmt_stack[-1].append(value_382)
                            value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382)
                            _stmt_stack[-1].append(value_383)
                            value_384 = _Cell(value_383)
                            _stmt_stack[-1].append(value_384)
                            value_385 = "r"
                            value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_385,))
                            _stmt_stack[-1].append(value_386)
                            value_387 = _Cell(value_386)
                            _stmt_stack[-1].append(value_387)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_388 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_388)
                                    local_t2p_l191_cb775d94fb_388 = value_388
                                    _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_388)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_390 = local_t2p_l191_cb775d94fb_388
                                    value_391 = _Cell(value_390)
                                    _stmt_stack[-1].append(value_391)
                                    value_392 = _Cell("enumerable")
                                    _stmt_stack[-1].append(value_392)
                                    value_393 = True
                                    value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_393,))
                                    _stmt_stack[-1].append(value_394)
                                    value_395 = _Cell(value_394)
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_391, value_392, value_395)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_397 = local_t2p_l191_cb775d94fb_388
                                    value_398 = _Cell(value_397)
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = _Cell("get")
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = _Cell("get")
                                    _stmt_stack[-1].append(value_400)
                                    value_401 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = _Cell("function(){return __toESM}")
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = _Cell(True)
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell(True)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = local_t2p_l180_1b5db7117d_106
                                    value_406 = _Cell(value_405)
                                    _stmt_stack[-1].append(value_406)
                                    def value_407(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_408 = capture0.get()
                                            value_409 = _Cell(value_408)
                                            return value_407(value_409)
                                        return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51), (state, capture0,))
                                    value_410 = _roots.keep(value_407(value_406))
                                    value_411 = _Cell(value_410)
                                    _stmt_stack[-1].append(value_411)
                                    value_412 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_400, value_401, value_402, value_403, value_404, value_411)
                                    _stmt_stack[-1].append(value_412)
                                    value_413 = _Cell(value_412)
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_398, value_399, value_413)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_415 = local_t2p_l191_cb775d94fb_388
                                value_416 = value_415
                            value_417 = _Cell(value_416)
                            _stmt_stack[-1].append(value_417)
                            value_418 = _roots.keep(_Vector([value_384, value_387, value_417], 3))
                            local_t2p_l192_b4c235048b_418 = _roots.bind(_Cell(value_418))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_420 = _roots.keep(local_t2p_l192_b4c235048b_418)
                        value_421 = value_420
                    value_422 = _Cell(value_421)
                    _stmt_stack[-1].append(value_422)
                    value_423 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_376, value_378, value_380, value_422)
                    _stmt_stack[-1].append(value_423)
                    value_424 = value_423
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_425 = _Cell("Object")
                        _stmt_stack[-1].append(value_425)
                        value_426 = _Cell(True)
                        _stmt_stack[-1].append(value_426)
                        value_427 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_425, value_426)
                        _stmt_stack[-1].append(value_427)
                        local_t2p_l193_447a231ebb_427 = value_427
                        _roots.scopes[-1].append(local_t2p_l193_447a231ebb_427)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_429 = local_t2p_l193_447a231ebb_427
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = "defineProperty"
                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_430, value_433)
                        _stmt_stack[-1].append(value_434)
                        local_t2p_l194_cfeac37c04_434 = value_434
                        _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_434)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_436 = local_t2p_l193_447a231ebb_427
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = local_t2p_l194_cfeac37c04_434
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_437, value_439)
                        _stmt_stack[-1].append(value_440)
                        local_t2p_l195_c327a541d6_440 = value_440
                        _roots.scopes[-1].append(local_t2p_l195_c327a541d6_440)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_442 = local_t2p_l195_c327a541d6_440
                    value_443 = _Cell(value_442)
                    _stmt_stack[-1].append(value_443)
                    value_444 = local_t2p_l193_447a231ebb_427
                    value_445 = _Cell(value_444)
                    _stmt_stack[-1].append(value_445)
                    value_446 = local_t2p_l194_cfeac37c04_434
                    value_447 = _Cell(value_446)
                    _stmt_stack[-1].append(value_447)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_448 = local_t2p_l170_ee05324780_16
                            value_449 = _Cell(value_448)
                            _stmt_stack[-1].append(value_449)
                            value_450 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_449)
                            _stmt_stack[-1].append(value_450)
                            value_451 = _Cell(value_450)
                            _stmt_stack[-1].append(value_451)
                            value_452 = "t"
                            value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_452,))
                            _stmt_stack[-1].append(value_453)
                            value_454 = _Cell(value_453)
                            _stmt_stack[-1].append(value_454)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_455 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_455)
                                    local_t2p_l196_c7afb23433_455 = value_455
                                    _roots.scopes[-1].append(local_t2p_l196_c7afb23433_455)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_457 = local_t2p_l196_c7afb23433_455
                                    value_458 = _Cell(value_457)
                                    _stmt_stack[-1].append(value_458)
                                    value_459 = _Cell("enumerable")
                                    _stmt_stack[-1].append(value_459)
                                    value_460 = True
                                    value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_460,))
                                    _stmt_stack[-1].append(value_461)
                                    value_462 = _Cell(value_461)
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_458, value_459, value_462)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_464 = local_t2p_l196_c7afb23433_455
                                    value_465 = _Cell(value_464)
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = _Cell("get")
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = _Cell("get")
                                    _stmt_stack[-1].append(value_467)
                                    value_468 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = _Cell("function(){return __commonJSMin}")
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = _Cell(True)
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = _Cell(True)
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = local_t2p_l177_6943ff4e80_79
                                    value_473 = _Cell(value_472)
                                    _stmt_stack[-1].append(value_473)
                                    def value_474(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_475 = capture0.get()
                                            value_476 = _Cell(value_475)
                                            return value_474(value_476)
                                        return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e), (state, capture0,))
                                    value_477 = _roots.keep(value_474(value_473))
                                    value_478 = _Cell(value_477)
                                    _stmt_stack[-1].append(value_478)
                                    value_479 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_467, value_468, value_469, value_470, value_471, value_478)
                                    _stmt_stack[-1].append(value_479)
                                    value_480 = _Cell(value_479)
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_465, value_466, value_480)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_482 = local_t2p_l196_c7afb23433_455
                                value_483 = value_482
                            value_484 = _Cell(value_483)
                            _stmt_stack[-1].append(value_484)
                            value_485 = _roots.keep(_Vector([value_451, value_454, value_484], 3))
                            local_t2p_l197_205f8a75d2_485 = _roots.bind(_Cell(value_485))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_487 = _roots.keep(local_t2p_l197_205f8a75d2_485)
                        value_488 = value_487
                    value_489 = _Cell(value_488)
                    _stmt_stack[-1].append(value_489)
                    value_490 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_443, value_445, value_447, value_489)
                    _stmt_stack[-1].append(value_490)
                    value_491 = value_490
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_492 = local_t2p_l169_cfb1510321_7
                value_493 = _Cell(value_492)
                _stmt_stack[-1].append(value_493)
                value_494 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_493)
                _stmt_stack[-1].append(value_494)
                value_495 = _Cell(value_494)
                _stmt_stack[-1].append(value_495)
                value_496 = _Cell("exports")
                _stmt_stack[-1].append(value_496)
                value_497 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_495, value_496)
                _stmt_stack[-1].append(value_497)
                _roots.operands[0].append(value_497)
                return value_497
            except (_Return, _Thrown) as _stmt_error:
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
                value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_498)
                return value_498
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2, local_t2p_l201_6cec617665_3):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737, unit_c5fed1039dd5
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737 = True
    with state._heap.frame(state, (local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2, local_t2p_l201_6cec617665_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l201_6cec617665_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l198_da5bf2b888_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l199_7c77063e68_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l201_6cec617665_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a(state, value_6, value_8, value_10, value_15)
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

def fn_chunk_rolldown_runtime_mjs_t2p_module_re_2fead5963b(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_re_2fead5963b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236 = False
def fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236"
    global _linked_fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7(state)
                    def clone():
                        return value_3()
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4(state)
                    def clone():
                        return value_6()
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4), (state, ))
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
                value_10 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d(state)
                    def clone():
                        return value_12()
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa(state)
                    def clone():
                        return value_15()
                    return _Function(fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_module_re_4cf616b555 = False
def fn_chunk_rolldown_runtime_mjs_t2p_module_re_4cf616b555(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_re_4cf616b555"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_module_re_4cf616b555, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_module_re_4cf616b555:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_module_re_4cf616b555 = True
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

def fn_chunk_rolldown_runtime_mjs__initializati_3576dc8a39(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs__initializati_3576dc8a39"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236(state)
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
