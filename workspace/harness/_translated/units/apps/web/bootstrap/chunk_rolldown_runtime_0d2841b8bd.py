# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d = False
def fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d = True
    try:
        value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "__ModuleLoader__", True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = "load"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_4, value_6, True)
        local_t2p_l2_2f5406a576_7 = value_7
        value_9 = local_t2p_l1_135d58562b_2
        value_10 = local_t2p_l2_2f5406a576_7
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_9, value_10, True)
        local_t2p_l3_4724bf89c3_11 = value_11
        value_13 = local_t2p_l3_4724bf89c3_11
        value_14 = local_t2p_l1_135d58562b_2
        value_15 = local_t2p_l2_2f5406a576_7
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = local_t2p_l4_683efe3e44_16
        value_19 = "@deepseek-ai/dsh-client-ui-react"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "id", value_20, True)
        value_22 = local_t2p_l4_683efe3e44_16
        value_23 = "client.rolldown-runtime.js"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "chunk", value_24, True)
        value_26 = local_t2p_l4_683efe3e44_16
        def value_27():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_27()
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737), (state, ))
        value_28 = value_27()
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "factory", 1.0, "require=>{var module={exports:{}};var exports=module.exports;var __create=Object.create;var __defProp=Object.defineProperty;var __getOwnPropDesc=Object.getOwnPropertyDescriptor;var __getOwnPropNames=Object.getOwnPropertyNames;var __getProtoOf=Object.getPrototypeOf;var __hasOwnProp=Object.prototype.hasOwnProperty;var __commonJSMin=(cb,mod)=>()=>(mod||(cb((mod={exports:{}}).exports,mod),cb=null),mod.exports);var __exportAll=(all,no_symbols)=>{let target={};for(var name in all){__defProp(target,name,{get:all[name],enumerable:true})}if(!no_symbols){__defProp(target,Symbol.toStringTag,{value:`Module`})}return target};var __copyProps=(to,from,except,desc)=>{if(from&&typeof from===`object`||typeof from===`function`){for(var keys=__getOwnPropNames(from),i=0,n=keys.length,key;i<n;i++){key=keys[i];if(!__hasOwnProp.call(to,key)&&key!==except){__defProp(to,key,{get:(k=>from[k]).bind(null,key),enumerable:!(desc=__getOwnPropDesc(from,key))||desc.enumerable})}}}return to};var __toESM=(mod,isNodeMode,target)=>(target=mod!=null?__create(__getProtoOf(mod)):{},__copyProps(isNodeMode||!mod||!mod.__esModule?__defProp(target,`default`,{value:mod,enumerable:true}):target,mod));Object.defineProperty(exports,\"n\",{enumerable:true,get:function(){return __exportAll}});Object.defineProperty(exports,\"r\",{enumerable:true,get:function(){return __toESM}});Object.defineProperty(exports,\"t\",{enumerable:true,get:function(){return __commonJSMin}});return module.exports}", False, True, value_28, True)
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "factory", value_29, True)
        value_31 = local_t2p_l4_683efe3e44_16
        value_32 = value_31
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l5_b0cb50bf84_34 = _Cell(value_34)
        value_36 = local_t2p_l5_b0cb50bf84_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_37, True)
        value_39 = value_38
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_top_1573__b24907b22e(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_top_1573__b24907b22e"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4"
    try:
        value_1 = fn_chunk_rolldown_runtime_mjs_t2p_top_1____c9a442ef4d(state)
        local_t2p_l6_67104717c4_1 = value_1
        value_3 = fn_chunk_rolldown_runtime_mjs_t2p_top_1573__b24907b22e(state)
        local_t2p_l7_cf2c831fd4_3 = value_3
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l8_73d7c64049_1 = _Cell(value_1)
        value_3 = local_t2p_l8_73d7c64049_1
        return value_3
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
    try:
        value_1 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_1 = _Cell(value_1)
        value_3 = local_t2p_l9_48b1474cb7_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_1 = _Cell(value_1)
        value_3 = local_t2p_l10_bfb1783f2d_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787 = True
    try:
        value_6 = local_t2p_l12_ce5cecb714_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        local_t2p_l16_0ee134e0ea_7 = value_7
        value_9 = local_t2p_l16_0ee134e0ea_7
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_12 = local_t2p_l16_0ee134e0ea_7
            value_11 = value_12
        else:
            value_13 = local_t2p_l11_3de17e38ad_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l17_abcbcd630c_16 = value_16
            value_18 = local_t2p_l17_abcbcd630c_16
            def value_19():
                nonlocal local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l18_8601e4b9fd_20 = value_20
                value_22 = local_t2p_l18_8601e4b9fd_20
                value_23 = value_22
                return value_23
            value_24 = value_19()
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "exports", value_24, True)
            value_26 = local_t2p_l17_abcbcd630c_16
            value_27 = value_26
            local_t2p_l19_4c1a73dcb3_27 = value_27
            value_29 = local_t2p_l12_ce5cecb714_1
            value_30 = local_t2p_l19_4c1a73dcb3_27
            if value_29 is None:
                raise PortableFault(1, None)
            value_29._value = value_30
            value_29._state = 0
            value_31 = local_t2p_l19_4c1a73dcb3_27
            value_32 = value_31
            value_33 = value_32
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "exports", True)
            value_35 = _Cell(value_34)
            value_36 = local_t2p_l12_ce5cecb714_1
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = _Cell(value_37)
            value_39 = _Vector([value_35, value_38], 2)
            local_t2p_l20_414de710bd_39 = _Cell(value_39)
            value_41 = local_t2p_l20_414de710bd_39
            value_42 = value_41
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_42, "cb", True, True)
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l21_5df930dc86_44 = value_44
            value_46 = local_t2p_l11_3de17e38ad_0
            value_47 = local_t2p_l21_5df930dc86_44
            if value_46 is None:
                raise PortableFault(1, None)
            value_46._value = value_47
            value_46._state = 0
            value_48 = local_t2p_l21_5df930dc86_44
            value_49 = value_48
            value_50 = value_49
            value_51 = value_50
            value_11 = value_51
        value_52 = value_11
        value_53 = local_t2p_l12_ce5cecb714_1
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "exports", True)
        value_56 = value_55
        return value_56
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4, local_t2p_l27_bbe1d21ecf_5, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l24_80c640f929_2 = local_t2p_l24_80c640f929_2._value if not local_t2p_l24_80c640f929_2._state else local_t2p_l24_80c640f929_2.get()
        local_t2p_l25_e68f9c066f_3 = local_t2p_l25_e68f9c066f_3._value if not local_t2p_l25_e68f9c066f_3._state else local_t2p_l25_e68f9c066f_3.get()
        local_t2p_l27_bbe1d21ecf_5 = local_t2p_l27_bbe1d21ecf_5._value if not local_t2p_l27_bbe1d21ecf_5._state else local_t2p_l27_bbe1d21ecf_5.get()
    try:
        value_7 = local_t2p_l22_ac72df1520_0
        value_8 = local_t2p_l23_70c7383ef8_1
        value_9 = local_t2p_l27_bbe1d21ecf_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l24_80c640f929_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l25_e68f9c066f_3
        value_14 = _Cell(value_13)
        value_15 = fn_chunk_rolldown_runtime_mjs_t2p_fn_454____64c8d54787(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e, unit_ac2a4879f67a
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e = True
    try:
        value_6 = local_t2p_l31_c45a39a612_3
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l32_adacdc6612_4
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_10(value_12, value_14)
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_454__f2e88eb578), (state, capture0, capture1,))
        value_15 = value_10(value_7, value_9)
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>(mod||(cb((mod={exports:{}}).exports,mod),cb=null),mod.exports)", False, True, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9, unit_51fda80c043a
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9 = True
    try:
        value_5 = local_t2p_l36_817f2a98e4_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l33_2273933e52_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l34_ff37ecc8ca_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l36_817f2a98e4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l36_817f2a98e4_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = _Cell(value_15)
        value_17 = fn_chunk_rolldown_runtime_mjs_t2p_fn_444____baa769dc8e(state, value_6, value_8, value_10, value_13, value_16)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3, local_t2p_l41_2e65edf862_4, local_t2p_l42_cf6373f4d7_5, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l41_2e65edf862_4 = local_t2p_l41_2e65edf862_4._value if not local_t2p_l41_2e65edf862_4._state else local_t2p_l41_2e65edf862_4.get()
        local_t2p_l42_cf6373f4d7_5 = local_t2p_l42_cf6373f4d7_5._value if not local_t2p_l42_cf6373f4d7_5._state else local_t2p_l42_cf6373f4d7_5.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "target", True, True)
        local_t2p_l43_afdf41e8b9_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "name", True, True)
        local_t2p_l44_98e87f3811_9 = value_9
        value_11 = local_t2p_l44_98e87f3811_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = local_t2p_l43_afdf41e8b9_7
        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l45_43479e4ff3_15 = value_15
        value_17 = local_t2p_l45_43479e4ff3_15
        value_18 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_18, True)
        value_20 = local_t2p_l41_2e65edf862_4
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_20, True)
        local_t2p_l46_1d7e83e9bb_21 = value_21
        while True:
            value_23 = local_t2p_l46_1d7e83e9bb_21
            value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_23, True)
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l44_98e87f3811_9
                value_27 = local_t2p_l46_1d7e83e9bb_21
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_27, True)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_28, True)
                value_30 = local_t2p_l37_91a9f6584d_0
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_33 = local_t2p_l43_afdf41e8b9_7
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
                value_35 = _Cell(value_34)
                value_36 = local_t2p_l44_98e87f3811_9
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
                value_38 = _Cell(value_37)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l47_e24738c294_39 = value_39
                value_41 = local_t2p_l47_e24738c294_39
                value_42 = local_t2p_l41_2e65edf862_4
                value_43 = local_t2p_l44_98e87f3811_9
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
                value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_42, value_44, True)
                value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_41, "get", value_45, True)
                value_47 = local_t2p_l47_e24738c294_39
                value_48 = True
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_47, "enumerable", value_49, True)
                value_51 = local_t2p_l47_e24738c294_39
                value_52 = value_51
                value_53 = _Cell(value_52)
                value_54 = _Vector([value_35, value_38, value_53], 3)
                local_t2p_l48_6e13c3f6c3_54 = _Cell(value_54)
                value_56 = local_t2p_l48_6e13c3f6c3_54
                value_57 = value_56
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_57, "__defProp", True, True)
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
        value_59 = local_t2p_l42_cf6373f4d7_5
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        value_61 = not (value_60)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_65 = local_t2p_l37_91a9f6584d_0
            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_68 = local_t2p_l43_afdf41e8b9_7
            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
            value_70 = _Cell(value_69)
            value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
            value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "toStringTag", True)
            value_73 = _Cell(value_72)
            value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l49_dfa465f779_74 = value_74
            value_76 = local_t2p_l49_dfa465f779_74
            value_77 = "Module"
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_76, "value", value_78, True)
            value_80 = local_t2p_l49_dfa465f779_74
            value_81 = value_80
            value_82 = _Cell(value_81)
            value_83 = _Vector([value_70, value_73, value_82], 3)
            local_t2p_l50_a93244f920_83 = _Cell(value_83)
            value_85 = local_t2p_l50_a93244f920_83
            value_86 = value_85
            value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_66, value_67, value_86, "__defProp", True, True)
        else:
            pass
        value_88 = local_t2p_l43_afdf41e8b9_7
        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88, True)
        return value_89
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_90
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, local_t2p_l55_88de113ff7_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
        local_t2p_l53_5fc9cb59f5_2 = local_t2p_l53_5fc9cb59f5_2._value if not local_t2p_l53_5fc9cb59f5_2._state else local_t2p_l53_5fc9cb59f5_2.get()
        local_t2p_l55_88de113ff7_4 = local_t2p_l55_88de113ff7_4._value if not local_t2p_l55_88de113ff7_4._state else local_t2p_l55_88de113ff7_4.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405, unit_51fda80c043a
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405 = True
    try:
        value_6 = local_t2p_l51_495981ac44_0
        value_7 = local_t2p_l55_88de113ff7_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l52_4223434bf1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l53_5fc9cb59f5_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l55_88de113ff7_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l55_88de113ff7_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = fn_chunk_rolldown_runtime_mjs_t2p_fn_538____478f437624(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l60_9f8a8b22eb_4 = local_t2p_l60_9f8a8b22eb_4._value if not local_t2p_l60_9f8a8b22eb_4._state else local_t2p_l60_9f8a8b22eb_4.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4, unit_3d0c4d3b503e
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4 = True
    try:
        value_6 = local_t2p_l56_3eec12e389_0
        value_7 = local_t2p_l60_9f8a8b22eb_4
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_6, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, local_t2p_l65_f9c133897b_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
        local_t2p_l63_db453540ac_2 = local_t2p_l63_db453540ac_2._value if not local_t2p_l63_db453540ac_2._state else local_t2p_l63_db453540ac_2.get()
        local_t2p_l65_f9c133897b_4 = local_t2p_l65_f9c133897b_4._value if not local_t2p_l65_f9c133897b_4._state else local_t2p_l65_f9c133897b_4.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006, unit_51fda80c043a
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006 = True
    try:
        value_6 = local_t2p_l61_2f58a2b6a6_0
        value_7 = local_t2p_l65_f9c133897b_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l62_b3013a9588_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l63_db453540ac_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l65_f9c133897b_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_chunk_rolldown_runtime_mjs_t2p_fn_979____756685c7c4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4, local_t2p_l71_410ee583b3_5, local_t2p_l72_8a8b358134_6, local_t2p_l73_0c46b7f83c_7, local_t2p_l74_dfd2936577_8, local_t2p_l75_8904cfc5f1_9, local_t2p_l76_7abea40ec6_10, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
        local_t2p_l68_7c1e8a52bd_2 = local_t2p_l68_7c1e8a52bd_2._value if not local_t2p_l68_7c1e8a52bd_2._state else local_t2p_l68_7c1e8a52bd_2.get()
        local_t2p_l69_b7c6e616fa_3 = local_t2p_l69_b7c6e616fa_3._value if not local_t2p_l69_b7c6e616fa_3._state else local_t2p_l69_b7c6e616fa_3.get()
        local_t2p_l73_0c46b7f83c_7 = local_t2p_l73_0c46b7f83c_7._value if not local_t2p_l73_0c46b7f83c_7._state else local_t2p_l73_0c46b7f83c_7.get()
        local_t2p_l74_dfd2936577_8 = local_t2p_l74_dfd2936577_8._value if not local_t2p_l74_dfd2936577_8._state else local_t2p_l74_dfd2936577_8.get()
        local_t2p_l75_8904cfc5f1_9 = local_t2p_l75_8904cfc5f1_9._value if not local_t2p_l75_8904cfc5f1_9._state else local_t2p_l75_8904cfc5f1_9.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e = True
    try:
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keys", True, True)
        local_t2p_l77_93acd82ba8_12 = value_12
        value_14 = local_t2p_l77_93acd82ba8_12
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_15, True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l78_74f2c69a00_17 = value_17
        value_19 = local_t2p_l78_74f2c69a00_17
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_20, True)
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "n", True, True)
        local_t2p_l79_e582939d8a_22 = value_22
        value_24 = local_t2p_l79_e582939d8a_22
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_25, True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", True, True)
        local_t2p_l80_57d75c6e32_27 = value_27
        value_29 = local_t2p_l80_57d75c6e32_27
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_30, True)
        value_32 = local_t2p_l74_dfd2936577_8
        local_t2p_l81_ac80d6242e_32 = value_32
        value_34 = local_t2p_l81_ac80d6242e_32
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_37 = local_t2p_l74_dfd2936577_8
            value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_37, True)
            value_39 = value_38
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = "object"
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
            value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_40, value_42, True)
            value_44 = value_43
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
            value_36 = value_45
        else:
            value_46 = local_t2p_l81_ac80d6242e_32
            value_36 = value_46
        value_47 = value_36
        local_t2p_l82_620cd159b2_47 = value_47
        value_49 = local_t2p_l82_620cd159b2_47
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
        if value_50:
            value_52 = local_t2p_l82_620cd159b2_47
            value_51 = value_52
        else:
            value_53 = local_t2p_l74_dfd2936577_8
            value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_53, True)
            value_55 = value_54
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
            value_57 = "function"
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
            value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_56, value_58, True)
            value_60 = value_59
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
            value_51 = value_61
        value_62 = value_51
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62, True)
        if value_63:
            value_64 = local_t2p_l77_93acd82ba8_12
            value_65 = local_t2p_l68_7c1e8a52bd_2
            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_68 = local_t2p_l74_dfd2936577_8
            value_69 = _Cell(value_68)
            value_70 = _Vector([value_69], 1)
            local_t2p_l83_8862fa430a_70 = _Cell(value_70)
            value_72 = local_t2p_l83_8862fa430a_70
            value_73 = value_72
            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_66, value_67, value_73, "__getOwnPropNames", True, True)
            value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_74, True)
            value_76 = local_t2p_l78_74f2c69a00_17
            value_77 = 0.0
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_76, value_78, True)
            value_80 = local_t2p_l79_e582939d8a_22
            value_81 = local_t2p_l77_93acd82ba8_12
            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
            value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "length", True)
            value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_80, value_83, True)
            while True:
                value_85 = local_t2p_l78_74f2c69a00_17
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
                value_87 = local_t2p_l79_e582939d8a_22
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
                value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_86, value_88, "Lt", True)
                value_90 = value_89
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
                value_93 = value_92
                if not value_93:
                    break
                try:
                    value_94 = local_t2p_l77_93acd82ba8_12
                    value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
                    value_96 = local_t2p_l78_74f2c69a00_17
                    value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
                    value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_95, value_97, True)
                    local_t2p_l84_b80febd6a6_98 = value_98
                    value_100 = local_t2p_l80_57d75c6e32_27
                    value_101 = local_t2p_l84_b80febd6a6_98
                    value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_100, value_101, True)
                    value_103 = local_t2p_l84_b80febd6a6_98
                    value_104 = value_103
                    value_105 = value_104
                    value_106 = local_t2p_l69_b7c6e616fa_3
                    value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
                    local_t2p_l85_d19e62c43f_107 = value_107
                    value_109 = local_t2p_l85_d19e62c43f_107
                    value_110 = "call"
                    value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                    value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_109, value_111, True)
                    local_t2p_l86_e42fdd540d_112 = value_112
                    value_114 = local_t2p_l85_d19e62c43f_107
                    value_115 = local_t2p_l86_e42fdd540d_112
                    value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_114, value_115, True)
                    local_t2p_l87_b8501ed3b0_116 = value_116
                    value_118 = local_t2p_l87_b8501ed3b0_116
                    value_119 = local_t2p_l85_d19e62c43f_107
                    value_120 = local_t2p_l86_e42fdd540d_112
                    value_121 = local_t2p_l73_0c46b7f83c_7
                    value_122 = _Cell(value_121)
                    value_123 = local_t2p_l80_57d75c6e32_27
                    value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
                    value_125 = _Cell(value_124)
                    value_126 = _Vector([value_122, value_125], 2)
                    local_t2p_l88_53a4f681e3_126 = _Cell(value_126)
                    value_128 = local_t2p_l88_53a4f681e3_126
                    value_129 = value_128
                    value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_118, value_119, value_120, value_129, True)
                    value_131 = value_130
                    value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_131, True)
                    value_133 = not (value_132)
                    value_134 = value_133
                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
                    local_t2p_l89_8ab40717a2_135 = value_135
                    value_137 = local_t2p_l89_8ab40717a2_135
                    value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_137, True)
                    if value_138:
                        value_140 = local_t2p_l80_57d75c6e32_27
                        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
                        value_142 = local_t2p_l75_8904cfc5f1_9
                        value_143 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_141, value_142, True)
                        value_144 = not (value_143)
                        value_145 = value_144
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
                        value_139 = value_146
                    else:
                        value_147 = local_t2p_l89_8ab40717a2_135
                        value_139 = value_147
                    value_148 = value_139
                    value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
                    if value_149:
                        value_150 = local_t2p_l66_5e235f308e_0
                        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_153 = local_t2p_l73_0c46b7f83c_7
                        value_154 = _Cell(value_153)
                        value_155 = local_t2p_l80_57d75c6e32_27
                        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
                        value_157 = _Cell(value_156)
                        value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l90_7eadb0def4_158 = value_158
                        value_160 = local_t2p_l90_7eadb0def4_158
                        def value_161():
                            nonlocal local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l73_0c46b7f83c_7, local_t2p_l74_dfd2936577_8, local_t2p_l75_8904cfc5f1_9
                            value_162 = local_t2p_l74_dfd2936577_8
                            value_163 = _Cell(value_162)
                            def value_164(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_165 = capture0._value if not capture0._state else capture0.get()
                                    value_166 = _storage._copy_e18b50ad06c684(value_165, True)
                                    value_167 = _Cell(value_166)
                                    return value_164(value_167)
                                return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_979__a3ee638006), (state, capture0,))
                            value_168 = value_164(value_163)
                            value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "k=>from[k]", False, True, value_168, True)
                            local_t2p_l91_73f9084c56_169 = value_169
                            value_171 = local_t2p_l91_73f9084c56_169
                            value_172 = "bind"
                            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                            value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_171, value_173, True)
                            local_t2p_l92_887e886a3b_174 = value_174
                            value_176 = local_t2p_l91_73f9084c56_169
                            value_177 = local_t2p_l92_887e886a3b_174
                            value_178 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_176, value_177, True)
                            local_t2p_l93_bae8f70828_178 = value_178
                            value_180 = local_t2p_l93_bae8f70828_178
                            value_181 = local_t2p_l91_73f9084c56_169
                            value_182 = local_t2p_l92_887e886a3b_174
                            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_184 = _Cell(value_183)
                            value_185 = local_t2p_l80_57d75c6e32_27
                            value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185, True)
                            value_187 = _Cell(value_186)
                            value_188 = _Vector([value_184, value_187], 2)
                            local_t2p_l94_457d2acd90_188 = _Cell(value_188)
                            value_190 = local_t2p_l94_457d2acd90_188
                            value_191 = value_190
                            value_192 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_180, value_181, value_182, value_191, True)
                            value_193 = value_192
                            return value_193
                        value_194 = value_161()
                        value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_160, "get", value_194, True)
                        value_196 = local_t2p_l90_7eadb0def4_158
                        def value_197():
                            nonlocal local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l73_0c46b7f83c_7, local_t2p_l74_dfd2936577_8, local_t2p_l75_8904cfc5f1_9
                            value_198 = local_t2p_l67_c324e1f797_1
                            value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198, True)
                            value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_201 = local_t2p_l74_dfd2936577_8
                            value_202 = _Cell(value_201)
                            value_203 = local_t2p_l80_57d75c6e32_27
                            value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203, True)
                            value_205 = _Cell(value_204)
                            value_206 = _Vector([value_202, value_205], 2)
                            local_t2p_l95_83189293b8_206 = _Cell(value_206)
                            value_208 = local_t2p_l95_83189293b8_206
                            value_209 = value_208
                            value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_199, value_200, value_209, "__getOwnPropDesc", True, True)
                            local_t2p_l96_15cb31a92e_210 = value_210
                            value_212 = local_t2p_l96_15cb31a92e_210
                            local_t2p_l76_7abea40ec6_10._value = value_212
                            local_t2p_l76_7abea40ec6_10._state = 0
                            value_213 = local_t2p_l96_15cb31a92e_210
                            value_214 = value_213
                            value_215 = value_214
                            value_216 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_215, True)
                            value_217 = not (value_216)
                            value_218 = value_217
                            value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_218,))
                            local_t2p_l97_710aa6b62f_219 = value_219
                            value_221 = local_t2p_l97_710aa6b62f_219
                            value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_221, True)
                            if value_222:
                                value_224 = local_t2p_l97_710aa6b62f_219
                                value_223 = value_224
                            else:
                                value_225 = local_t2p_l76_7abea40ec6_10._value if not local_t2p_l76_7abea40ec6_10._state else local_t2p_l76_7abea40ec6_10.get()
                                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_225, "enumerable", True)
                                value_223 = value_226
                            value_227 = value_223
                            return value_227
                        value_228 = value_197()
                        value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_196, "enumerable", value_228, True)
                        value_230 = local_t2p_l90_7eadb0def4_158
                        value_231 = value_230
                        value_232 = _Cell(value_231)
                        value_233 = _Vector([value_154, value_157, value_232], 3)
                        local_t2p_l98_fb80d8a83a_233 = _Cell(value_233)
                        value_235 = local_t2p_l98_fb80d8a83a_233
                        value_236 = value_235
                        value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_151, value_152, value_236, "__defProp", True, True)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_238 = local_t2p_l78_74f2c69a00_17
                    value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_238, "i", True)
                    value_240 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_239, True)
                    local_t2p_l99_92f082e013_240 = value_240
                    value_242 = local_t2p_l99_92f082e013_240
                    value_243 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_242, 1.0, True)
                    local_t2p_l100_b145b592de_243 = value_243
                    value_245 = local_t2p_l78_74f2c69a00_17
                    value_246 = local_t2p_l100_b145b592de_243
                    value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_245, value_246, True)
                    value_248 = local_t2p_l99_92f082e013_240
                    value_249 = value_248
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_250 = local_t2p_l73_0c46b7f83c_7
        return value_250
        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_251
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, local_t2p_l105_94afa48e74_4, local_t2p_l106_ce297db04e_5, local_t2p_l107_4e12ac27c8_6, local_t2p_l108_d9cd7b3475_7, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l103_c6600a5705_2 = local_t2p_l103_c6600a5705_2._value if not local_t2p_l103_c6600a5705_2._state else local_t2p_l103_c6600a5705_2.get()
        local_t2p_l104_7e36effbcb_3 = local_t2p_l104_7e36effbcb_3._value if not local_t2p_l104_7e36effbcb_3._state else local_t2p_l104_7e36effbcb_3.get()
        local_t2p_l105_94afa48e74_4 = local_t2p_l105_94afa48e74_4._value if not local_t2p_l105_94afa48e74_4._state else local_t2p_l105_94afa48e74_4.get()
        local_t2p_l106_ce297db04e_5 = local_t2p_l106_ce297db04e_5._value if not local_t2p_l106_ce297db04e_5._state else local_t2p_l106_ce297db04e_5.get()
        local_t2p_l108_d9cd7b3475_7 = local_t2p_l108_d9cd7b3475_7._value if not local_t2p_l108_d9cd7b3475_7._state else local_t2p_l108_d9cd7b3475_7.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e, unit_51fda80c043a
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e = True
    try:
        value_9 = local_t2p_l101_11840e347f_0
        value_10 = local_t2p_l102_cfdbf1cea5_1
        value_11 = local_t2p_l103_c6600a5705_2
        value_12 = local_t2p_l104_7e36effbcb_3
        value_13 = local_t2p_l108_d9cd7b3475_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l105_94afa48e74_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l106_ce297db04e_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l108_d9cd7b3475_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l108_d9cd7b3475_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = local_t2p_l108_d9cd7b3475_7
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 2.0, True)
        value_25 = local_t2p_l108_d9cd7b3475_7
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 3.0, True)
        value_27 = _Cell(value_26)
        value_28 = fn_chunk_rolldown_runtime_mjs_t2p_fn_748____b201b4bd5e(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_27, True)
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4, local_t2p_l114_c1b047f1d0_5, local_t2p_l115_7d3eede67d_6, local_t2p_l116_1b5eaeac14_7, local_t2p_l117_eddef7ff3e_8, local_t2p_l118_0f6ac37989_9, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
        local_t2p_l111_90fcc95819_2 = local_t2p_l111_90fcc95819_2._value if not local_t2p_l111_90fcc95819_2._state else local_t2p_l111_90fcc95819_2.get()
        local_t2p_l112_d2555c70f0_3 = local_t2p_l112_d2555c70f0_3._value if not local_t2p_l112_d2555c70f0_3._state else local_t2p_l112_d2555c70f0_3.get()
        local_t2p_l116_1b5eaeac14_7 = local_t2p_l116_1b5eaeac14_7._value if not local_t2p_l116_1b5eaeac14_7._state else local_t2p_l116_1b5eaeac14_7.get()
        local_t2p_l117_eddef7ff3e_8 = local_t2p_l117_eddef7ff3e_8._value if not local_t2p_l117_eddef7ff3e_8._state else local_t2p_l117_eddef7ff3e_8.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a = True
    try:
        value_11 = local_t2p_l116_1b5eaeac14_7
        value_12 = _Cell(value_11)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_14 = _Cell(value_13)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_12, value_14)
        value_16 = not (value_15)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_21 = local_t2p_l109_9cb708f1bd_0
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = local_t2p_l111_90fcc95819_2
            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_27 = local_t2p_l116_1b5eaeac14_7
            value_28 = _Cell(value_27)
            value_29 = _Vector([value_28], 1)
            local_t2p_l119_ee62bc8e3f_29 = _Cell(value_29)
            value_31 = local_t2p_l119_ee62bc8e3f_29
            value_32 = value_31
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_25, value_26, value_32, "__getProtoOf", True, True)
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_34], 1)
            local_t2p_l120_83e9545801_35 = _Cell(value_35)
            value_37 = local_t2p_l120_83e9545801_35
            value_38 = value_37
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_38, "__create", True, True)
            value_20 = value_39
        else:
            value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l121_e79894b9e9_40 = value_40
            value_42 = local_t2p_l121_e79894b9e9_40
            value_43 = value_42
            value_20 = value_43
        local_t2p_l122_6062ad4e09_43 = value_20
        value_45 = local_t2p_l122_6062ad4e09_43
        local_t2p_l118_0f6ac37989_9._value = value_45
        local_t2p_l118_0f6ac37989_9._state = 0
        value_46 = local_t2p_l122_6062ad4e09_43
        value_47 = value_46
        value_48 = value_47
        value_49 = local_t2p_l112_d2555c70f0_3
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = local_t2p_l117_eddef7ff3e_8
        local_t2p_l123_b768544202_52 = _Cell(value_52)
        while True:
            value_54 = True
            if not value_54:
                break
            try:
                value_55 = local_t2p_l123_b768544202_52._value if not local_t2p_l123_b768544202_52._state else local_t2p_l123_b768544202_52.get()
                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
                value_57 = not (value_56)
                if value_57:
                    value_58 = local_t2p_l116_1b5eaeac14_7
                    value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
                    value_60 = not (value_59)
                    value_61 = value_60
                    value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                    local_t2p_l123_b768544202_52._value = value_62
                    local_t2p_l123_b768544202_52._state = 0
                else:
                    raise _Break()
                value_63 = local_t2p_l123_b768544202_52._value if not local_t2p_l123_b768544202_52._state else local_t2p_l123_b768544202_52.get()
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
                value_65 = not (value_64)
                if value_65:
                    value_66 = local_t2p_l116_1b5eaeac14_7
                    value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "__esModule", True)
                    value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67, True)
                    value_69 = not (value_68)
                    value_70 = value_69
                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
                    local_t2p_l123_b768544202_52._value = value_71
                    local_t2p_l123_b768544202_52._state = 0
                else:
                    raise _Break()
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
        value_72 = local_t2p_l123_b768544202_52._value if not local_t2p_l123_b768544202_52._state else local_t2p_l123_b768544202_52.get()
        value_73 = value_72
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_73, True)
        if value_74:
            value_76 = local_t2p_l110_ea352cdc7a_1
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_79 = local_t2p_l118_0f6ac37989_9._value if not local_t2p_l118_0f6ac37989_9._state else local_t2p_l118_0f6ac37989_9.get()
            value_80 = _Cell(value_79)
            value_81 = "default"
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
            value_83 = _Cell(value_82)
            value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l124_90f030d837_84 = value_84
            value_86 = local_t2p_l124_90f030d837_84
            value_87 = local_t2p_l116_1b5eaeac14_7
            value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, "value", value_87, True)
            value_89 = local_t2p_l124_90f030d837_84
            value_90 = True
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_89, "enumerable", value_91, True)
            value_93 = local_t2p_l124_90f030d837_84
            value_94 = value_93
            value_95 = _Cell(value_94)
            value_96 = _Vector([value_80, value_83, value_95], 3)
            local_t2p_l125_dfc203f750_96 = _Cell(value_96)
            value_98 = local_t2p_l125_dfc203f750_96
            value_99 = value_98
            value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_77, value_78, value_99, "__defProp", True, True)
            value_75 = value_100
        else:
            value_101 = local_t2p_l118_0f6ac37989_9._value if not local_t2p_l118_0f6ac37989_9._state else local_t2p_l118_0f6ac37989_9.get()
            value_75 = value_101
        value_102 = _Cell(value_75)
        value_103 = local_t2p_l116_1b5eaeac14_7
        value_104 = _Cell(value_103)
        value_105 = _Vector([value_102, value_104], 2)
        local_t2p_l126_a538c967b7_105 = _Cell(value_105)
        value_107 = local_t2p_l126_a538c967b7_105
        value_108 = value_107
        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_108, "__copyProps", True, True)
        value_110 = value_109
        return value_110
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, local_t2p_l132_5f21fb8a24_5, local_t2p_l133_93c8fd8dd5_6, local_t2p_l134_a802cd0be7_7, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
        local_t2p_l128_3a025aedb1_1 = local_t2p_l128_3a025aedb1_1._value if not local_t2p_l128_3a025aedb1_1._state else local_t2p_l128_3a025aedb1_1.get()
        local_t2p_l129_56603719a4_2 = local_t2p_l129_56603719a4_2._value if not local_t2p_l129_56603719a4_2._state else local_t2p_l129_56603719a4_2.get()
        local_t2p_l130_57da4bd172_3 = local_t2p_l130_57da4bd172_3._value if not local_t2p_l130_57da4bd172_3._state else local_t2p_l130_57da4bd172_3.get()
        local_t2p_l131_8161343142_4 = local_t2p_l131_8161343142_4._value if not local_t2p_l131_8161343142_4._state else local_t2p_l131_8161343142_4.get()
        local_t2p_l132_5f21fb8a24_5 = local_t2p_l132_5f21fb8a24_5._value if not local_t2p_l132_5f21fb8a24_5._state else local_t2p_l132_5f21fb8a24_5.get()
        local_t2p_l134_a802cd0be7_7 = local_t2p_l134_a802cd0be7_7._value if not local_t2p_l134_a802cd0be7_7._state else local_t2p_l134_a802cd0be7_7.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117, unit_51fda80c043a
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117 = True
    try:
        value_9 = local_t2p_l127_ca7e0756c7_0
        value_10 = local_t2p_l128_3a025aedb1_1
        value_11 = local_t2p_l129_56603719a4_2
        value_12 = local_t2p_l130_57da4bd172_3
        value_13 = local_t2p_l134_a802cd0be7_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l131_8161343142_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l132_5f21fb8a24_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l134_a802cd0be7_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l134_a802cd0be7_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = local_t2p_l134_a802cd0be7_7
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 2.0, True)
        value_25 = _Cell(value_24)
        value_26 = fn_chunk_rolldown_runtime_mjs_t2p_fn_1096___366e10311a(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, value_25, True)
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, local_t2p_l138_ca7e7b6362_3, local_t2p_l139_5521bc3a57_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27"
    if not _by_value:
        local_t2p_l135_096085a258_0 = local_t2p_l135_096085a258_0._value if not local_t2p_l135_096085a258_0._state else local_t2p_l135_096085a258_0.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27 = True
    try:
        value_6 = local_t2p_l135_096085a258_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        return value_7
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
        local_t2p_l142_7614050236_2 = local_t2p_l142_7614050236_2._value if not local_t2p_l142_7614050236_2._state else local_t2p_l142_7614050236_2.get()
        local_t2p_l143_6d81c35155_3 = local_t2p_l143_6d81c35155_3._value if not local_t2p_l143_6d81c35155_3._state else local_t2p_l143_6d81c35155_3.get()
        local_t2p_l144_afba9a0f90_4 = local_t2p_l144_afba9a0f90_4._value if not local_t2p_l144_afba9a0f90_4._state else local_t2p_l144_afba9a0f90_4.get()
    try:
        value_6 = local_t2p_l140_e536a2cffc_0
        value_7 = local_t2p_l144_afba9a0f90_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l141_870182163f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l142_7614050236_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l143_6d81c35155_3
        value_14 = _Cell(value_13)
        value_15 = fn_chunk_rolldown_runtime_mjs_t2p_fn_1340___7fcd7bfd27(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_0 = local_t2p_l145_0cd52f4c23_0._value if not local_t2p_l145_0cd52f4c23_0._state else local_t2p_l145_0cd52f4c23_0.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531 = True
    try:
        value_6 = local_t2p_l145_0cd52f4c23_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        return value_7
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
        local_t2p_l152_3241db987f_2 = local_t2p_l152_3241db987f_2._value if not local_t2p_l152_3241db987f_2._state else local_t2p_l152_3241db987f_2.get()
        local_t2p_l153_32630c5be0_3 = local_t2p_l153_32630c5be0_3._value if not local_t2p_l153_32630c5be0_3._state else local_t2p_l153_32630c5be0_3.get()
        local_t2p_l154_d6377fcd0c_4 = local_t2p_l154_d6377fcd0c_4._value if not local_t2p_l154_d6377fcd0c_4._state else local_t2p_l154_d6377fcd0c_4.get()
    try:
        value_6 = local_t2p_l150_e87f8ce08f_0
        value_7 = local_t2p_l154_d6377fcd0c_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l151_9fc4f6207a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l152_3241db987f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l153_32630c5be0_3
        value_14 = _Cell(value_13)
        value_15 = fn_chunk_rolldown_runtime_mjs_t2p_fn_1428___0ae8b35531(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3 = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, local_t2p_l159_6525af1b89_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3 = True
    try:
        value_6 = local_t2p_l155_a896252f35_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        return value_7
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e"
    if not _by_value:
        local_t2p_l160_dba3228c45_0 = local_t2p_l160_dba3228c45_0._value if not local_t2p_l160_dba3228c45_0._state else local_t2p_l160_dba3228c45_0.get()
        local_t2p_l161_56399994a4_1 = local_t2p_l161_56399994a4_1._value if not local_t2p_l161_56399994a4_1._state else local_t2p_l161_56399994a4_1.get()
        local_t2p_l162_8080691cd2_2 = local_t2p_l162_8080691cd2_2._value if not local_t2p_l162_8080691cd2_2._state else local_t2p_l162_8080691cd2_2.get()
        local_t2p_l163_2b47db7f96_3 = local_t2p_l163_2b47db7f96_3._value if not local_t2p_l163_2b47db7f96_3._state else local_t2p_l163_2b47db7f96_3.get()
        local_t2p_l164_eedf7b2887_4 = local_t2p_l164_eedf7b2887_4._value if not local_t2p_l164_eedf7b2887_4._state else local_t2p_l164_eedf7b2887_4.get()
    try:
        value_6 = local_t2p_l160_dba3228c45_0
        value_7 = local_t2p_l164_eedf7b2887_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l161_56399994a4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l162_8080691cd2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l163_2b47db7f96_3
        value_14 = _Cell(value_13)
        value_15 = fn_chunk_rolldown_runtime_mjs_t2p_fn_1512___772ddeb7e3(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a = False
def fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a"
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "module", True, True)
        local_t2p_l169_cfb1510321_5 = value_5
        value_7 = local_t2p_l169_cfb1510321_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "exports", True, True)
        local_t2p_l170_ee05324780_10 = value_10
        value_12 = local_t2p_l170_ee05324780_10
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__create", True, True)
        local_t2p_l171_a234491217_15 = value_15
        value_17 = local_t2p_l171_a234491217_15
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_18, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__defProp", True, True)
        local_t2p_l172_329f1406cf_20 = value_20
        value_22 = local_t2p_l172_329f1406cf_20
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__getOwnPropDesc", True, True)
        local_t2p_l173_06567c6827_25 = value_25
        value_27 = local_t2p_l173_06567c6827_25
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_28, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__getOwnPropNames", True, True)
        local_t2p_l174_40543aba3e_30 = value_30
        value_32 = local_t2p_l174_40543aba3e_30
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_33, True)
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__getProtoOf", True, True)
        local_t2p_l175_9a4619eb6b_35 = value_35
        value_37 = local_t2p_l175_9a4619eb6b_35
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_38, True)
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__hasOwnProp", True, True)
        local_t2p_l176_e12fe5541c_40 = value_40
        value_42 = local_t2p_l176_e12fe5541c_40
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_43, True)
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__commonJSMin", True, True)
        local_t2p_l177_6943ff4e80_45 = value_45
        value_47 = local_t2p_l177_6943ff4e80_45
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_48, True)
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__exportAll", True, True)
        local_t2p_l178_3fae759af4_50 = value_50
        value_52 = local_t2p_l178_3fae759af4_50
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_53, True)
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__copyProps", True, True)
        local_t2p_l179_3f91bb9e57_55 = value_55
        value_57 = local_t2p_l179_3f91bb9e57_55
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_58, True)
        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__toESM", True, True)
        local_t2p_l180_1b5db7117d_60 = value_60
        value_62 = local_t2p_l180_1b5db7117d_60
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_63, True)
        value_65 = local_t2p_l169_cfb1510321_5
        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l181_d33c509333_66 = value_66
        value_68 = local_t2p_l181_d33c509333_66
        value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l182_cadb927072_69 = value_69
        value_71 = local_t2p_l182_cadb927072_69
        value_72 = value_71
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_68, "exports", value_72, True)
        value_74 = local_t2p_l181_d33c509333_66
        value_75 = value_74
        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_65, value_75, True)
        value_77 = local_t2p_l170_ee05324780_10
        value_78 = local_t2p_l169_cfb1510321_5
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "exports", True)
        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_77, value_80, True)
        value_82 = local_t2p_l171_a234491217_15
        value_83 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "create", True)
        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_82, value_84, True)
        value_86 = local_t2p_l172_329f1406cf_20
        value_87 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "defineProperty", True)
        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_86, value_88, True)
        value_90 = local_t2p_l173_06567c6827_25
        value_91 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "getOwnPropertyDescriptor", True)
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_90, value_92, True)
        value_94 = local_t2p_l174_40543aba3e_30
        value_95 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "getOwnPropertyNames", True)
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_94, value_96, True)
        value_98 = local_t2p_l175_9a4619eb6b_35
        value_99 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "getPrototypeOf", True)
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_98, value_100, True)
        value_102 = local_t2p_l176_e12fe5541c_40
        value_103 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "prototype", True)
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "hasOwnProperty", True)
        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_102, value_105, True)
        value_107 = local_t2p_l177_6943ff4e80_45
        def value_108():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_108()
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_444__c76e71b0f9), (state, ))
        value_109 = value_108()
        value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "__commonJSMin", 2.0, "(cb,mod)=>()=>(mod||(cb((mod={exports:{}}).exports,mod),cb=null),mod.exports)", False, True, value_109, True)
        value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_107, value_110, True)
        value_112 = local_t2p_l178_3fae759af4_50
        value_113 = local_t2p_l172_329f1406cf_20
        value_114 = _Cell(value_113)
        def value_115(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_116 = capture0._value if not capture0._state else capture0.get()
                value_117 = _Cell(value_116)
                return value_115(value_117)
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_538__34cbe24405), (state, capture0,))
        value_118 = value_115(value_114)
        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "__exportAll", 2.0, "(all,no_symbols)=>{let target={};for(var name in all){__defProp(target,name,{get:all[name],enumerable:true})}if(!no_symbols){__defProp(target,Symbol.toStringTag,{value:`Module`})}return target}", False, True, value_118, True)
        value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_112, value_119, True)
        value_121 = local_t2p_l179_3f91bb9e57_55
        value_122 = local_t2p_l172_329f1406cf_20
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l173_06567c6827_25
        value_125 = _Cell(value_124)
        value_126 = local_t2p_l174_40543aba3e_30
        value_127 = _Cell(value_126)
        value_128 = local_t2p_l176_e12fe5541c_40
        value_129 = _Cell(value_128)
        def value_130(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_131 = capture0._value if not capture0._state else capture0.get()
                value_132 = _Cell(value_131)
                value_133 = capture1._value if not capture1._state else capture1.get()
                value_134 = _Cell(value_133)
                value_135 = capture2._value if not capture2._state else capture2.get()
                value_136 = _Cell(value_135)
                value_137 = capture3._value if not capture3._state else capture3.get()
                value_138 = _Cell(value_137)
                return value_130(value_132, value_134, value_136, value_138)
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_748__9466577a7e), (state, capture0, capture1, capture2, capture3,))
        value_139 = value_130(value_123, value_125, value_127, value_129)
        value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "__copyProps", 4.0, "(to,from,except,desc)=>{if(from&&typeof from===`object`||typeof from===`function`){for(var keys=__getOwnPropNames(from),i=0,n=keys.length,key;i<n;i++){key=keys[i];if(!__hasOwnProp.call(to,key)&&key!==except){__defProp(to,key,{get:(k=>from[k]).bind(null,key),enumerable:!(desc=__getOwnPropDesc(from,key))||desc.enumerable})}}}return to}", False, True, value_139, True)
        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_121, value_140, True)
        value_142 = local_t2p_l180_1b5db7117d_60
        value_143 = local_t2p_l171_a234491217_15
        value_144 = _Cell(value_143)
        value_145 = local_t2p_l172_329f1406cf_20
        value_146 = _Cell(value_145)
        value_147 = local_t2p_l175_9a4619eb6b_35
        value_148 = _Cell(value_147)
        value_149 = local_t2p_l179_3f91bb9e57_55
        value_150 = _Cell(value_149)
        def value_151(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_152 = capture0._value if not capture0._state else capture0.get()
                value_153 = _Cell(value_152)
                value_154 = capture1._value if not capture1._state else capture1.get()
                value_155 = _Cell(value_154)
                value_156 = capture2._value if not capture2._state else capture2.get()
                value_157 = _Cell(value_156)
                value_158 = capture3._value if not capture3._state else capture3.get()
                value_159 = _Cell(value_158)
                return value_151(value_153, value_155, value_157, value_159)
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_1096_78016ed117), (state, capture0, capture1, capture2, capture3,))
        value_160 = value_151(value_144, value_146, value_148, value_150)
        value_161 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "__toESM", 3.0, "(mod,isNodeMode,target)=>(target=mod!=null?__create(__getProtoOf(mod)):{},__copyProps(isNodeMode||!mod||!mod.__esModule?__defProp(target,`default`,{value:mod,enumerable:true}):target,mod))", False, True, value_160, True)
        value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_142, value_161, True)
        value_163 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l183_c8ce4b4dfb_163 = value_163
        value_165 = local_t2p_l183_c8ce4b4dfb_163
        value_166 = "defineProperty"
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
        value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_165, value_167, True)
        local_t2p_l184_b59a86a168_168 = value_168
        value_170 = local_t2p_l183_c8ce4b4dfb_163
        value_171 = local_t2p_l184_b59a86a168_168
        value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_170, value_171, True)
        local_t2p_l185_cf50a3ed13_172 = value_172
        value_174 = local_t2p_l185_cf50a3ed13_172
        value_175 = local_t2p_l183_c8ce4b4dfb_163
        value_176 = local_t2p_l184_b59a86a168_168
        value_177 = local_t2p_l170_ee05324780_10
        value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
        value_179 = _Cell(value_178)
        value_180 = "n"
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        value_182 = _Cell(value_181)
        value_183 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l186_9ff616a9ae_183 = value_183
        value_185 = local_t2p_l186_9ff616a9ae_183
        value_186 = True
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_186,))
        value_188 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_185, "enumerable", value_187, True)
        value_189 = local_t2p_l186_9ff616a9ae_183
        value_190 = local_t2p_l178_3fae759af4_50
        value_191 = _Cell(value_190)
        def value_192(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_193 = capture0._value if not capture0._state else capture0.get()
                value_194 = _Cell(value_193)
                return value_192(value_194)
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_1340_98d3234df7), (state, capture0,))
        value_195 = value_192(value_191)
        value_196 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "function(){return __exportAll}", True, True, value_195, True)
        value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_189, "get", value_196, True)
        value_198 = local_t2p_l186_9ff616a9ae_183
        value_199 = value_198
        value_200 = _Cell(value_199)
        value_201 = _Vector([value_179, value_182, value_200], 3)
        local_t2p_l187_a8ac76b31e_201 = _Cell(value_201)
        value_203 = local_t2p_l187_a8ac76b31e_201
        value_204 = value_203
        value_205 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_174, value_175, value_176, value_204, True)
        value_206 = value_205
        value_207 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l188_42f5e9db0d_207 = value_207
        value_209 = local_t2p_l188_42f5e9db0d_207
        value_210 = "defineProperty"
        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
        value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_209, value_211, True)
        local_t2p_l189_8a5c294126_212 = value_212
        value_214 = local_t2p_l188_42f5e9db0d_207
        value_215 = local_t2p_l189_8a5c294126_212
        value_216 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_214, value_215, True)
        local_t2p_l190_f685e4f0ec_216 = value_216
        value_218 = local_t2p_l190_f685e4f0ec_216
        value_219 = local_t2p_l188_42f5e9db0d_207
        value_220 = local_t2p_l189_8a5c294126_212
        value_221 = local_t2p_l170_ee05324780_10
        value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221, True)
        value_223 = _Cell(value_222)
        value_224 = "r"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = _Cell(value_225)
        value_227 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l191_cb775d94fb_227 = value_227
        value_229 = local_t2p_l191_cb775d94fb_227
        value_230 = True
        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_230,))
        value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_229, "enumerable", value_231, True)
        value_233 = local_t2p_l191_cb775d94fb_227
        value_234 = local_t2p_l180_1b5db7117d_60
        value_235 = _Cell(value_234)
        def value_236(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_237 = capture0._value if not capture0._state else capture0.get()
                value_238 = _Cell(value_237)
                return value_236(value_238)
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_1428_ee7dedab51), (state, capture0,))
        value_239 = value_236(value_235)
        value_240 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "function(){return __toESM}", True, True, value_239, True)
        value_241 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_233, "get", value_240, True)
        value_242 = local_t2p_l191_cb775d94fb_227
        value_243 = value_242
        value_244 = _Cell(value_243)
        value_245 = _Vector([value_223, value_226, value_244], 3)
        local_t2p_l192_b4c235048b_245 = _Cell(value_245)
        value_247 = local_t2p_l192_b4c235048b_245
        value_248 = value_247
        value_249 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_218, value_219, value_220, value_248, True)
        value_250 = value_249
        value_251 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l193_447a231ebb_251 = value_251
        value_253 = local_t2p_l193_447a231ebb_251
        value_254 = "defineProperty"
        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
        value_256 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_253, value_255, True)
        local_t2p_l194_cfeac37c04_256 = value_256
        value_258 = local_t2p_l193_447a231ebb_251
        value_259 = local_t2p_l194_cfeac37c04_256
        value_260 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_258, value_259, True)
        local_t2p_l195_c327a541d6_260 = value_260
        value_262 = local_t2p_l195_c327a541d6_260
        value_263 = local_t2p_l193_447a231ebb_251
        value_264 = local_t2p_l194_cfeac37c04_256
        value_265 = local_t2p_l170_ee05324780_10
        value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265, True)
        value_267 = _Cell(value_266)
        value_268 = "t"
        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
        value_270 = _Cell(value_269)
        value_271 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l196_c7afb23433_271 = value_271
        value_273 = local_t2p_l196_c7afb23433_271
        value_274 = True
        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_274,))
        value_276 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_273, "enumerable", value_275, True)
        value_277 = local_t2p_l196_c7afb23433_271
        value_278 = local_t2p_l177_6943ff4e80_45
        value_279 = _Cell(value_278)
        def value_280(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_281 = capture0._value if not capture0._state else capture0.get()
                value_282 = _Cell(value_281)
                return value_280(value_282)
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_call_1512_bd6583fc2e), (state, capture0,))
        value_283 = value_280(value_279)
        value_284 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "function(){return __commonJSMin}", True, True, value_283, True)
        value_285 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_277, "get", value_284, True)
        value_286 = local_t2p_l196_c7afb23433_271
        value_287 = value_286
        value_288 = _Cell(value_287)
        value_289 = _Vector([value_267, value_270, value_288], 3)
        local_t2p_l197_205f8a75d2_289 = _Cell(value_289)
        value_291 = local_t2p_l197_205f8a75d2_289
        value_292 = value_291
        value_293 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_262, value_263, value_264, value_292, True)
        value_294 = value_293
        value_295 = local_t2p_l169_cfb1510321_5
        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295, True)
        value_297 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_296, "exports", True)
        return value_297
        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_298
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737 = False
def fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2, local_t2p_l201_6cec617665_3, _by_value=False):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737"
    if not _by_value:
        local_t2p_l198_da5bf2b888_0 = local_t2p_l198_da5bf2b888_0._value if not local_t2p_l198_da5bf2b888_0._state else local_t2p_l198_da5bf2b888_0.get()
        local_t2p_l199_7c77063e68_1 = local_t2p_l199_7c77063e68_1._value if not local_t2p_l199_7c77063e68_1._state else local_t2p_l199_7c77063e68_1.get()
        local_t2p_l201_6cec617665_3 = local_t2p_l201_6cec617665_3._value if not local_t2p_l201_6cec617665_3._state else local_t2p_l201_6cec617665_3.get()
    global _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737, unit_51fda80c043a
    if not _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_rolldown_runtime_mjs_t2p_call_112__846c43f737 = True
    try:
        value_5 = local_t2p_l201_6cec617665_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l198_da5bf2b888_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l199_7c77063e68_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l201_6cec617665_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = fn_chunk_rolldown_runtime_mjs_t2p_fn_112____2cbafc2c8a(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs_t2p_module_re_2fead5963b(state):
    "Generated function: fn_chunk_rolldown_runtime_mjs_t2p_module_re_2fead5963b"
    _leaf_result = None
    value_1 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236 = False
def fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236"
    global _linked_fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236 = True
    try:
        value_1 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7(state)
            def clone():
                return value_2()
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_module_de_36d9142ac7), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4(state)
            def clone():
                return value_4()
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_module_bo_89840b1ca4), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d(state)
            def clone():
                return value_8()
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_module_ex_0a38c5084d), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa(state)
            def clone():
                return value_10()
            return _Function(fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa, invoke, clone, state._function_code(fn_chunk_rolldown_runtime_mjs_t2p_module_im_418536e4fa), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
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
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_rolldown_runtime_mjs__initializati_3576dc8a39(state) -> None:
    "Generated function: fn_chunk_rolldown_runtime_mjs__initializati_3576dc8a39"
    try:
        value_1 = fn_chunk_rolldown_runtime_mjs__initializati_1fabf1e236(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
