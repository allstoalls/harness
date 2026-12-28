# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_top_6622____c27b858388 = False
def fn_resource_0_mjs_t2p_top_6622____c27b858388(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_6622____c27b858388"
    global _linked_fn_resource_0_mjs_t2p_top_6622____c27b858388, unit_05b0e11c6767, unit_2a4ff9200202, unit_2d3b924127bd, unit_4c2ce7d21b60, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_top_6622____c27b858388:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_top_6622____c27b858388 = True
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
                        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l11_3de17e38ad_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l11_3de17e38ad_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "load"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l12_ce5cecb714_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l11_3de17e38ad_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l12_ce5cecb714_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l13_7c5e0b83ce_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l13_7c5e0b83ce_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l11_3de17e38ad_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l12_ce5cecb714_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l14_1e0578a88a_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l14_1e0578a88a_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("id")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = "@deepseek-ai/dsh-client-ui-react"
                                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_32,))
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_30, value_31, value_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l14_1e0578a88a_27
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("deps")
                                    _stmt_stack[-1].append(value_38)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_39 = "./client.react.js"
                                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_39,))
                                            value_41 = _Cell(value_40)
                                            value_42 = "./client.react-jsx-runtime.js"
                                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_42,))
                                            value_44 = _Cell(value_43)
                                            value_45 = "./client.react-dom.js"
                                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_45,))
                                            value_47 = _Cell(value_46)
                                            value_48 = "./client.react-dom-client.js"
                                            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_48,))
                                            value_50 = _Cell(value_49)
                                            value_51 = "./client.react-virtual.js"
                                            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_51,))
                                            value_53 = _Cell(value_52)
                                            value_54 = _Vector([value_41, value_44, value_47, value_50, value_53], 5)
                                            local_t2p_l15_c11a0aeb31_54 = _roots.bind(_Cell(value_54))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_56 = _roots.keep(local_t2p_l15_c11a0aeb31_54)
                                        value_57 = value_56
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_37, value_38, value_60)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l14_1e0578a88a_27
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("factory")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("factory")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell("require=>{var module={exports:{}};var exports=module.exports;Object.defineProperty(exports,Symbol.toStringTag,{value:`Module`});function apply(){}exports.apply=apply;return module.exports}")
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(False)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(True)
                                    _stmt_stack[-1].append(value_69)
                                    def value_70():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_70()
                                        return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc), (state, ))
                                    value_71 = _roots.keep(value_70())
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_65, value_66, value_67, value_68, value_69, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_63, value_64, value_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l14_1e0578a88a_27
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("provides")
                                    _stmt_stack[-1].append(value_78)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_79)
                                            local_t2p_l16_0ee134e0ea_79 = value_79
                                            _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_79)
                                        with _roots.heap.statement_context:
                                            value_81 = local_t2p_l16_0ee134e0ea_79
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell("react")
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell("react")
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell("require=>require(\"./client.react.js\")")
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(False)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell(True)
                                            _stmt_stack[-1].append(value_88)
                                            def value_89():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_7047____a821bf5cc2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_89()
                                                return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_7047____a821bf5cc2, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_7047____a821bf5cc2), (state, ))
                                            value_90 = _roots.keep(value_89())
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_84, value_85, value_86, value_87, value_88, value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_82, value_83, value_93)
                                        with _roots.heap.statement_context:
                                            value_95 = local_t2p_l16_0ee134e0ea_79
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell("react/jsx-runtime")
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = _Cell("react/jsx-runtime")
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell("require=>require(\"./client.react-jsx-runtime.js\")")
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell(False)
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = _Cell(True)
                                            _stmt_stack[-1].append(value_102)
                                            def value_103():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_7105____4e4bc2cc03(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_103()
                                                return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_7105____4e4bc2cc03, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_7105____4e4bc2cc03), (state, ))
                                            value_104 = _roots.keep(value_103())
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_98, value_99, value_100, value_101, value_102, value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_96, value_97, value_107)
                                        with _roots.heap.statement_context:
                                            value_109 = local_t2p_l16_0ee134e0ea_79
                                            value_110 = _Cell(value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell("react-dom")
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell("react-dom")
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell("require=>require(\"./client.react-dom.js\")")
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(False)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell(True)
                                            _stmt_stack[-1].append(value_116)
                                            def value_117():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_7167____641e9e18d0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_117()
                                                return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_7167____641e9e18d0, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_7167____641e9e18d0), (state, ))
                                            value_118 = _roots.keep(value_117())
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_112, value_113, value_114, value_115, value_116, value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = _Cell(value_120)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_110, value_111, value_121)
                                        with _roots.heap.statement_context:
                                            value_123 = local_t2p_l16_0ee134e0ea_79
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell("react-dom/client")
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = _Cell("react-dom/client")
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = _Cell("require=>require(\"./client.react-dom-client.js\")")
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell(False)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = _Cell(True)
                                            _stmt_stack[-1].append(value_130)
                                            def value_131():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_7228____9c74f25dfc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_131()
                                                return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_7228____9c74f25dfc, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_7228____9c74f25dfc), (state, ))
                                            value_132 = _roots.keep(value_131())
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_126, value_127, value_128, value_129, value_130, value_133)
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_124, value_125, value_135)
                                        with _roots.heap.statement_context:
                                            value_137 = local_t2p_l16_0ee134e0ea_79
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _Cell("@tanstack/react-virtual")
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell("@tanstack/react-virtual")
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = _Cell("require=>require(\"./client.react-virtual.js\")")
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell(False)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell(True)
                                            _stmt_stack[-1].append(value_144)
                                            def value_145():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_7303____7840735112(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_145()
                                                return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_7303____7840735112, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_7303____7840735112), (state, ))
                                            value_146 = _roots.keep(value_145())
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_140, value_141, value_142, value_143, value_144, value_147)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_138, value_139, value_149)
                                        value_151 = local_t2p_l16_0ee134e0ea_79
                                        value_152 = value_151
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_77, value_78, value_153)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_155 = local_t2p_l14_1e0578a88a_27
                                value_156 = value_155
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _roots.keep(_Vector([value_157], 1))
                            local_t2p_l17_abcbcd630c_158 = _roots.bind(_Cell(value_158))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_160 = _roots.keep(local_t2p_l17_abcbcd630c_158)
                        value_161 = value_160
                    value_162 = _Cell(value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_22, value_24, value_26, value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = value_163
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_1009____6fda9e7355 = False
def fn_resource_0_mjs_t2p_fn_1009____6fda9e7355(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, local_t2p_l74_dfd2936577_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_1009____6fda9e7355"
    global _linked_fn_resource_0_mjs_t2p_fn_1009____6fda9e7355, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_1009____6fda9e7355:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_1009____6fda9e7355 = True
    with state._heap.frame(state, (local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, local_t2p_l74_dfd2936577_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l70_df915044d4_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("factories")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l75_8904cfc5f1_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l75_8904cfc5f1_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l76_7abea40ec6_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l75_8904cfc5f1_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l76_7abea40ec6_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l77_93acd82ba8_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l77_93acd82ba8_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l75_8904cfc5f1_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l76_7abea40ec6_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l71_410ee583b3_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l78_74f2c69a00_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l78_74f2c69a00_33)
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

_linked_fn_resource_0_mjs_t2p_fn_762____5a234e4048 = False
def fn_resource_0_mjs_t2p_fn_762____5a234e4048(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3, local_t2p_l228_6a7fb1bc94_4, local_t2p_l229_5aaa784563_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_762____5a234e4048"
    global _linked_fn_resource_0_mjs_t2p_fn_762____5a234e4048, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_762____5a234e4048:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_762____5a234e4048 = True
    with state._heap.frame(state, (local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3, local_t2p_l228_6a7fb1bc94_4, local_t2p_l229_5aaa784563_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l226_6c9e9c148d_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l230_8e22a7c75d_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l230_8e22a7c75d_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "installRealmRegistry"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l231_a364d5672e_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l231_a364d5672e_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l230_8e22a7c75d_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l231_a364d5672e_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l232_30d45adcf1_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l232_30d45adcf1_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l230_8e22a7c75d_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l231_a364d5672e_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l225_a8efe57cb0_1.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l233_e0ea624ee3_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l233_e0ea624ee3_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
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

_linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287 = False
def fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287(state, local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2, local_t2p_l348_5ae7dcd2e8_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287, unit_36522bb3f655, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287 = True
    with state._heap.frame(state, (local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2, local_t2p_l348_5ae7dcd2e8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l348_5ae7dcd2e8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_6140")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("cause")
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
                value_11 = local_t2p_l348_5ae7dcd2e8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l345_3f7dd99a61_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l346_6915abd1f2_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l347_8684e3be51_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b = False
def fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b(state, local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1, local_t2p_l477_c38470c0d3_2, local_t2p_l478_ae37251f97_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b = True
    with state._heap.frame(state, (local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1, local_t2p_l477_c38470c0d3_2, local_t2p_l478_ae37251f97_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l478_ae37251f97_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("window_5835")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("window")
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
                value_11 = local_t2p_l478_ae37251f97_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("document_5868")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("document")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l478_ae37251f97_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l475_7e914a0058_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l476_ffeb3cef7b_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l477_c38470c0d3_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_25(value_27, value_29, value_31)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_25(value_20, value_22, value_24))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f = False
def fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f(state, local_t2p_l580_2e3b90f1e5_0, local_t2p_l581_a21ccbd132_1, local_t2p_l582_9d7e92cd4c_2, local_t2p_l583_86a49d153c_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f, unit_36522bb3f655, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f = True
    with state._heap.frame(state, (local_t2p_l580_2e3b90f1e5_0, local_t2p_l581_a21ccbd132_1, local_t2p_l582_9d7e92cd4c_2, local_t2p_l583_86a49d153c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l583_86a49d153c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("descriptors_2747")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l583_86a49d153c_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l583_86a49d153c_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l580_2e3b90f1e5_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l581_a21ccbd132_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l582_9d7e92cd4c_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb = False
def fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb(state, local_t2p_l644_1fb6468999_0, local_t2p_l645_e74e9d1d11_1, local_t2p_l646_9f9576e58c_2, local_t2p_l647_f7fab69391_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb, unit_05b0e11c6767, unit_4d89f1d7a209, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb = True
    with state._heap.frame(state, (local_t2p_l644_1fb6468999_0, local_t2p_l645_e74e9d1d11_1, local_t2p_l646_9f9576e58c_2, local_t2p_l647_f7fab69391_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l647_f7fab69391_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Error")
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = _Cell("JSON")
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(True)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l648_ad779565a6_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l648_ad779565a6_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l648_ad779565a6_13
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = "stringify"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_17,))
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_16, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l649_05842a0753_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l649_05842a0753_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l648_ad779565a6_13
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l649_05842a0753_20
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_23, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l650_18d74559bc_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l650_18d74559bc_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = local_t2p_l650_18d74559bc_26
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l648_ad779565a6_13
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l649_05842a0753_20
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l647_f7fab69391_3.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("name_2497")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _roots.keep(_Vector([value_38], 1))
                                    local_t2p_l651_34cfb1359f_39 = _roots.bind(_Cell(value_39))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = _roots.keep(local_t2p_l651_34cfb1359f_39)
                                value_42 = value_41
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_29, value_31, value_33, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_46)
                        value_48 = value_47 + " is reserved or already exists"
                        value_49 = "binding " + value_48
                        value_50 = value_49
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _roots.keep(_Vector([value_52], 1))
                        local_t2p_l652_5894f26a25_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l652_5894f26a25_53)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_10, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l647_f7fab69391_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l644_1fb6468999_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l645_e74e9d1d11_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l646_9f9576e58c_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                def value_69(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2.get()
                        value_75 = _Cell(value_74)
                        return value_69(value_71, value_73, value_75)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa), (state, capture0, capture1, capture2,))
                value_76 = _roots.keep(value_69(value_64, value_66, value_68))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_77)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0 = False
def fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0(state, local_t2p_l690_e5fb00f723_0, local_t2p_l691_23161ab220_1, local_t2p_l692_134db50d7d_2, local_t2p_l693_291882e2f9_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0, unit_36522bb3f655, unit_a28d0c353178, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0 = True
    with state._heap.frame(state, (local_t2p_l690_e5fb00f723_0, local_t2p_l691_23161ab220_1, local_t2p_l692_134db50d7d_2, local_t2p_l693_291882e2f9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l693_291882e2f9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l693_291882e2f9_3.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l690_e5fb00f723_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l691_23161ab220_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l692_134db50d7d_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_2401_2487_2646__6855ab4b00(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture2.get()
                                value_22 = _Cell(value_21)
                                return value_16(value_18, value_20, value_22)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_2401_2487_2646__6855ab4b00, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_2401_2487_2646__6855ab4b00), (state, capture0, capture1, capture2,))
                        value_23 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l693_291882e2f9_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l690_e5fb00f723_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l691_23161ab220_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l692_134db50d7d_2.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        def value_34(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_35 = capture0.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture1.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture2.get()
                                value_40 = _Cell(value_39)
                                return value_34(value_36, value_38, value_40)
                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237), (state, capture0, capture1, capture2,))
                        value_41 = _roots.keep(value_34(value_29, value_31, value_33))
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_42)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b = False
def fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b(state, local_t2p_l962_0bd80b9ec5_0, local_t2p_l963_56f6105e34_1, local_t2p_l964_7a71a6f838_2, local_t2p_l965_1be1a4cd78_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b, unit_0f7ae018257e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b = True
    with state._heap.frame(state, (local_t2p_l962_0bd80b9ec5_0, local_t2p_l963_56f6105e34_1, local_t2p_l964_7a71a6f838_2, local_t2p_l965_1be1a4cd78_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l965_1be1a4cd78_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l965_1be1a4cd78_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l966_8e3c83d514_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l966_8e3c83d514_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l966_8e3c83d514_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "executionError"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l967_d5ebaad8cd_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l967_d5ebaad8cd_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l966_8e3c83d514_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l967_d5ebaad8cd_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l968_65a52202e9_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l968_65a52202e9_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l968_65a52202e9_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l966_8e3c83d514_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l967_d5ebaad8cd_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l965_1be1a4cd78_3.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("script_3142")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("url")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l965_1be1a4cd78_3.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("cause_3261")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_37, value_42], 2))
                            local_t2p_l969_1e297a988f_43 = _roots.bind(_Cell(value_43))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l969_1e297a988f_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l965_1be1a4cd78_3.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l962_0bd80b9ec5_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l963_56f6105e34_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l964_7a71a6f838_2.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture1.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture2.get()
                        value_66 = _Cell(value_65)
                        return value_60(value_62, value_64, value_66)
                    return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425), (state, capture0, capture1, capture2,))
                value_67 = _roots.keep(value_60(value_55, value_57, value_59))
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_68)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b = False
def fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b(state, local_t2p_l1012_d9641f60b9_0, local_t2p_l1013_78f7c393d1_1, local_t2p_l1014_c613cca9a6_2, local_t2p_l1015_0e45ce844a_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b, unit_a28d0c353178, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b = True
    with state._heap.frame(state, (local_t2p_l1012_d9641f60b9_0, local_t2p_l1013_78f7c393d1_1, local_t2p_l1014_c613cca9a6_2, local_t2p_l1015_0e45ce844a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1015_0e45ce844a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("script_3142")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1015_0e45ce844a_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1015_0e45ce844a_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1012_d9641f60b9_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1013_78f7c393d1_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1014_c613cca9a6_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3149_4346__483a186b48(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3149_4346__483a186b48, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3149_4346__483a186b48), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_4692____9330498e95 = False
def fn_resource_0_mjs_t2p_call_4692____9330498e95(state, local_t2p_l1083_5432959034_0, local_t2p_l1084_e30b5e190e_1, local_t2p_l1085_1218bcd9c5_2, local_t2p_l1086_57a3be4a1d_3, local_t2p_l1087_3316335c97_4):
    "Generated function: fn_resource_0_mjs_t2p_call_4692____9330498e95"
    global _linked_fn_resource_0_mjs_t2p_call_4692____9330498e95, unit_6f581fc356f0
    if not _linked_fn_resource_0_mjs_t2p_call_4692____9330498e95:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        _linked_fn_resource_0_mjs_t2p_call_4692____9330498e95 = True
    with state._heap.frame(state, (local_t2p_l1083_5432959034_0, local_t2p_l1084_e30b5e190e_1, local_t2p_l1085_1218bcd9c5_2, local_t2p_l1086_57a3be4a1d_3, local_t2p_l1087_3316335c97_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1083_5432959034_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1084_e30b5e190e_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1085_1218bcd9c5_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1086_57a3be4a1d_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_method_4692____654f62a3b2(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_method_5158____ef210e0fce = False
def fn_resource_0_mjs_t2p_method_5158____ef210e0fce(state, local_t2p_l1108_afe448de57_0, local_t2p_l1109_d7d3661532_1, local_t2p_l1110_fb1984120f_2, local_t2p_l1111_d7942d751b_3, local_t2p_l1112_37cf3d75dc_4, local_t2p_l1113_b2a2107126_5):
    "Generated function: fn_resource_0_mjs_t2p_method_5158____ef210e0fce"
    global _linked_fn_resource_0_mjs_t2p_method_5158____ef210e0fce, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_5158____ef210e0fce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_5158____ef210e0fce = True
    with state._heap.frame(state, (local_t2p_l1108_afe448de57_0, local_t2p_l1109_d7d3661532_1, local_t2p_l1110_fb1984120f_2, local_t2p_l1111_d7942d751b_3, local_t2p_l1112_37cf3d75dc_4, local_t2p_l1113_b2a2107126_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1109_d7d3661532_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("ScriptRealmError")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l1114_b0fac9944d_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l1114_b0fac9944d_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l1114_b0fac9944d_14
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("stage")
                                _stmt_stack[-1].append(value_18)
                                value_19 = "execute"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_17, value_18, value_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1114_b0fac9944d_14
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("realmId")
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l1111_d7942d751b_3.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("id")
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_24, value_25, value_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l1114_b0fac9944d_14
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("url")
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l1112_37cf3d75dc_4.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_33, value_34, value_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l1114_b0fac9944d_14
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell("message")
                                _stmt_stack[-1].append(value_40)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_41 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(True)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                                        _stmt_stack[-1].append(value_43)
                                        local_t2p_l1115_dbd1b89ee8_43 = value_43
                                        _roots.scopes[-1].append(local_t2p_l1115_dbd1b89ee8_43)
                                    with _roots.heap.statement_context:
                                        value_45 = local_t2p_l1115_dbd1b89ee8_43
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = "stringify"
                                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_47,))
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_46, value_49)
                                        _stmt_stack[-1].append(value_50)
                                        local_t2p_l1116_2736728410_50 = value_50
                                        _roots.scopes[-1].append(local_t2p_l1116_2736728410_50)
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l1115_dbd1b89ee8_43
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l1116_2736728410_50
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_53, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        local_t2p_l1117_af23be2dfd_56 = value_56
                                        _roots.scopes[-1].append(local_t2p_l1117_af23be2dfd_56)
                                    value_58 = local_t2p_l1117_af23be2dfd_56
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l1115_dbd1b89ee8_43
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l1116_2736728410_50
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_64 = local_t2p_l1112_37cf3d75dc_4.get()
                                            value_65 = _Cell(value_64)
                                            value_66 = _Vector([value_65], 1)
                                            local_t2p_l1118_aebb9bd0d5_66 = _roots.bind(_Cell(value_66))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_68 = _roots.keep(local_t2p_l1118_aebb9bd0d5_66)
                                        value_69 = value_68
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_59, value_61, value_63, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_73)
                                value_75 = "script-realms: could not execute " + value_74
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_76 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell(True)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_76, value_77)
                                        _stmt_stack[-1].append(value_78)
                                        local_t2p_l1119_a7f4635d43_78 = value_78
                                        _roots.scopes[-1].append(local_t2p_l1119_a7f4635d43_78)
                                    with _roots.heap.statement_context:
                                        value_80 = local_t2p_l1119_a7f4635d43_78
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = "stringify"
                                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_82,))
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_81, value_84)
                                        _stmt_stack[-1].append(value_85)
                                        local_t2p_l1120_c39107b961_85 = value_85
                                        _roots.scopes[-1].append(local_t2p_l1120_c39107b961_85)
                                    with _roots.heap.statement_context:
                                        value_87 = local_t2p_l1119_a7f4635d43_78
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = local_t2p_l1120_c39107b961_85
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_88, value_90)
                                        _stmt_stack[-1].append(value_91)
                                        local_t2p_l1121_bb05cbfa67_91 = value_91
                                        _roots.scopes[-1].append(local_t2p_l1121_bb05cbfa67_91)
                                    value_93 = local_t2p_l1121_bb05cbfa67_91
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = local_t2p_l1119_a7f4635d43_78
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l1120_c39107b961_85
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l1111_d7942d751b_3.get()
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell("id")
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_100, value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = _roots.keep(_Vector([value_103], 1))
                                            local_t2p_l1122_b3c1f89f72_104 = _roots.bind(_Cell(value_104))
                                        value_106 = _roots.keep(local_t2p_l1122_b3c1f89f72_104)
                                        value_107 = value_106
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_94, value_96, value_98, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = value_109
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_111)
                                value_113 = value_112 + ""
                                value_114 = " in " + value_113
                                value_115 = value_75 + value_114
                                value_116 = value_115
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_39, value_40, value_118)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l1114_b0fac9944d_14
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("cause")
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l1113_b2a2107126_5.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_121, value_122, value_124)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_126 = local_t2p_l1114_b0fac9944d_14
                            value_127 = value_126
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _roots.keep(_Vector([value_128], 1))
                        local_t2p_l1123_ac5b5e871f_129 = _roots.bind(_Cell(value_129))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = _roots.keep(local_t2p_l1123_ac5b5e871f_129)
                    value_132 = value_131
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_13, value_133)
                _stmt_stack[-1].append(value_134)
                _roots.operands[0].append(value_134)
                return value_134
            except (_Return, _Thrown) as _stmt_error:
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
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_135)
                return value_135
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_7560____39edd68bfc = False
def fn_resource_0_mjs_t2p_call_7560____39edd68bfc(state, local_t2p_l1323_d093f98300_0, local_t2p_l1324_4e4b2a8f03_1, local_t2p_l1325_1b71715160_2, local_t2p_l1326_d8536add1b_3):
    "Generated function: fn_resource_0_mjs_t2p_call_7560____39edd68bfc"
    global _linked_fn_resource_0_mjs_t2p_call_7560____39edd68bfc, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_7560____39edd68bfc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_7560____39edd68bfc = True
    with state._heap.frame(state, (local_t2p_l1323_d093f98300_0, local_t2p_l1324_4e4b2a8f03_1, local_t2p_l1325_1b71715160_2, local_t2p_l1326_d8536add1b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1326_d8536add1b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1323_d093f98300_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1324_4e4b2a8f03_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1325_1b71715160_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1326_d8536add1b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_7560____865129e65e(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_resource_0_mjs_t2p_call_15299____76f1150330 = False
def fn_resource_0_mjs_t2p_call_15299____76f1150330(state, local_t2p_l2065_f818bd569b_0, local_t2p_l2066_d5a66c5a64_1, local_t2p_l2067_d8eca857ac_2, local_t2p_l2068_5377bab668_3, local_t2p_l2069_8a3b829e20_4):
    "Generated function: fn_resource_0_mjs_t2p_call_15299____76f1150330"
    global _linked_fn_resource_0_mjs_t2p_call_15299____76f1150330, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_15299____76f1150330:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_15299____76f1150330 = True
    with state._heap.frame(state, (local_t2p_l2065_f818bd569b_0, local_t2p_l2066_d5a66c5a64_1, local_t2p_l2067_d8eca857ac_2, local_t2p_l2068_5377bab668_3, local_t2p_l2069_8a3b829e20_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2065_f818bd569b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2066_d5a66c5a64_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2067_d8eca857ac_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2068_5377bab668_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2069_8a3b829e20_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_method_15299____a37f1deef2(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_16257____6c055a238d = False
def fn_resource_0_mjs_t2p_call_16257____6c055a238d(state, local_t2p_l2180_de97ee5f90_0, local_t2p_l2181_74553be107_1, local_t2p_l2182_0f3b409b9e_2, local_t2p_l2183_8bc93859a1_3, local_t2p_l2184_9f42a4bd69_4, local_t2p_l2185_58c475bb7c_5, local_t2p_l2186_5ac137252b_6):
    "Generated function: fn_resource_0_mjs_t2p_call_16257____6c055a238d"
    global _linked_fn_resource_0_mjs_t2p_call_16257____6c055a238d, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_16257____6c055a238d:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_16257____6c055a238d = True
    with state._heap.frame(state, (local_t2p_l2180_de97ee5f90_0, local_t2p_l2181_74553be107_1, local_t2p_l2182_0f3b409b9e_2, local_t2p_l2183_8bc93859a1_3, local_t2p_l2184_9f42a4bd69_4, local_t2p_l2185_58c475bb7c_5, local_t2p_l2186_5ac137252b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2180_de97ee5f90_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2181_74553be107_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2182_0f3b409b9e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2186_5ac137252b_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2183_8bc93859a1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2184_9f42a4bd69_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2186_5ac137252b_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_16257____ae90b4e125(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_resource_0_mjs_t2p_method_17807____0e43013faa = False
def fn_resource_0_mjs_t2p_method_17807____0e43013faa(state, local_t2p_l2462_b2c53a0912_0, local_t2p_l2463_2848b3f9ca_1, local_t2p_l2464_84c289acfe_2, local_t2p_l2465_780bb27ad6_3, local_t2p_l2466_3e6af022c2_4):
    "Generated function: fn_resource_0_mjs_t2p_method_17807____0e43013faa"
    global _linked_fn_resource_0_mjs_t2p_method_17807____0e43013faa, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_17807____0e43013faa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_17807____0e43013faa = True
    with state._heap.frame(state, (local_t2p_l2462_b2c53a0912_0, local_t2p_l2463_2848b3f9ca_1, local_t2p_l2464_84c289acfe_2, local_t2p_l2465_780bb27ad6_3, local_t2p_l2466_3e6af022c2_4,)) as _roots:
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
                                        value_6 = local_t2p_l2465_780bb27ad6_3.get()
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = _Cell(value_6)
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell("records")
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                        _stmt_stack[-1].append(value_9)
                                        local_t2p_l2467_37015ba4b4_9 = value_9
                                        _roots.scopes[-1].append(local_t2p_l2467_37015ba4b4_9)
                                    with _roots.heap.statement_context:
                                        value_11 = local_t2p_l2467_37015ba4b4_9
                                        value_12 = _Cell(value_11)
                                        _stmt_stack[-1].append(value_12)
                                        value_13 = "get"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                        _stmt_stack[-1].append(value_16)
                                        local_t2p_l2468_49bea95f7b_16 = value_16
                                        _roots.scopes[-1].append(local_t2p_l2468_49bea95f7b_16)
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l2467_37015ba4b4_9
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l2468_49bea95f7b_16
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l2469_0abe71dbcf_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l2469_0abe71dbcf_22)
                                    value_24 = local_t2p_l2469_0abe71dbcf_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l2467_37015ba4b4_9
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l2468_49bea95f7b_16
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l2466_3e6af022c2_4.get()
                                            value_31 = _Cell(value_30)
                                            value_32 = _Vector([value_31], 1)
                                            local_t2p_l2470_7d04291b05_32 = _roots.bind(_Cell(value_32))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_34 = _roots.keep(local_t2p_l2470_7d04291b05_32)
                                        value_35 = value_34
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                local_t2p_l2471_eb2834472f_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l2471_eb2834472f_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l2471_eb2834472f_38
                            value_41 = value_40.tag
                            value_42 = value_41 == 0
                            value_43 = value_42
                            if not value_42:
                                value_44 = local_t2p_l2471_eb2834472f_38
                                value_45 = value_44.tag
                                value_46 = value_45 == 1
                                value_43 = value_46
                            if value_43:
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_48)
                                value_47 = value_48
                            else:
                                value_49 = local_t2p_l2471_eb2834472f_38
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("declarationEpoch")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_47 = value_52
                            value_53 = _roots.keep(value_47)
                        local_t2p_l2472_1dd63f55ca_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l2472_1dd63f55ca_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l2472_1dd63f55ca_53
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    value_58 = value_57
                    if not value_57:
                        value_59 = local_t2p_l2472_1dd63f55ca_53
                        value_60 = value_59.tag
                        value_61 = value_60 == 1
                        value_58 = value_61
                    if value_58:
                        value_63 = 0.0
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_62 = value_64
                    else:
                        value_65 = local_t2p_l2472_1dd63f55ca_53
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

_linked_fn_resource_0_mjs_t2p_call_18177____ece8be7fd9 = False
def fn_resource_0_mjs_t2p_call_18177____ece8be7fd9(state, local_t2p_l2594_ea5c1a321f_0, local_t2p_l2595_59b0245e7d_1, local_t2p_l2596_227c040324_2, local_t2p_l2597_9d3a32059e_3, local_t2p_l2598_5110a52ad7_4):
    "Generated function: fn_resource_0_mjs_t2p_call_18177____ece8be7fd9"
    global _linked_fn_resource_0_mjs_t2p_call_18177____ece8be7fd9, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_18177____ece8be7fd9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_18177____ece8be7fd9 = True
    with state._heap.frame(state, (local_t2p_l2594_ea5c1a321f_0, local_t2p_l2595_59b0245e7d_1, local_t2p_l2596_227c040324_2, local_t2p_l2597_9d3a32059e_3, local_t2p_l2598_5110a52ad7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2594_ea5c1a321f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2595_59b0245e7d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2596_227c040324_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2597_9d3a32059e_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2598_5110a52ad7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_method_18177____4a9f2b0f43(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_19460____f00fb8b642 = False
def fn_resource_0_mjs_t2p_call_19460____f00fb8b642(state, local_t2p_l2793_29f223a44c_0, local_t2p_l2794_0ab71f0033_1, local_t2p_l2795_9ff50ed9f5_2, local_t2p_l2796_53cb465322_3, local_t2p_l2797_785b1071ba_4):
    "Generated function: fn_resource_0_mjs_t2p_call_19460____f00fb8b642"
    global _linked_fn_resource_0_mjs_t2p_call_19460____f00fb8b642, unit_05b0e11c6767, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_19460____f00fb8b642:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_19460____f00fb8b642 = True
    with state._heap.frame(state, (local_t2p_l2793_29f223a44c_0, local_t2p_l2794_0ab71f0033_1, local_t2p_l2795_9ff50ed9f5_2, local_t2p_l2796_53cb465322_3, local_t2p_l2797_785b1071ba_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2793_29f223a44c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2794_0ab71f0033_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2795_9ff50ed9f5_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2796_53cb465322_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2797_785b1071ba_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_method_19460____8d0a33de05(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_19989____fda88e94a8 = False
def fn_resource_0_mjs_t2p_method_19989____fda88e94a8(state, local_t2p_l2868_b317765c19_0, local_t2p_l2869_ddd0305f97_1, local_t2p_l2870_2aee5315ee_2, local_t2p_l2871_691a6d4acb_3, local_t2p_l2872_70ca752c9f_4, local_t2p_l2873_c16f6eaadb_5):
    "Generated function: fn_resource_0_mjs_t2p_method_19989____fda88e94a8"
    global _linked_fn_resource_0_mjs_t2p_method_19989____fda88e94a8, unit_2d3b924127bd, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_19989____fda88e94a8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_19989____fda88e94a8 = True
    with state._heap.frame(state, (local_t2p_l2868_b317765c19_0, local_t2p_l2869_ddd0305f97_1, local_t2p_l2870_2aee5315ee_2, local_t2p_l2871_691a6d4acb_3, local_t2p_l2872_70ca752c9f_4, local_t2p_l2873_c16f6eaadb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l2873_c16f6eaadb_5.get()
                        local_t2p_l2874_8fdb0a19c9_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2874_8fdb0a19c9_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "version"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        local_t2p_l2875_fa6bfcd261_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2875_fa6bfcd261_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2874_8fdb0a19c9_7
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l2875_fa6bfcd261_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_13, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l2876_52add3e195_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l2876_52add3e195_16)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_18 = local_t2p_l2876_52add3e195_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = 1.0
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l2877_b1b7ff14a7_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l2877_b1b7ff14a7_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l2874_8fdb0a19c9_7
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l2875_fa6bfcd261_10
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l2877_b1b7ff14a7_23
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(True)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_26, value_28, value_30, value_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = local_t2p_l2877_b1b7ff14a7_23
                            value_34 = value_33
                        value_35 = _roots.keep(value_34)
                    value_36 = _roots.keep(value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_37 = _Vector([], 0)
                                local_t2p_l2878_02cfe5e390_37 = _roots.bind(_Cell(value_37))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = _roots.keep(local_t2p_l2878_02cfe5e390_37)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l2871_691a6d4acb_3.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("mutateListeners")
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_40, value_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l2878_02cfe5e390_37)
                            value_48 = value_47
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l2879_a3a324f11c_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l2879_a3a324f11c_52.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(0.0)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_55, value_56)
                        local_t2p_l2880_e3fd7a56c0_57 = value_57
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_59 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_61 = local_t2p_l2880_e3fd7a56c0_57
                                            value_62 = value_61 >= 0.0
                                            value_63 = value_62
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_63:
                                            break
                                        try:
                                            def value_64():
                                                nonlocal local_t2p_l2880_e3fd7a56c0_57
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l2879_a3a324f11c_52.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = local_t2p_l2880_e3fd7a56c0_57
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_66, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        local_t2p_l2881_34a726802b_69 = value_69
                                                        _roots.scopes[-1].append(local_t2p_l2881_34a726802b_69)
                                                    with _roots.heap.statement_context:
                                                        value_71 = local_t2p_l2881_34a726802b_69
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_75 = local_t2p_l2872_70ca752c9f_4.get()
                                                                value_76 = _Cell(value_75)
                                                                value_77 = _Vector([value_76], 1)
                                                                local_t2p_l2882_d7691964a6_77 = _roots.bind(_Cell(value_77))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_79 = _roots.keep(local_t2p_l2882_d7691964a6_77)
                                                            value_80 = value_79
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = _Cell(True)
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_72, value_74, value_81, value_82, value_83)
                                                        _stmt_stack[-1].append(value_84)
                                            value_64()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_85():
                                                nonlocal local_t2p_l2880_e3fd7a56c0_57
                                                _stmt_stack.append([])
                                                try:
                                                    value_86 = local_t2p_l2879_a3a324f11c_52.get()
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = local_t2p_l2880_e3fd7a56c0_57
                                                    value_89 = value_88 + 1.0
                                                    value_90 = _Cell(value_89)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_87, value_90)
                                                    local_t2p_l2880_e3fd7a56c0_57 = value_91
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_85()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_60:
                                if value_60.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2883_26a18b66a6_91 = _roots.bind(_Cell(value_60.value))
                                        with _roots.heap.statement_context:
                                            value_93 = None
                                            try:
                                                try:
                                                    def value_95():
                                                        nonlocal local_t2p_l2880_e3fd7a56c0_57
                                                        with _roots.heap.statement_context:
                                                            value_96 = local_t2p_l2879_a3a324f11c_52.get()
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _Cell(value_96)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_97)
                                                    value_95()
                                                except _Thrown as value_94:
                                                    if value_94.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2884_5eae0c7da6_98 = _roots.bind(_Cell(value_94.value))
                                                    else:
                                                        raise
                                            except BaseException as value_94:
                                                value_93 = value_94
                                            if not isinstance(value_93, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_93):
                                                        pass
                                                except BaseException as value_94:
                                                    value_93 = value_94
                                            if value_93 is not None:
                                                raise value_93
                                        _stmt_stack.append([])
                                        try:
                                            value_100 = local_t2p_l2883_26a18b66a6_91.get()
                                            _stmt_stack[-1].append(value_100)
                                            raise _Thrown("_exception_1aae260824799b", value_100, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                    _stmt_stack.append([])
                                    try:
                                        value_101 = local_t2p_l2879_a3a324f11c_52.get()
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_102)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_60:
                                value_59 = value_60
                        if value_59 is not None:
                            raise value_59
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l2871_691a6d4acb_3.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("dirty")
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_105, value_106)
                        _stmt_stack[-1].append(value_107)
                        local_t2p_l2885_8148a133b5_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l2885_8148a133b5_107)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l2885_8148a133b5_107
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = "add"
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_111,))
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_110, value_113)
                        _stmt_stack[-1].append(value_114)
                        local_t2p_l2886_4d7394d300_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l2886_4d7394d300_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l2885_8148a133b5_107
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l2886_4d7394d300_114
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_117, value_119)
                        _stmt_stack[-1].append(value_120)
                        local_t2p_l2887_2942209dab_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l2887_2942209dab_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = local_t2p_l2887_2942209dab_120
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l2885_8148a133b5_107
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l2886_4d7394d300_114
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    with _roots.heap.scope_context:
                        try:
                            value_128 = local_t2p_l2873_c16f6eaadb_5.get()
                            value_129 = _Cell(value_128)
                            value_130 = _Vector([value_129], 1)
                            local_t2p_l2888_dbea72fed7_130 = _roots.bind(_Cell(value_130))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = _roots.keep(local_t2p_l2888_dbea72fed7_130)
                        value_133 = value_132
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_123, value_125, value_127, value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = value_135
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l2871_691a6d4acb_3.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("flushScheduled")
                _stmt_stack[-1].append(value_139)
                value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_138, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_141)
                value_143 = not (value_142)
                value_144 = value_143
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_144,))
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_146)
                if value_147:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_148 = local_t2p_l2871_691a6d4acb_3.get()
                                local_t2p_l2889_9fbe72d862_148 = value_148
                                _roots.scopes[-1].append(local_t2p_l2889_9fbe72d862_148)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_150 = "flushScheduled"
                                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_150,))
                                local_t2p_l2890_a92042bd63_151 = value_151
                                _roots.scopes[-1].append(local_t2p_l2890_a92042bd63_151)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_153 = True
                                    value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_153,))
                                    local_t2p_l2891_dcab88f2e5_154 = value_154
                                    _roots.scopes[-1].append(local_t2p_l2891_dcab88f2e5_154)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_156 = local_t2p_l2889_9fbe72d862_148
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = local_t2p_l2890_a92042bd63_151
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l2891_dcab88f2e5_154
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(True)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_157, value_159, value_161, value_162)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_164 = local_t2p_l2891_dcab88f2e5_154
                                value_165 = value_164
                            value_166 = _roots.keep(value_165)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_167 = _Cell("queueMicrotask")
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(True)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_167, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_173 = _Cell("")
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(0.0)
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell("()=>{this.flush()}")
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell(False)
                                _stmt_stack[-1].append(value_176)
                                value_177 = _Cell(True)
                                _stmt_stack[-1].append(value_177)
                                value_178 = local_t2p_l2868_b317765c19_0.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l2871_691a6d4acb_3.get()
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                def value_182(capture0, capture1):
                                    def invoke(argument2, argument3, argument4, argument5):
                                        return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_20157____b802e9679e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_183 = capture0.get()
                                        value_184 = _Cell(value_183)
                                        value_185 = capture1.get()
                                        value_186 = _storage._copy_1aae260824799b(value_185, True)
                                        value_187 = _Cell(value_186)
                                        return value_182(value_184, value_187)
                                    return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_20157____b802e9679e, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_20157____b802e9679e), (state, capture0, capture1,))
                                value_188 = _roots.keep(value_182(value_179, value_181))
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_173, value_174, value_175, value_176, value_177, value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = _roots.keep(_Vector([value_191], 1))
                                local_t2p_l2892_29ce2b5977_192 = _roots.bind(_Cell(value_192))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_194 = _roots.keep(local_t2p_l2892_29ce2b5977_192)
                            value_195 = value_194
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("queueMicrotask")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(True)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_170, value_172, value_196, value_197, value_198)
                        _stmt_stack[-1].append(value_199)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_200)
                raise _Return(value_200)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_20178____ccc75cd6c4 = False
def fn_resource_0_mjs_t2p_method_20178____ccc75cd6c4(state, local_t2p_l2898_8ce9f2b924_0, local_t2p_l2899_da4f491e27_1, local_t2p_l2900_6ede755032_2, local_t2p_l2901_d47f5c823d_3, local_t2p_l2902_bd0ea40e7b_4):
    "Generated function: fn_resource_0_mjs_t2p_method_20178____ccc75cd6c4"
    global _linked_fn_resource_0_mjs_t2p_method_20178____ccc75cd6c4, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_20178____ccc75cd6c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_20178____ccc75cd6c4 = True
    with state._heap.frame(state, (local_t2p_l2898_8ce9f2b924_0, local_t2p_l2899_da4f491e27_1, local_t2p_l2900_6ede755032_2, local_t2p_l2901_d47f5c823d_3, local_t2p_l2902_bd0ea40e7b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = _Vector([], 0)
                                local_t2p_l2903_7675bd90fe_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = _roots.keep(local_t2p_l2903_7675bd90fe_6)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = local_t2p_l2902_bd0ea40e7b_4.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("declarationListeners")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_9, value_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l2903_7675bd90fe_6)
                            value_17 = value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l2904_3277d39b56_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l2904_3277d39b56_21.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(0.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_24, value_25)
                        local_t2p_l2905_f27de97a05_26 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l2905_f27de97a05_26
                                            value_31 = value_30 >= 0.0
                                            value_32 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_32:
                                            break
                                        try:
                                            def value_33():
                                                nonlocal local_t2p_l2905_f27de97a05_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l2904_3277d39b56_21.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = local_t2p_l2905_f27de97a05_26
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_35, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l2906_b77548101b_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l2906_b77548101b_38)
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l2906_b77548101b_38
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_44 = _Vector([], 0)
                                                                local_t2p_l2907_8fb35d0450_44 = _roots.bind(_Cell(value_44))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_46 = _roots.keep(local_t2p_l2907_8fb35d0450_44)
                                                            value_47 = value_46
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(True)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_41, value_43, value_48, value_49, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                            value_33()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_52():
                                                nonlocal local_t2p_l2905_f27de97a05_26
                                                _stmt_stack.append([])
                                                try:
                                                    value_53 = local_t2p_l2904_3277d39b56_21.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l2905_f27de97a05_26
                                                    value_56 = value_55 + 1.0
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_54, value_57)
                                                    local_t2p_l2905_f27de97a05_26 = value_58
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_52()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_29:
                                if value_29.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2908_4886336e0d_58 = _roots.bind(_Cell(value_29.value))
                                        with _roots.heap.statement_context:
                                            value_60 = None
                                            try:
                                                try:
                                                    def value_62():
                                                        nonlocal local_t2p_l2905_f27de97a05_26
                                                        with _roots.heap.statement_context:
                                                            value_63 = local_t2p_l2904_3277d39b56_21.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_64)
                                                    value_62()
                                                except _Thrown as value_61:
                                                    if value_61.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2909_b7755bb608_65 = _roots.bind(_Cell(value_61.value))
                                                    else:
                                                        raise
                                            except BaseException as value_61:
                                                value_60 = value_61
                                            if not isinstance(value_60, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_60):
                                                        pass
                                                except BaseException as value_61:
                                                    value_60 = value_61
                                            if value_60 is not None:
                                                raise value_60
                                        _stmt_stack.append([])
                                        try:
                                            value_67 = local_t2p_l2908_4886336e0d_58.get()
                                            _stmt_stack[-1].append(value_67)
                                            raise _Thrown("_exception_1aae260824799b", value_67, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_29:
                            value_28 = value_29
                        if not isinstance(value_28, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_28):
                                    _stmt_stack.append([])
                                    try:
                                        value_68 = local_t2p_l2904_3277d39b56_21.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_69)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_29:
                                value_28 = value_29
                        if value_28 is not None:
                            raise value_28
            _stmt_stack.append([])
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_71)
                raise _Return(value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_26917____d029c85b79 = False
def fn_resource_0_mjs_t2p_fn_26917____d029c85b79(state, local_t2p_l3222_cfa87a9e7e_0, local_t2p_l3223_9d685d90fa_1, local_t2p_l3224_f2e56703c3_2, local_t2p_l3225_46a14e70c9_3, local_t2p_l3226_5037ae6c20_4, local_t2p_l3227_038c017f9f_5, local_t2p_l3228_178f1589fd_6, local_t2p_l3229_37f4c55120_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_26917____d029c85b79"
    global _linked_fn_resource_0_mjs_t2p_fn_26917____d029c85b79, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_fn_26917____d029c85b79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_fn_26917____d029c85b79 = True
    with state._heap.frame(state, (local_t2p_l3222_cfa87a9e7e_0, local_t2p_l3223_9d685d90fa_1, local_t2p_l3224_f2e56703c3_2, local_t2p_l3225_46a14e70c9_3, local_t2p_l3226_5037ae6c20_4, local_t2p_l3227_038c017f9f_5, local_t2p_l3228_178f1589fd_6, local_t2p_l3229_37f4c55120_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3227_038c017f9f_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = "string"
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_14, value_17)
                value_19 = not (value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l3230_face99d4a9_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l3230_face99d4a9_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l3230_face99d4a9_24
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("key")
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l3226_5037ae6c20_4.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_27, value_28, value_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l3230_face99d4a9_24
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("member")
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = 0.0
                                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_35,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_33, value_34, value_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l3230_face99d4a9_24
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("selector")
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l3227_038c017f9f_5.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_42, value_43, value_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l3230_face99d4a9_24
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell("equal")
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l3228_178f1589fd_6.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_48, value_49, value_51)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = local_t2p_l3230_face99d4a9_24
                            value_54 = value_53
                        _roots.operands[0].append(value_54)
                        return value_54
                    except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l3228_178f1589fd_6.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_56)
                value_58 = value_57
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_58,))
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = "string"
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_60, value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_67)
                if value_68:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_69)
                                local_t2p_l3231_c7aa039632_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l3231_c7aa039632_69)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l3231_c7aa039632_69
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell("key")
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l3227_038c017f9f_5.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_72, value_73, value_75)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l3231_c7aa039632_69
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("member")
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l3228_178f1589fd_6.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_78, value_79, value_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l3231_c7aa039632_69
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell("selector")
                                _stmt_stack[-1].append(value_85)
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = 0.0
                                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_86,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = value_88
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_84, value_85, value_90)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_92 = local_t2p_l3231_c7aa039632_69
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell("equal")
                                _stmt_stack[-1].append(value_94)
                                with _roots.heap.scope_context:
                                    try:
                                        value_95 = 0.0
                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_95,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = value_97
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_93, value_94, value_99)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_101 = local_t2p_l3231_c7aa039632_69
                            value_102 = value_101
                        _roots.operands[0].append(value_102)
                        return value_102
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l3232_9ee610461c_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l3232_9ee610461c_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l3232_9ee610461c_103
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("key")
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l3227_038c017f9f_5.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_106, value_107, value_109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l3232_9ee610461c_103
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell("member")
                        _stmt_stack[-1].append(value_113)
                        with _roots.heap.scope_context:
                            try:
                                value_114 = 0.0
                                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_114,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_116)
                            value_117 = value_116
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_112, value_113, value_118)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l3232_9ee610461c_103
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("selector")
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l3228_178f1589fd_6.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_121, value_122, value_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_126 = local_t2p_l3232_9ee610461c_103
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("equal")
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l3229_37f4c55120_7.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_127, value_128, value_130)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_132 = local_t2p_l3232_9ee610461c_103
                    value_133 = value_132
                _roots.operands[0].append(value_133)
                return value_133
            except (_Return, _Thrown) as _stmt_error:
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
                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_134)
                return value_134
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_27246____82a2d8c410 = False
def fn_resource_0_mjs_t2p_fn_27246____82a2d8c410(state, local_t2p_l3267_09875f257f_0, local_t2p_l3268_acd627d0bb_1, local_t2p_l3269_da3862c4f4_2, local_t2p_l3270_edac18ac07_3, local_t2p_l3271_64631f0be1_4, local_t2p_l3272_6e70aa32de_5, local_t2p_l3273_93467d3db2_6, local_t2p_l3274_746213927d_7, local_t2p_l3275_c15127d773_8, local_t2p_l3276_4568ea5a5a_9, local_t2p_l3277_bf08cdcc57_10, local_t2p_l3278_16953aae1f_11, local_t2p_l3279_c11c739f4f_12):
    "Generated function: fn_resource_0_mjs_t2p_fn_27246____82a2d8c410"
    global _linked_fn_resource_0_mjs_t2p_fn_27246____82a2d8c410, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_27246____82a2d8c410:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_27246____82a2d8c410 = True
    with state._heap.frame(state, (local_t2p_l3267_09875f257f_0, local_t2p_l3268_acd627d0bb_1, local_t2p_l3269_da3862c4f4_2, local_t2p_l3270_edac18ac07_3, local_t2p_l3271_64631f0be1_4, local_t2p_l3272_6e70aa32de_5, local_t2p_l3273_93467d3db2_6, local_t2p_l3274_746213927d_7, local_t2p_l3275_c15127d773_8, local_t2p_l3276_4568ea5a5a_9, local_t2p_l3277_bf08cdcc57_10, local_t2p_l3278_16953aae1f_11, local_t2p_l3279_c11c739f4f_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = _Cell("hooks")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l3280_fcac4ce013_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3280_fcac4ce013_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("cacheKey")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l3281_6ef702e8f3_20 = value_20
                _roots.scopes[-1].append(local_t2p_l3281_6ef702e8f3_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("hook")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l3282_35d285cc9b_24 = value_24
                _roots.scopes[-1].append(local_t2p_l3282_35d285cc9b_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l3278_16953aae1f_11.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = 0.0
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_28,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_27, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_34,))
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_36)
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l3273_93467d3db2_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l3280_fcac4ce013_16
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l3271_64631f0be1_4.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l3283_e4e2975c1a_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l3283_e4e2975c1a_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l3283_e4e2975c1a_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "get"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l3284_e369f983cb_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l3284_e369f983cb_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l3283_e4e2975c1a_45
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l3284_e369f983cb_52
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_55, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l3285_c56f8236ee_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l3285_c56f8236ee_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l3285_c56f8236ee_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l3283_e4e2975c1a_45
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l3284_e369f983cb_52
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    with _roots.heap.scope_context:
                        try:
                            value_66 = local_t2p_l3278_16953aae1f_11.get()
                            value_67 = _Cell(value_66)
                            value_68 = _Vector([value_67], 1)
                            local_t2p_l3286_ba44afa505_68 = _roots.bind(_Cell(value_68))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_70 = _roots.keep(local_t2p_l3286_ba44afa505_68)
                        value_71 = value_70
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_61, value_63, value_65, value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l3280_fcac4ce013_16
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    try:
                        value_81 = 0.0
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_81,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_83)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_80, value_85)
                value_87 = value_86
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_87,))
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_89)
                if value_90:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_91 = _Cell("Map")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_95 = _Vector([], 0)
                                            local_t2p_l3287_9701f60321_95 = _roots.bind(_Cell(value_95))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_97 = _roots.keep(local_t2p_l3287_9701f60321_95)
                                        value_98 = value_97
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_94, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l3288_8952e1f7b5_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l3288_8952e1f7b5_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l3280_fcac4ce013_16
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l3288_8952e1f7b5_100
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_103, value_105)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_107 = local_t2p_l3288_8952e1f7b5_100
                                value_108 = value_107
                            value_109 = _roots.keep(value_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_110 = local_t2p_l3271_64631f0be1_4.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                                _stmt_stack[-1].append(value_112)
                                local_t2p_l3289_9e43a8427a_112 = value_112
                                _roots.scopes[-1].append(local_t2p_l3289_9e43a8427a_112)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l3289_9e43a8427a_112
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = "set"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_115, value_118)
                                _stmt_stack[-1].append(value_119)
                                local_t2p_l3290_a0e75e4445_119 = value_119
                                _roots.scopes[-1].append(local_t2p_l3290_a0e75e4445_119)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l3289_9e43a8427a_112
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l3290_a0e75e4445_119
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_122, value_124)
                                _stmt_stack[-1].append(value_125)
                                local_t2p_l3291_be3d168630_125 = value_125
                                _roots.scopes[-1].append(local_t2p_l3291_be3d168630_125)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_127 = local_t2p_l3291_be3d168630_125
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = local_t2p_l3289_9e43a8427a_112
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l3290_a0e75e4445_119
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l3278_16953aae1f_11.get()
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l3280_fcac4ce013_16
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _roots.keep(_Vector([value_134, value_138], 2))
                                    local_t2p_l3292_0ac763669d_139 = _roots.bind(_Cell(value_139))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_141 = _roots.keep(local_t2p_l3292_0ac763669d_139)
                                value_142 = value_141
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_128, value_130, value_132, value_143)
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
                value_146 = local_t2p_l3281_6ef702e8f3_20
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                with _roots.heap.scope_context:
                    try:
                        value_148 = local_t2p_l3279_c11c739f4f_12.get()
                        local_t2p_l3293_21507ef8c5_148 = value_148
                        _roots.scopes[-1].append(local_t2p_l3293_21507ef8c5_148)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_150 = local_t2p_l3293_21507ef8c5_148
                    value_151 = value_150.tag
                    value_152 = value_151 == 0
                    value_153 = value_152
                    if not value_152:
                        value_154 = local_t2p_l3293_21507ef8c5_148
                        value_155 = value_154.tag
                        value_156 = value_155 == 1
                        value_153 = value_156
                    if value_153:
                        value_158 = local_t2p_l3270_edac18ac07_3.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159)
                        _stmt_stack[-1].append(value_160)
                        value_157 = value_160
                    else:
                        value_161 = local_t2p_l3293_21507ef8c5_148
                        value_157 = value_161
                    value_162 = _roots.keep(value_157)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_163)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = local_t2p_l3282_35d285cc9b_24
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_167 = local_t2p_l3280_fcac4ce013_16
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168)
                        _stmt_stack[-1].append(value_169)
                        local_t2p_l3294_5eb8c8f3f4_169 = value_169
                        _roots.scopes[-1].append(local_t2p_l3294_5eb8c8f3f4_169)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_171 = local_t2p_l3294_5eb8c8f3f4_169
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = "get"
                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_173,))
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_172, value_175)
                        _stmt_stack[-1].append(value_176)
                        local_t2p_l3295_3bf6f7cfa3_176 = value_176
                        _roots.scopes[-1].append(local_t2p_l3295_3bf6f7cfa3_176)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_178 = local_t2p_l3294_5eb8c8f3f4_169
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = local_t2p_l3295_3bf6f7cfa3_176
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_179, value_181)
                        _stmt_stack[-1].append(value_182)
                        local_t2p_l3296_79c1228758_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l3296_79c1228758_182)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_184 = local_t2p_l3296_79c1228758_182
                    value_185 = _Cell(value_184)
                    _stmt_stack[-1].append(value_185)
                    value_186 = local_t2p_l3294_5eb8c8f3f4_169
                    value_187 = _Cell(value_186)
                    _stmt_stack[-1].append(value_187)
                    value_188 = local_t2p_l3295_3bf6f7cfa3_176
                    value_189 = _Cell(value_188)
                    _stmt_stack[-1].append(value_189)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_190 = local_t2p_l3281_6ef702e8f3_20
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _roots.keep(_Vector([value_193], 1))
                            local_t2p_l3297_4ae10a3053_194 = _roots.bind(_Cell(value_194))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_196 = _roots.keep(local_t2p_l3297_4ae10a3053_194)
                        value_197 = value_196
                    value_198 = _Cell(value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_185, value_187, value_189, value_198)
                    _stmt_stack[-1].append(value_199)
                    value_200 = value_199
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_166, value_201)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_203 = local_t2p_l3282_35d285cc9b_24
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                with _roots.heap.scope_context:
                    try:
                        value_207 = 0.0
                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_207,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_209)
                    value_210 = value_209
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_206, value_211)
                value_213 = value_212
                value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_213,))
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_215)
                if value_216:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_217 = _Cell("hook")
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell("(keyOrSelector,second,equal)=>{const call=keyedHookCall(defaultKey,keyOrSelector,second,equal);return observableHook((call.key===void 0?void 0:call.member===void 0?source(call.key):source(call.key,call.member))??absentSource)(call.selector??identity,call.equal)}")
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(False)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(True)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = local_t2p_l3267_09875f257f_0.get()
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = _Cell(value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = local_t2p_l3268_acd627d0bb_1.get()
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = local_t2p_l3269_da3862c4f4_2.get()
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = local_t2p_l3278_16953aae1f_11.get()
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = local_t2p_l3279_c11c739f4f_12.get()
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = local_t2p_l3272_6e70aa32de_5.get()
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = _Cell(value_232)
                                    _stmt_stack[-1].append(value_233)
                                    def value_234(capture0, capture1, capture2, capture3, capture4, capture5):
                                        def invoke(argument6, argument7, argument8, argument9):
                                            return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_27533____4bfe2f2c00(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                                        def clone():
                                            value_235 = capture0.get()
                                            value_236 = _Cell(value_235)
                                            value_237 = capture1.get()
                                            value_238 = _Cell(value_237)
                                            value_239 = capture2.get()
                                            value_240 = _Cell(value_239)
                                            value_241 = capture3.get()
                                            value_242 = _storage._copy_1aae260824799b(value_241, True)
                                            value_243 = _Cell(value_242)
                                            value_244 = capture4.get()
                                            value_245 = _storage._copy_1aae260824799b(value_244, True)
                                            value_246 = _Cell(value_245)
                                            value_247 = capture5.get()
                                            value_248 = _Cell(value_247)
                                            return value_234(value_236, value_238, value_240, value_243, value_246, value_248)
                                        return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_27533____4bfe2f2c00, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_27533____4bfe2f2c00), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                    value_249 = _roots.keep(value_234(value_223, value_225, value_227, value_229, value_231, value_233))
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_217, value_218, value_219, value_220, value_221, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    local_t2p_l3298_24bdbc7fc2_251 = value_251
                                    _roots.scopes[-1].append(local_t2p_l3298_24bdbc7fc2_251)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_253 = local_t2p_l3282_35d285cc9b_24
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = local_t2p_l3298_24bdbc7fc2_251
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_254, value_256)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_258 = local_t2p_l3298_24bdbc7fc2_251
                                value_259 = value_258
                            value_260 = _roots.keep(value_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_261 = local_t2p_l3280_fcac4ce013_16
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262)
                                _stmt_stack[-1].append(value_263)
                                local_t2p_l3299_adbb96c145_263 = value_263
                                _roots.scopes[-1].append(local_t2p_l3299_adbb96c145_263)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_265 = local_t2p_l3299_adbb96c145_263
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = "set"
                                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_267,))
                                _stmt_stack[-1].append(value_268)
                                value_269 = _Cell(value_268)
                                _stmt_stack[-1].append(value_269)
                                value_270 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_266, value_269)
                                _stmt_stack[-1].append(value_270)
                                local_t2p_l3300_7db9375bac_270 = value_270
                                _roots.scopes[-1].append(local_t2p_l3300_7db9375bac_270)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_272 = local_t2p_l3299_adbb96c145_263
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = local_t2p_l3300_7db9375bac_270
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_273, value_275)
                                _stmt_stack[-1].append(value_276)
                                local_t2p_l3301_3ebd075ef5_276 = value_276
                                _roots.scopes[-1].append(local_t2p_l3301_3ebd075ef5_276)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_278 = local_t2p_l3301_3ebd075ef5_276
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = local_t2p_l3299_adbb96c145_263
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = local_t2p_l3300_7db9375bac_270
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_284 = local_t2p_l3281_6ef702e8f3_20
                                    value_285 = _Cell(value_284)
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = _Cell(value_286)
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = local_t2p_l3282_35d285cc9b_24
                                    value_289 = _Cell(value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = _Cell(value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = _roots.keep(_Vector([value_287, value_291], 2))
                                    local_t2p_l3302_0fb35d07b8_292 = _roots.bind(_Cell(value_292))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_294 = _roots.keep(local_t2p_l3302_0fb35d07b8_292)
                                value_295 = value_294
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_279, value_281, value_283, value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = value_297
                    except (_Return, _Thrown) as _stmt_error:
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
                value_299 = local_t2p_l3282_35d285cc9b_24
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300)
                _stmt_stack[-1].append(value_301)
                _roots.operands[0].append(value_301)
                return value_301
            except (_Return, _Thrown) as _stmt_error:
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
                value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_302)
                return value_302
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_28410____0fb7af5087 = False
def fn_resource_0_mjs_t2p_call_28410____0fb7af5087(state, local_t2p_l3351_37a63b0dd7_0, local_t2p_l3352_6ac09cb387_1, local_t2p_l3353_2216a74225_2, local_t2p_l3354_ea9d3c9293_3):
    "Generated function: fn_resource_0_mjs_t2p_call_28410____0fb7af5087"
    global _linked_fn_resource_0_mjs_t2p_call_28410____0fb7af5087, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_28410____0fb7af5087:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_28410____0fb7af5087 = True
    with state._heap.frame(state, (local_t2p_l3351_37a63b0dd7_0, local_t2p_l3352_6ac09cb387_1, local_t2p_l3353_2216a74225_2, local_t2p_l3354_ea9d3c9293_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3354_ea9d3c9293_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3351_37a63b0dd7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3352_6ac09cb387_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3354_ea9d3c9293_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_28410____4d739b0b0b(state, value_6, value_8, value_10, value_15)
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

def fn_resource_0_mjs_t2p_fn_28608____c19748c5c6(state, local_t2p_l3355_5d9054c667_0, local_t2p_l3356_34d34071fc_1, local_t2p_l3357_685f156751_2, local_t2p_l3358_55690b623f_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_28608____c19748c5c6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l3358_55690b623f_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3355_5d9054c667_0, local_t2p_l3356_34d34071fc_1, local_t2p_l3357_685f156751_2, local_t2p_l3358_55690b623f_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_call_28608____51c693cf33 = False
def fn_resource_0_mjs_t2p_call_28608____51c693cf33(state, local_t2p_l3359_d84bfcad38_0, local_t2p_l3360_c1c6c3d2ea_1, local_t2p_l3361_8882c635ea_2, local_t2p_l3362_08d795fbff_3):
    "Generated function: fn_resource_0_mjs_t2p_call_28608____51c693cf33"
    global _linked_fn_resource_0_mjs_t2p_call_28608____51c693cf33, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_28608____51c693cf33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_28608____51c693cf33 = True
    with state._heap.frame(state, (local_t2p_l3359_d84bfcad38_0, local_t2p_l3360_c1c6c3d2ea_1, local_t2p_l3361_8882c635ea_2, local_t2p_l3362_08d795fbff_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3362_08d795fbff_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3359_d84bfcad38_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3360_c1c6c3d2ea_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3362_08d795fbff_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_resource_0_mjs_t2p_fn_28608____c19748c5c6(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_call_33018____7ae95f2132 = False
def fn_resource_0_mjs_t2p_call_33018____7ae95f2132(state, local_t2p_l3796_51a91ac0ee_0, local_t2p_l3797_23bbb3c59a_1, local_t2p_l3798_be457ca50d_2, local_t2p_l3799_11c504223d_3, local_t2p_l3800_3cfd08c112_4, local_t2p_l3801_67aa01617e_5, local_t2p_l3802_9a035e759e_6):
    "Generated function: fn_resource_0_mjs_t2p_call_33018____7ae95f2132"
    global _linked_fn_resource_0_mjs_t2p_call_33018____7ae95f2132, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_33018____7ae95f2132:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_33018____7ae95f2132 = True
    with state._heap.frame(state, (local_t2p_l3796_51a91ac0ee_0, local_t2p_l3797_23bbb3c59a_1, local_t2p_l3798_be457ca50d_2, local_t2p_l3799_11c504223d_3, local_t2p_l3800_3cfd08c112_4, local_t2p_l3801_67aa01617e_5, local_t2p_l3802_9a035e759e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3796_51a91ac0ee_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3797_23bbb3c59a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3798_be457ca50d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3802_9a035e759e_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3799_11c504223d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3800_3cfd08c112_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3801_67aa01617e_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3802_9a035e759e_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_33018____7b289191a6(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_call_34422____011fa50eb4 = False
def fn_resource_0_mjs_t2p_call_34422____011fa50eb4(state, local_t2p_l3911_20bfdce5d1_0, local_t2p_l3912_86faad46af_1, local_t2p_l3913_4074147eed_2, local_t2p_l3914_bae625b1bc_3, local_t2p_l3915_bdf819814d_4):
    "Generated function: fn_resource_0_mjs_t2p_call_34422____011fa50eb4"
    global _linked_fn_resource_0_mjs_t2p_call_34422____011fa50eb4, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_34422____011fa50eb4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_34422____011fa50eb4 = True
    with state._heap.frame(state, (local_t2p_l3911_20bfdce5d1_0, local_t2p_l3912_86faad46af_1, local_t2p_l3913_4074147eed_2, local_t2p_l3914_bae625b1bc_3, local_t2p_l3915_bdf819814d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3911_20bfdce5d1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3915_bdf819814d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3912_86faad46af_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3913_4074147eed_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3914_bae625b1bc_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3915_bdf819814d_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3915_bdf819814d_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3915_bdf819814d_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_34422____7905abf92a(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30)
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

_linked_fn_resource_0_mjs_t2p_fn_40722____e6faeba85f = False
def fn_resource_0_mjs_t2p_fn_40722____e6faeba85f(state, local_t2p_l4356_179738b0be_0, local_t2p_l4357_784cea7dc8_1, local_t2p_l4358_a47eb8db5c_2, local_t2p_l4359_5eb4276d7b_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_40722____e6faeba85f"
    global _linked_fn_resource_0_mjs_t2p_fn_40722____e6faeba85f, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_40722____e6faeba85f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_40722____e6faeba85f = True
    with state._heap.frame(state, (local_t2p_l4356_179738b0be_0, local_t2p_l4357_784cea7dc8_1, local_t2p_l4358_a47eb8db5c_2, local_t2p_l4359_5eb4276d7b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l4356_179738b0be_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l4360_217da523b2_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l4360_217da523b2_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l4360_217da523b2_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "getSnapshot"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l4361_0f7ae1c850_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l4361_0f7ae1c850_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l4360_217da523b2_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l4361_0f7ae1c850_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l4362_e11180e598_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l4362_e11180e598_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l4362_e11180e598_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l4360_217da523b2_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l4361_0f7ae1c850_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l4363_77fc7a9483_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l4363_77fc7a9483_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = value_33
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_40450____062d39b304 = False
def fn_resource_0_mjs_t2p_call_40450____062d39b304(state, local_t2p_l4399_5040843cd2_0, local_t2p_l4400_f45c5dbc9a_1, local_t2p_l4401_57c725273b_2, local_t2p_l4402_077efa9bba_3, local_t2p_l4403_74a76124b8_4, local_t2p_l4404_ab29c744fa_5, local_t2p_l4405_75c0f6c74e_6, local_t2p_l4406_26619f6434_7, local_t2p_l4407_579d757210_8, local_t2p_l4408_d220908eca_9):
    "Generated function: fn_resource_0_mjs_t2p_call_40450____062d39b304"
    global _linked_fn_resource_0_mjs_t2p_call_40450____062d39b304, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_40450____062d39b304:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_40450____062d39b304 = True
    with state._heap.frame(state, (local_t2p_l4399_5040843cd2_0, local_t2p_l4400_f45c5dbc9a_1, local_t2p_l4401_57c725273b_2, local_t2p_l4402_077efa9bba_3, local_t2p_l4403_74a76124b8_4, local_t2p_l4404_ab29c744fa_5, local_t2p_l4405_75c0f6c74e_6, local_t2p_l4406_26619f6434_7, local_t2p_l4407_579d757210_8, local_t2p_l4408_d220908eca_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l4399_5040843cd2_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4400_f45c5dbc9a_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4401_57c725273b_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4402_077efa9bba_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4403_74a76124b8_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4404_ab29c744fa_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4408_d220908eca_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4405_75c0f6c74e_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4406_26619f6434_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4407_579d757210_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4408_d220908eca_9.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_40450____c595089d59(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_35)
                _stmt_stack[-1].append(value_36)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_42290____79d80d33c1 = False
def fn_resource_0_mjs_t2p_call_42290____79d80d33c1(state, local_t2p_l4564_fbad4fa3b9_0, local_t2p_l4565_ca4eaa76d3_1, local_t2p_l4566_6316bee2df_2, local_t2p_l4567_ba0ff0446c_3, local_t2p_l4568_7391e9cef0_4, local_t2p_l4569_a9b56d4d59_5, local_t2p_l4570_d5d98b2e2f_6, local_t2p_l4571_9dff60c1c3_7, local_t2p_l4572_7b752aff0a_8, local_t2p_l4573_e8eed5d047_9, local_t2p_l4574_1c62f61de2_10):
    "Generated function: fn_resource_0_mjs_t2p_call_42290____79d80d33c1"
    global _linked_fn_resource_0_mjs_t2p_call_42290____79d80d33c1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_42290____79d80d33c1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_42290____79d80d33c1 = True
    with state._heap.frame(state, (local_t2p_l4564_fbad4fa3b9_0, local_t2p_l4565_ca4eaa76d3_1, local_t2p_l4566_6316bee2df_2, local_t2p_l4567_ba0ff0446c_3, local_t2p_l4568_7391e9cef0_4, local_t2p_l4569_a9b56d4d59_5, local_t2p_l4570_d5d98b2e2f_6, local_t2p_l4571_9dff60c1c3_7, local_t2p_l4572_7b752aff0a_8, local_t2p_l4573_e8eed5d047_9, local_t2p_l4574_1c62f61de2_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l4564_fbad4fa3b9_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4565_ca4eaa76d3_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4566_6316bee2df_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4567_ba0ff0446c_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4568_7391e9cef0_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4569_a9b56d4d59_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4570_d5d98b2e2f_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4574_1c62f61de2_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4571_9dff60c1c3_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4572_7b752aff0a_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_42290____868e8561be(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31)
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

_linked_fn_resource_0_mjs_t2p_fn_52175____9769248e7b = False
def fn_resource_0_mjs_t2p_fn_52175____9769248e7b(state, local_t2p_l5342_f2ef910e83_0, local_t2p_l5343_cb69975c3c_1, local_t2p_l5344_f4246a6df0_2, local_t2p_l5345_dfe133b351_3, local_t2p_l5346_eff1dfa518_4, local_t2p_l5347_dd817ad968_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_52175____9769248e7b"
    global _linked_fn_resource_0_mjs_t2p_fn_52175____9769248e7b, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_52175____9769248e7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_52175____9769248e7b = True
    with state._heap.frame(state, (local_t2p_l5342_f2ef910e83_0, local_t2p_l5343_cb69975c3c_1, local_t2p_l5344_f4246a6df0_2, local_t2p_l5345_dfe133b351_3, local_t2p_l5346_eff1dfa518_4, local_t2p_l5347_dd817ad968_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l5343_cb69975c3c_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l5348_7156c1bea7_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l5348_7156c1bea7_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l5348_7156c1bea7_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "subscribeFactory"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l5349_83377689f0_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l5349_83377689f0_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5348_7156c1bea7_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l5349_83377689f0_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l5350_4a07e22c8c_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l5350_4a07e22c8c_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l5350_4a07e22c8c_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l5348_7156c1bea7_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l5349_83377689f0_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l5342_f2ef910e83_0.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l5347_dd817ad968_5.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l5351_a676dfa5e4_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l5351_a676dfa5e4_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_52222____ea24bfbbad = False
def fn_resource_0_mjs_t2p_fn_52222____ea24bfbbad(state, local_t2p_l5358_869f1b07d6_0, local_t2p_l5359_4e81b7e6ae_1, local_t2p_l5360_c6fa0303af_2, local_t2p_l5361_a9dfc09665_3, local_t2p_l5362_04d49c2f7f_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_52222____ea24bfbbad"
    global _linked_fn_resource_0_mjs_t2p_fn_52222____ea24bfbbad, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_52222____ea24bfbbad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_52222____ea24bfbbad = True
    with state._heap.frame(state, (local_t2p_l5358_869f1b07d6_0, local_t2p_l5359_4e81b7e6ae_1, local_t2p_l5360_c6fa0303af_2, local_t2p_l5361_a9dfc09665_3, local_t2p_l5362_04d49c2f7f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l5359_4e81b7e6ae_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l5363_802d5c9629_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l5363_802d5c9629_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l5363_802d5c9629_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "getFactoryVersion"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l5364_da830f4043_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l5364_da830f4043_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l5363_802d5c9629_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l5364_da830f4043_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l5365_0a5b38e574_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l5365_0a5b38e574_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l5365_0a5b38e574_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l5363_802d5c9629_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5364_da830f4043_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l5358_869f1b07d6_0.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l5366_c4aabee191_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l5366_c4aabee191_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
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

_linked_fn_resource_0_mjs_t2p_fn_56470____eb4f874edc = False
def fn_resource_0_mjs_t2p_fn_56470____eb4f874edc(state, local_t2p_l5885_6b00ad584b_0, local_t2p_l5886_84654ab800_1, local_t2p_l5887_03a9f76394_2, local_t2p_l5888_af8015def9_3, local_t2p_l5889_32e5aa0c16_4, local_t2p_l5890_4488ead2d2_5, local_t2p_l5891_ba80340dc6_6, local_t2p_l5892_3056281db6_7, local_t2p_l5893_f80ed0bb0b_8, local_t2p_l5894_38fc37a2e6_9, local_t2p_l5895_ff2b9860dd_10, local_t2p_l5896_eb1c1e77bd_11):
    "Generated function: fn_resource_0_mjs_t2p_fn_56470____eb4f874edc"
    global _linked_fn_resource_0_mjs_t2p_fn_56470____eb4f874edc, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a75de213592d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_56470____eb4f874edc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_56470____eb4f874edc = True
    with state._heap.frame(state, (local_t2p_l5885_6b00ad584b_0, local_t2p_l5886_84654ab800_1, local_t2p_l5887_03a9f76394_2, local_t2p_l5888_af8015def9_3, local_t2p_l5889_32e5aa0c16_4, local_t2p_l5890_4488ead2d2_5, local_t2p_l5891_ba80340dc6_6, local_t2p_l5892_3056281db6_7, local_t2p_l5893_f80ed0bb0b_8, local_t2p_l5894_38fc37a2e6_9, local_t2p_l5895_ff2b9860dd_10, local_t2p_l5896_eb1c1e77bd_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("Anchor")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l5897_3bfe9d5c78_15 = value_15
                _roots.scopes[-1].append(local_t2p_l5897_3bfe9d5c78_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l5897_3bfe9d5c78_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5895_ff2b9860dd_10.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("inline")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_23)
                if value_24:
                    value_26 = "span"
                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                    _stmt_stack[-1].append(value_27)
                    value_25 = value_27
                else:
                    value_28 = "div"
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                    _stmt_stack[-1].append(value_29)
                    value_25 = value_29
                value_30 = _Cell(value_25)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_32 = local_t2p_l5896_eb1c1e77bd_11.get()
                        local_t2p_l5898_2ccffa6fc6_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l5898_2ccffa6fc6_32)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l5898_2ccffa6fc6_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "reduceRight"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l5899_0412408fc4_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l5899_0412408fc4_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l5898_2ccffa6fc6_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l5899_0412408fc4_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l5900_d6143dad24_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l5900_d6143dad24_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l5900_d6143dad24_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l5898_2ccffa6fc6_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l5899_0412408fc4_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = _Cell("")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(3.0)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("(renderInner,entry,index)=>{const Layer=hocLayer(host,slotKey,spec,entry,renderInner);return(owner,children)=>{const body=(0,react_jsx_runtime.jsx)(Layer,{owner,children});return index===0?body:(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":entry.module??``,\"data-slot-children\":slotKey,style:ANCHOR_STYLE,children:body})}}")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(True)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l5885_6b00ad584b_0.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l5887_03a9f76394_2.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l5893_f80ed0bb0b_8.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l5894_38fc37a2e6_9.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l5895_ff2b9860dd_10.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l5897_3bfe9d5c78_15
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l5888_af8015def9_3.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            def value_72(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                def invoke(argument7, argument8, argument9, argument10):
                                    return unit_a75de213592d.fn_resource_0_mjs_t2p_call_56586____86006dd2f3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                                def clone():
                                    value_73 = capture0.get()
                                    value_74 = _Cell(value_73)
                                    value_75 = capture1.get()
                                    value_76 = _Cell(value_75)
                                    value_77 = capture2.get()
                                    value_78 = _storage._copy_1aae260824799b(value_77, True)
                                    value_79 = _Cell(value_78)
                                    value_80 = capture3.get()
                                    value_81 = _storage._copy_1aae260824799b(value_80, True)
                                    value_82 = _Cell(value_81)
                                    value_83 = capture4.get()
                                    value_84 = _storage._copy_1aae260824799b(value_83, True)
                                    value_85 = _Cell(value_84)
                                    value_86 = capture5.get()
                                    value_87 = _Cell(value_86)
                                    value_88 = capture6.get()
                                    value_89 = _Cell(value_88)
                                    return value_72(value_74, value_76, value_79, value_82, value_85, value_87, value_89)
                                return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_56586____86006dd2f3, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_56586____86006dd2f3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                            value_90 = _roots.keep(value_72(value_59, value_61, value_63, value_65, value_67, value_69, value_71))
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_53, value_54, value_55, value_56, value_57, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l5886_84654ab800_1.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _roots.keep(_Vector([value_93, value_97], 2))
                            local_t2p_l5901_32269b25e1_98 = _roots.bind(_Cell(value_98))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_100 = _roots.keep(local_t2p_l5901_32269b25e1_98)
                        value_101 = value_100
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_48, value_50, value_52, value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = value_103
                _roots.operands[0].append(value_104)
                return value_104
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_105)
                return value_105
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_61411____7d4e137fe7 = False
def fn_resource_0_mjs_t2p_fn_61411____7d4e137fe7(state, local_t2p_l6238_639404409c_0, local_t2p_l6239_325ec038f4_1, local_t2p_l6240_f95bc8cd60_2, local_t2p_l6241_93a3db1c0e_3, local_t2p_l6242_0f3e9f2cd1_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_61411____7d4e137fe7"
    global _linked_fn_resource_0_mjs_t2p_fn_61411____7d4e137fe7, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_61411____7d4e137fe7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_61411____7d4e137fe7 = True
    with state._heap.frame(state, (local_t2p_l6238_639404409c_0, local_t2p_l6239_325ec038f4_1, local_t2p_l6240_f95bc8cd60_2, local_t2p_l6241_93a3db1c0e_3, local_t2p_l6242_0f3e9f2cd1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6242_0f3e9f2cd1_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("id")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6238_639404409c_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("only")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_10, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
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

_linked_fn_resource_0_mjs_t2p_fn_76400____8a503d8f24 = False
def fn_resource_0_mjs_t2p_fn_76400____8a503d8f24(state, local_t2p_l6866_a640483569_0, local_t2p_l6867_b71aa2c55e_1, local_t2p_l6868_bd134ac26d_2, local_t2p_l6869_9fa1138ca1_3, local_t2p_l6870_a6bfa773f8_4, local_t2p_l6871_30e6b50404_5, local_t2p_l6872_ef08b3e76a_6, local_t2p_l6873_faea520b1a_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_76400____8a503d8f24"
    global _linked_fn_resource_0_mjs_t2p_fn_76400____8a503d8f24, unit_4c2ce7d21b60, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_76400____8a503d8f24:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_76400____8a503d8f24 = True
    with state._heap.frame(state, (local_t2p_l6866_a640483569_0, local_t2p_l6867_b71aa2c55e_1, local_t2p_l6868_bd134ac26d_2, local_t2p_l6869_9fa1138ca1_3, local_t2p_l6870_a6bfa773f8_4, local_t2p_l6871_30e6b50404_5, local_t2p_l6872_ef08b3e76a_6, local_t2p_l6873_faea520b1a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = 0.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_9,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l6866_a640483569_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell("useLayoutEffect")
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(0.0)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("()=>{if(!handler)return;const listen=event=>{handler(event)};doc.addEventListener(`keydown`,listen,capture);return()=>{doc.removeEventListener(`keydown`,listen,capture)}}")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(True)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l6871_30e6b50404_5.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l6872_ef08b3e76a_6.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l6873_faea520b1a_7.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        def value_32(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_76467____f15ef32222(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_33 = capture0.get()
                                value_34 = _storage._copy_1aae260824799b(value_33, True)
                                value_35 = _Cell(value_34)
                                value_36 = capture1.get()
                                value_37 = _storage._copy_1aae260824799b(value_36, True)
                                value_38 = _Cell(value_37)
                                value_39 = capture2.get()
                                value_40 = _storage._copy_1aae260824799b(value_39, True)
                                value_41 = _Cell(value_40)
                                return value_32(value_35, value_38, value_41)
                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_76467____f15ef32222, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_76467____f15ef32222), (state, capture0, capture1, capture2,))
                        value_42 = _roots.keep(value_32(value_27, value_29, value_31))
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_21, value_22, value_23, value_24, value_25, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = local_t2p_l6873_faea520b1a_7.get()
                                value_47 = _Cell(value_46)
                                value_48 = local_t2p_l6871_30e6b50404_5.get()
                                value_49 = _Cell(value_48)
                                value_50 = local_t2p_l6872_ef08b3e76a_6.get()
                                value_51 = _Cell(value_50)
                                value_52 = _Vector([value_47, value_49, value_51], 3)
                                local_t2p_l6874_093cd58b12_52 = _roots.bind(_Cell(value_52))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_54 = _roots.keep(local_t2p_l6874_093cd58b12_52)
                            value_55 = value_54
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _roots.keep(_Vector([value_45, value_58], 2))
                        local_t2p_l6875_56b59789bc_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l6875_56b59789bc_59)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(False)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_18, value_20, value_63, value_64, value_65)
                _stmt_stack[-1].append(value_66)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_76661____10cb23db5b = False
def fn_resource_0_mjs_t2p_fn_76661____10cb23db5b(state, local_t2p_l7007_37ec985d66_0, local_t2p_l7008_3bd97c5991_1, local_t2p_l7009_78c9aeb9cc_2, local_t2p_l7010_0be1c7b1fe_3, local_t2p_l7011_d14cc40046_4, local_t2p_l7012_c2e11f42b1_5, local_t2p_l7013_42177df12b_6, local_t2p_l7014_0ddd8e5a9e_7, local_t2p_l7015_fb205841fa_8):
    "Generated function: fn_resource_0_mjs_t2p_fn_76661____10cb23db5b"
    global _linked_fn_resource_0_mjs_t2p_fn_76661____10cb23db5b, unit_6f581fc356f0, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_76661____10cb23db5b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_76661____10cb23db5b = True
    with state._heap.frame(state, (local_t2p_l7007_37ec985d66_0, local_t2p_l7008_3bd97c5991_1, local_t2p_l7009_78c9aeb9cc_2, local_t2p_l7010_0be1c7b1fe_3, local_t2p_l7011_d14cc40046_4, local_t2p_l7012_c2e11f42b1_5, local_t2p_l7013_42177df12b_6, local_t2p_l7014_0ddd8e5a9e_7, local_t2p_l7015_fb205841fa_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("DocumentPortal")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("function DocumentPortal({children,onKeyDown,onKeyDownCapture}){const[layer]=(0,react.useState)(()=>{const wrapper=doc.createElement(`div`);wrapper.setAttribute(`data-document-portal`,``);wrapper.style.display=`contents`;return wrapper});useKeyDown(doc,onKeyDownCapture,true);useKeyDown(doc,onKeyDown,false);const anchor=source=>{if(source===null)return;const owner=source.closest(`[data-plugin]`)?.getAttribute(`data-plugin`)??null;if(owner===null)layer.removeAttribute(`data-plugin`);else layer.setAttribute(`data-plugin`,owner);if(!layer.isConnected)doc.body.append(layer)};(0,react.useLayoutEffect)(()=>{if(!layer.isConnected)doc.body.append(layer);return()=>{layer.remove()}},[layer]);return(0,react_jsx_runtime.jsxs)(react_jsx_runtime.Fragment,{children:[(0,react_jsx_runtime.jsx)(`template`,{ref:anchor}),(0,react_dom.createPortal)(children,layer)]})}")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7007_37ec985d66_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7008_3bd97c5991_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7009_78c9aeb9cc_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7010_0be1c7b1fe_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l7015_fb205841fa_8.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_76703____d1f68dc335(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture3.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture4.get()
                        value_35 = _storage._copy_1aae260824799b(value_34, True)
                        value_36 = _Cell(value_35)
                        return value_25(value_27, value_29, value_31, value_33, value_36)
                    return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_76703____d1f68dc335, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_76703____d1f68dc335), (state, capture0, capture1, capture2, capture3, capture4,))
                value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_10, value_11, value_12, value_13, value_14, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_77600____caa7b6684e = False
def fn_resource_0_mjs_t2p_fn_77600____caa7b6684e(state, local_t2p_l7038_8faf7e179e_0, local_t2p_l7039_1e2598332d_1, local_t2p_l7040_2a06050d6a_2, local_t2p_l7041_5392dbb209_3, local_t2p_l7042_2ea273042c_4, local_t2p_l7043_cacfdb2bf4_5, local_t2p_l7044_e791bc36b0_6, local_t2p_l7045_a9f98369d0_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_77600____caa7b6684e"
    global _linked_fn_resource_0_mjs_t2p_fn_77600____caa7b6684e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_77600____caa7b6684e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_77600____caa7b6684e = True
    with state._heap.frame(state, (local_t2p_l7038_8faf7e179e_0, local_t2p_l7039_1e2598332d_1, local_t2p_l7040_2a06050d6a_2, local_t2p_l7041_5392dbb209_3, local_t2p_l7042_2ea273042c_4, local_t2p_l7043_cacfdb2bf4_5, local_t2p_l7044_e791bc36b0_6, local_t2p_l7045_a9f98369d0_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("useSelection")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l7046_4b139a2684_11 = value_11
                _roots.scopes[-1].append(local_t2p_l7046_4b139a2684_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l7046_4b139a2684_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7038_8faf7e179e_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l7040_2a06050d6a_2.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l7045_a9f98369d0_7.get()
                                value_28 = _Cell(value_27)
                                value_29 = _Vector([value_28], 1)
                                local_t2p_l7047_8ba71cdec0_29 = _roots.bind(_Cell(value_29))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = _roots.keep(local_t2p_l7047_8ba71cdec0_29)
                            value_32 = value_31
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("documentViewport")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_24, value_26, value_33, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _roots.keep(_Vector([value_37], 1))
                        local_t2p_l7048_9bab9c9c06_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l7048_9bab9c9c06_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("bindSnapshotSelector")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_18, value_20, value_42, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = _Cell("useDocumentViewport")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(0.0)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("function useDocumentViewport(){return useSelection(wholeViewport)}")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(True)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7039_1e2598332d_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7046_4b139a2684_11
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_77707____d0f6ba75b4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture1.get()
                        value_61 = _Cell(value_60)
                        return value_57(value_59, value_61)
                    return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_77707____d0f6ba75b4, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_77707____d0f6ba75b4), (state, capture0, capture1,))
                value_62 = _roots.keep(value_57(value_54, value_56))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_48, value_49, value_50, value_51, value_52, value_63)
                _stmt_stack[-1].append(value_64)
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
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_resource_0_mjs_t2p_generator_86947_87048_40b5c74b83 = False
def fn_resource_0_mjs_t2p_generator_86947_87048_40b5c74b83(state, local_t2p_l7351_f1dc5ec59a_0, local_t2p_l7352_1ea92d1b6e_1, local_t2p_l7353_28030c9d8f_2) -> None:
    "Generated function: fn_resource_0_mjs_t2p_generator_86947_87048_40b5c74b83"
    global _linked_fn_resource_0_mjs_t2p_generator_86947_87048_40b5c74b83, unit_2a4ff9200202, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_generator_86947_87048_40b5c74b83:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_generator_86947_87048_40b5c74b83 = True
    with state._heap.frame(state, (local_t2p_l7351_f1dc5ec59a_0, local_t2p_l7352_1ea92d1b6e_1, local_t2p_l7353_28030c9d8f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7353_28030c9d8f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l7351_f1dc5ec59a_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("reflect")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l7354_78ef34dc36_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l7354_78ef34dc36_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l7354_78ef34dc36_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "provide"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l7355_89a8c4a175_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l7355_89a8c4a175_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l7354_78ef34dc36_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l7355_89a8c4a175_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l7356_ed98d36cca_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l7356_ed98d36cca_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l7356_ed98d36cca_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l7354_78ef34dc36_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l7355_89a8c4a175_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = "uiRenderer"
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l7352_1ea92d1b6e_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_32, value_36], 2))
                            local_t2p_l7357_7b1d235be0_37 = _roots.bind(_Cell(value_37))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l7357_7b1d235be0_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l7353_28030c9d8f_2.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l7351_f1dc5ec59a_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l7352_1ea92d1b6e_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0, capture1):
                    def invoke(argument2):
                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _storage._copy_1aae260824799b(value_53, True)
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _Cell(value_56)
                        return value_52(value_55, value_57)
                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959), (state, capture0, capture1,))
                value_58 = _roots.keep(value_52(value_49, value_51))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_47, value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_86829____7d570a4fa6 = False
def fn_resource_0_mjs_t2p_fn_86829____7d570a4fa6(state, local_t2p_l7398_b7680638ab_0, local_t2p_l7399_965f31cfbd_1, local_t2p_l7400_c6768c8373_2, local_t2p_l7401_7c97012bd0_3, local_t2p_l7402_8450816f43_4, local_t2p_l7403_426360319a_5, local_t2p_l7404_8fa8ff60a3_6, local_t2p_l7405_2115e33271_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_86829____7d570a4fa6"
    global _linked_fn_resource_0_mjs_t2p_fn_86829____7d570a4fa6, unit_4d89f1d7a209, unit_73e301235121, unit_9c1b629d12e9, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_86829____7d570a4fa6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_86829____7d570a4fa6 = True
    with state._heap.frame(state, (local_t2p_l7398_b7680638ab_0, local_t2p_l7399_965f31cfbd_1, local_t2p_l7400_c6768c8373_2, local_t2p_l7401_7c97012bd0_3, local_t2p_l7402_8450816f43_4, local_t2p_l7403_426360319a_5, local_t2p_l7404_8fa8ff60a3_6, local_t2p_l7405_2115e33271_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("renderer")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l7406_f65323acc5_11 = value_11
                _roots.scopes[-1].append(local_t2p_l7406_f65323acc5_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_13 = local_t2p_l7399_965f31cfbd_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = local_t2p_l7405_2115e33271_7.get()
                                value_18 = _Cell(value_17)
                                value_19 = _Vector([value_18], 1)
                                local_t2p_l7407_c885d74ebf_19 = _roots.bind(_Cell(value_19))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = _roots.keep(local_t2p_l7407_c885d74ebf_19)
                            value_22 = value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_16, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l7408_6e0e2ceb1a_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l7408_6e0e2ceb1a_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l7408_6e0e2ceb1a_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "install"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l7409_d63063a93f_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l7409_d63063a93f_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l7408_6e0e2ceb1a_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l7409_d63063a93f_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l7410_ba7263a87d_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l7410_ba7263a87d_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l7410_ba7263a87d_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l7408_6e0e2ceb1a_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l7409_d63063a93f_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l7398_b7680638ab_0.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            with _roots.heap.scope_context:
                                try:
                                    value_51 = _Vector([], 0)
                                    local_t2p_l7411_2298fea973_51 = _roots.bind(_Cell(value_51))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = _roots.keep(local_t2p_l7411_2298fea973_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("createSlotRenderer")
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(True)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_48, value_50, value_55, value_56, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_59], 1))
                            local_t2p_l7412_ddaf004fae_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l7412_ddaf004fae_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_40, value_42, value_44, value_64)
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
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l7406_f65323acc5_11
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l7400_c6768c8373_2.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    try:
                        value_73 = local_t2p_l7405_2115e33271_7.get()
                        value_74 = _Cell(value_73)
                        value_75 = _Vector([value_74], 1)
                        local_t2p_l7413_1e875cf539_75 = _roots.bind(_Cell(value_75))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = _roots.keep(local_t2p_l7413_1e875cf539_75)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_72, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_83 = local_t2p_l7405_2115e33271_7.get()
                        local_t2p_l7414_7590c5a8cb_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l7414_7590c5a8cb_83)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l7414_7590c5a8cb_83
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = "effect"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_87,))
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_86, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l7415_630ac058fd_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l7415_630ac058fd_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l7414_7590c5a8cb_83
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l7415_630ac058fd_90
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_93, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l7416_bf08c81af1_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l7416_bf08c81af1_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = local_t2p_l7416_bf08c81af1_96
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l7414_7590c5a8cb_83
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l7415_630ac058fd_90
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_104 = _Cell("")
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell("function*(){yield ctx.effect(()=>()=>{renderer.dispose()},`ui-renderer: application lifetime`);yield ctx.reflect.provide(`uiRenderer`,renderer)}")
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l7405_2115e33271_7.get()
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l7406_f65323acc5_11
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            def value_110(capture0, capture1):
                                def invoke(argument2, argument3, argument4):
                                    return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_111 = capture0.get()
                                    value_112 = _storage._copy_1aae260824799b(value_111, True)
                                    value_113 = _Cell(value_112)
                                    value_114 = capture1.get()
                                    value_115 = _Cell(value_114)
                                    return value_110(value_113, value_115)
                                return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_generator_86947____19fc7e9efc), (state, capture0, capture1,))
                            value_116 = _roots.keep(value_110(value_107, value_109))
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, value_104, value_105, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = "ui-renderer: service lifetime"
                            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_120,))
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _roots.keep(_Vector([value_119, value_122], 2))
                            local_t2p_l7417_8692db9f5a_123 = _roots.bind(_Cell(value_123))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_125 = _roots.keep(local_t2p_l7417_8692db9f5a_123)
                        value_126 = value_125
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_99, value_101, value_103, value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = value_128
            except (_Return, _Thrown) as _stmt_error:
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
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_resource_0_mjs_t2p_call_22095____f883d871d3 = False
def fn_resource_0_mjs_t2p_call_22095____f883d871d3(state, local_t2p_l7484_6262309dc8_0, local_t2p_l7485_1d524380dc_1, local_t2p_l7486_7cacc96e7c_2, local_t2p_l7487_08335759fa_3, local_t2p_l7488_e9b42ede44_4, local_t2p_l7489_204b7a9b5d_5, local_t2p_l7490_98939331e7_6, local_t2p_l7491_aef85b8347_7, local_t2p_l7492_fd076d68ba_8):
    "Generated function: fn_resource_0_mjs_t2p_call_22095____f883d871d3"
    global _linked_fn_resource_0_mjs_t2p_call_22095____f883d871d3, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_22095____f883d871d3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_22095____f883d871d3 = True
    with state._heap.frame(state, (local_t2p_l7484_6262309dc8_0, local_t2p_l7485_1d524380dc_1, local_t2p_l7486_7cacc96e7c_2, local_t2p_l7487_08335759fa_3, local_t2p_l7488_e9b42ede44_4, local_t2p_l7489_204b7a9b5d_5, local_t2p_l7490_98939331e7_6, local_t2p_l7491_aef85b8347_7, local_t2p_l7492_fd076d68ba_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l7484_6262309dc8_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7485_1d524380dc_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7486_7cacc96e7c_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7487_08335759fa_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7488_e9b42ede44_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l7492_fd076d68ba_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7489_204b7a9b5d_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l7490_98939331e7_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7491_aef85b8347_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_22095____9cfb209dc8(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27)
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

_linked_fn_resource_0_mjs_t2p_call_22433____e18038347e = False
def fn_resource_0_mjs_t2p_call_22433____e18038347e(state, local_t2p_l7577_db910aac44_0, local_t2p_l7578_7c84885180_1, local_t2p_l7579_25f84de3d1_2, local_t2p_l7580_e035e47dc0_3, local_t2p_l7581_24511bdbaf_4):
    "Generated function: fn_resource_0_mjs_t2p_call_22433____e18038347e"
    global _linked_fn_resource_0_mjs_t2p_call_22433____e18038347e, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_22433____e18038347e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_22433____e18038347e = True
    with state._heap.frame(state, (local_t2p_l7577_db910aac44_0, local_t2p_l7578_7c84885180_1, local_t2p_l7579_25f84de3d1_2, local_t2p_l7580_e035e47dc0_3, local_t2p_l7581_24511bdbaf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7577_db910aac44_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7581_24511bdbaf_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7578_7c84885180_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7579_25f84de3d1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7580_e035e47dc0_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7581_24511bdbaf_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_22433____5cab63358c(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_resource_0_mjs_t2p_call_22619____f63a8a5336 = False
def fn_resource_0_mjs_t2p_call_22619____f63a8a5336(state, local_t2p_l7589_b2bb76b78c_0, local_t2p_l7590_3e4371ed4f_1, local_t2p_l7591_dc5a841d11_2, local_t2p_l7592_597fa00259_3):
    "Generated function: fn_resource_0_mjs_t2p_call_22619____f63a8a5336"
    global _linked_fn_resource_0_mjs_t2p_call_22619____f63a8a5336, unit_2a4ff9200202, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_22619____f63a8a5336:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_22619____f63a8a5336 = True
    with state._heap.frame(state, (local_t2p_l7589_b2bb76b78c_0, local_t2p_l7590_3e4371ed4f_1, local_t2p_l7591_dc5a841d11_2, local_t2p_l7592_597fa00259_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7592_597fa00259_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7589_b2bb76b78c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7590_3e4371ed4f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7591_dc5a841d11_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7592_597fa00259_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7592_597fa00259_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_22619____9670715bed(state, value_6, value_8, value_10, value_12, value_17, value_22)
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

_linked_fn_resource_0_mjs_t2p_fn_23004____937db3f9a7 = False
def fn_resource_0_mjs_t2p_fn_23004____937db3f9a7(state, local_t2p_l7619_dcf1aa620a_0, local_t2p_l7620_30387fcadc_1, local_t2p_l7621_15c0a8f770_2, local_t2p_l7622_93345c5db6_3, local_t2p_l7623_5cea46b4db_4, local_t2p_l7624_188405bfa2_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_23004____937db3f9a7"
    global _linked_fn_resource_0_mjs_t2p_fn_23004____937db3f9a7, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_23004____937db3f9a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_23004____937db3f9a7 = True
    with state._heap.frame(state, (local_t2p_l7619_dcf1aa620a_0, local_t2p_l7620_30387fcadc_1, local_t2p_l7621_15c0a8f770_2, local_t2p_l7622_93345c5db6_3, local_t2p_l7623_5cea46b4db_4, local_t2p_l7624_188405bfa2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l7624_188405bfa2_5.get()
                        local_t2p_l7625_3e7bdcfa9f_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l7625_3e7bdcfa9f_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "exports"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        local_t2p_l7626_b28a2a82d6_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l7626_b28a2a82d6_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l7619_dcf1aa620a_0.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            with _roots.heap.scope_context:
                                try:
                                    value_18 = _Vector([], 0)
                                    local_t2p_l7627_01f967a6b5_18 = _roots.bind(_Cell(value_18))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_20 = _roots.keep(local_t2p_l7627_01f967a6b5_18)
                                value_21 = value_20
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("require_use_sync_external_store_shim_production")
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_15, value_17, value_22, value_23, value_24)
                            _stmt_stack[-1].append(value_25)
                            local_t2p_l7628_1c9d53eba8_25 = value_25
                            _roots.scopes[-1].append(local_t2p_l7628_1c9d53eba8_25)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l7625_3e7bdcfa9f_7
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l7626_b28a2a82d6_10
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l7628_1c9d53eba8_25
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_28, value_30, value_32, value_33)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = local_t2p_l7628_1c9d53eba8_25
                        value_36 = value_35
                    value_37 = _roots.keep(value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_65068____c68762ae74 = False
def fn_resource_0_mjs_t2p_fn_65068____c68762ae74(state, local_t2p_l8213_7c797134c0_0, local_t2p_l8214_bc872c151e_1, local_t2p_l8215_8f35a568b1_2, local_t2p_l8216_c308b55845_3, local_t2p_l8217_0d6e487bc5_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_65068____c68762ae74"
    global _linked_fn_resource_0_mjs_t2p_fn_65068____c68762ae74, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_65068____c68762ae74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_65068____c68762ae74 = True
    with state._heap.frame(state, (local_t2p_l8213_7c797134c0_0, local_t2p_l8214_bc872c151e_1, local_t2p_l8215_8f35a568b1_2, local_t2p_l8216_c308b55845_3, local_t2p_l8217_0d6e487bc5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8214_bc872c151e_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("_rootBinding")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_66149____74b6fd6850 = False
def fn_resource_0_mjs_t2p_fn_66149____74b6fd6850(state, local_t2p_l8334_f317212472_0, local_t2p_l8335_1966417e4e_1, local_t2p_l8336_59c0c9c4c9_2, local_t2p_l8337_23e0a4a90e_3, local_t2p_l8338_c47464cb9a_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_66149____74b6fd6850"
    global _linked_fn_resource_0_mjs_t2p_fn_66149____74b6fd6850, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_66149____74b6fd6850:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_66149____74b6fd6850 = True
    with state._heap.frame(state, (local_t2p_l8334_f317212472_0, local_t2p_l8335_1966417e4e_1, local_t2p_l8336_59c0c9c4c9_2, local_t2p_l8337_23e0a4a90e_3, local_t2p_l8338_c47464cb9a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8335_1966417e4e_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l8339_21f571f301_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l8339_21f571f301_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("disposeEffect")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_9, value_11, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_65805____45c65f2ee0 = False
def fn_resource_0_mjs_t2p_fn_65805____45c65f2ee0(state, local_t2p_l8346_36d661d20a_0, local_t2p_l8347_13b3d0f96c_1, local_t2p_l8348_21d0c130d0_2, local_t2p_l8349_5ed7097a55_3, local_t2p_l8350_a0bfd075c0_4, local_t2p_l8351_5a5bd8be31_5, local_t2p_l8352_a651aca646_6, local_t2p_l8353_2a7f1d2a30_7, local_t2p_l8354_08cf25d922_8, local_t2p_l8355_fd8e825ef7_9, local_t2p_l8356_a3909a00e3_10):
    "Generated function: fn_resource_0_mjs_t2p_fn_65805____45c65f2ee0"
    global _linked_fn_resource_0_mjs_t2p_fn_65805____45c65f2ee0, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_65805____45c65f2ee0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_65805____45c65f2ee0 = True
    with state._heap.frame(state, (local_t2p_l8346_36d661d20a_0, local_t2p_l8347_13b3d0f96c_1, local_t2p_l8348_21d0c130d0_2, local_t2p_l8349_5ed7097a55_3, local_t2p_l8350_a0bfd075c0_4, local_t2p_l8351_5a5bd8be31_5, local_t2p_l8352_a651aca646_6, local_t2p_l8353_2a7f1d2a30_7, local_t2p_l8354_08cf25d922_8, local_t2p_l8355_fd8e825ef7_9, local_t2p_l8356_a3909a00e3_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("spec")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l8357_4974fa05fb_14 = value_14
                _roots.scopes[-1].append(local_t2p_l8357_4974fa05fb_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("epoch")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l8358_05cc65efe3_18 = value_18
                _roots.scopes[-1].append(local_t2p_l8358_05cc65efe3_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("dispose")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l8359_739e637201_22 = value_22
                _roots.scopes[-1].append(local_t2p_l8359_739e637201_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("disposeEffect")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l8360_2384f4814a_26 = value_26
                _roots.scopes[-1].append(local_t2p_l8360_2384f4814a_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l8353_2a7f1d2a30_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_31)
                if value_32:
                    try:
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_33)
                        return value_33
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
                value_34 = local_t2p_l8357_4974fa05fb_14
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l8347_13b3d0f96c_1.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("_core")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l8361_de8bf9000c_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l8361_de8bf9000c_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l8361_de8bf9000c_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "specDynamic"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_42, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l8362_7cbc20e91d_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l8362_7cbc20e91d_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l8361_de8bf9000c_39
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l8362_7cbc20e91d_46
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_49, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l8363_fdd532bd87_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l8363_fdd532bd87_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l8363_fdd532bd87_52
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l8361_de8bf9000c_39
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l8362_7cbc20e91d_46
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    with _roots.heap.scope_context:
                        try:
                            value_60 = local_t2p_l8348_21d0c130d0_2.get()
                            value_61 = _Cell(value_60)
                            value_62 = _Vector([value_61], 1)
                            local_t2p_l8364_7b32179f50_62 = _roots.bind(_Cell(value_62))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_64 = _roots.keep(local_t2p_l8364_7b32179f50_62)
                        value_65 = value_64
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_55, value_57, value_59, value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = value_67
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l8358_05cc65efe3_18
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l8347_13b3d0f96c_1.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("_core")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l8365_ce9c0fddf1_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l8365_ce9c0fddf1_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l8365_ce9c0fddf1_76
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = "declarationEpoch"
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_80,))
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_79, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l8366_0ce941b295_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l8366_0ce941b295_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l8365_ce9c0fddf1_76
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l8366_0ce941b295_83
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_86, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l8367_68281571a0_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l8367_68281571a0_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = local_t2p_l8367_68281571a0_89
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l8365_ce9c0fddf1_76
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = local_t2p_l8366_0ce941b295_83
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    with _roots.heap.scope_context:
                        try:
                            value_97 = local_t2p_l8348_21d0c130d0_2.get()
                            value_98 = _Cell(value_97)
                            value_99 = _Vector([value_98], 1)
                            local_t2p_l8368_b2f078def2_99 = _roots.bind(_Cell(value_99))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_101 = _roots.keep(local_t2p_l8368_b2f078def2_99)
                        value_102 = value_101
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_92, value_94, value_96, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_106)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_108 = local_t2p_l8351_5a5bd8be31_5.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109)
                        _stmt_stack[-1].append(value_110)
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
                        value_117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_111, value_116)
                        value_118 = not (value_117)
                        value_119 = value_118
                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_119,))
                        _stmt_stack[-1].append(value_120)
                        local_t2p_l8369_04ec14fcd2_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l8369_04ec14fcd2_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = local_t2p_l8369_04ec14fcd2_120
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_123)
                    if value_124:
                        value_126 = local_t2p_l8352_a651aca646_6.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l8358_05cc65efe3_18
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_129, value_133)
                        value_135 = value_134
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_135,))
                        _stmt_stack[-1].append(value_136)
                        value_125 = value_136
                    else:
                        value_137 = local_t2p_l8369_04ec14fcd2_120
                        value_125 = value_137
                    value_138 = _roots.keep(value_125)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_139)
                if value_140:
                    try:
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_141)
                        return value_141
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
                value_142 = local_t2p_l8359_739e637201_22
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l8351_5a5bd8be31_5.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_143, value_147)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                try:
                                    value_149 = 0.0
                                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_149,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_151)
                                value_152 = value_151
                            local_t2p_l8370_3fc7f25d05_152 = value_152
                            _roots.scopes[-1].append(local_t2p_l8370_3fc7f25d05_152)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_154 = local_t2p_l8351_5a5bd8be31_5.get()
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = local_t2p_l8370_3fc7f25d05_152
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_155, value_157)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_159 = local_t2p_l8370_3fc7f25d05_152
                        value_160 = value_159
                    value_161 = _roots.keep(value_160)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                try:
                                    value_162 = 0.0
                                    value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_162,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_164)
                                value_165 = value_164
                            local_t2p_l8371_382fda0d31_165 = value_165
                            _roots.scopes[-1].append(local_t2p_l8371_382fda0d31_165)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_167 = local_t2p_l8352_a651aca646_6.get()
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l8371_382fda0d31_165
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_168, value_170)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_172 = local_t2p_l8371_382fda0d31_165
                        value_173 = value_172
                    value_174 = _roots.keep(value_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_175 = local_t2p_l8359_739e637201_22
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                        _stmt_stack[-1].append(value_177)
                        local_t2p_l8372_64d15a5a20_177 = value_177
                        _roots.scopes[-1].append(local_t2p_l8372_64d15a5a20_177)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_179 = local_t2p_l8372_64d15a5a20_177
                    value_180 = value_179.tag
                    value_181 = value_180 == 0
                    value_182 = value_181
                    if not value_181:
                        value_183 = local_t2p_l8372_64d15a5a20_177
                        value_184 = value_183.tag
                        value_185 = value_184 == 1
                        value_182 = value_185
                    if value_182:
                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_187)
                        value_186 = value_187
                    else:
                        value_188 = local_t2p_l8372_64d15a5a20_177
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        with _roots.heap.scope_context:
                            try:
                                value_192 = _Vector([], 0)
                                local_t2p_l8373_da0c51b241_192 = _roots.bind(_Cell(value_192))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_194 = _roots.keep(local_t2p_l8373_da0c51b241_192)
                            value_195 = value_194
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("dispose")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(True)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_189, value_191, value_196, value_197, value_198)
                        _stmt_stack[-1].append(value_199)
                        value_186 = value_199
                    value_200 = _roots.keep(value_186)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_201 = local_t2p_l8357_4974fa05fb_14
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                with _roots.heap.scope_context:
                    try:
                        value_205 = 0.0
                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_205,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_207)
                    value_208 = value_207
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_204, value_209)
                value_211 = value_210
                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_211,))
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_213)
                if value_214:
                    try:
                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_215)
                        return value_215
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
                value_216 = local_t2p_l8360_2384f4814a_26
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_218 = local_t2p_l8350_a0bfd075c0_4.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                        _stmt_stack[-1].append(value_220)
                        local_t2p_l8374_2e548c28da_220 = value_220
                        _roots.scopes[-1].append(local_t2p_l8374_2e548c28da_220)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_222 = local_t2p_l8374_2e548c28da_220
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = "effect"
                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_224,))
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_223, value_226)
                        _stmt_stack[-1].append(value_227)
                        local_t2p_l8375_bdfe39ec03_227 = value_227
                        _roots.scopes[-1].append(local_t2p_l8375_bdfe39ec03_227)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_229 = local_t2p_l8374_2e548c28da_220
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = local_t2p_l8375_bdfe39ec03_227
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_230, value_232)
                        _stmt_stack[-1].append(value_233)
                        local_t2p_l8376_1eae9992d0_233 = value_233
                        _roots.scopes[-1].append(local_t2p_l8376_1eae9992d0_233)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_235 = local_t2p_l8376_1eae9992d0_233
                    value_236 = _Cell(value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = local_t2p_l8374_2e548c28da_220
                    value_238 = _Cell(value_237)
                    _stmt_stack[-1].append(value_238)
                    value_239 = local_t2p_l8375_bdfe39ec03_227
                    value_240 = _Cell(value_239)
                    _stmt_stack[-1].append(value_240)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_241 = local_t2p_l8349_5ed7097a55_3.get()
                            _stmt_stack[-1].append(value_241)
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_243 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell(True)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_243, value_244)
                                    _stmt_stack[-1].append(value_245)
                                    local_t2p_l8377_b0fe22a6df_245 = value_245
                                    _roots.scopes[-1].append(local_t2p_l8377_b0fe22a6df_245)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_247 = local_t2p_l8377_b0fe22a6df_245
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = "stringify"
                                    value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_249,))
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_248, value_251)
                                    _stmt_stack[-1].append(value_252)
                                    local_t2p_l8378_2585b3ca20_252 = value_252
                                    _roots.scopes[-1].append(local_t2p_l8378_2585b3ca20_252)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_254 = local_t2p_l8377_b0fe22a6df_245
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = local_t2p_l8378_2585b3ca20_252
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_255, value_257)
                                    _stmt_stack[-1].append(value_258)
                                    local_t2p_l8379_ded0de934d_258 = value_258
                                    _roots.scopes[-1].append(local_t2p_l8379_ded0de934d_258)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_260 = local_t2p_l8379_ded0de934d_258
                                value_261 = _Cell(value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = local_t2p_l8377_b0fe22a6df_245
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = local_t2p_l8378_2585b3ca20_252
                                value_265 = _Cell(value_264)
                                _stmt_stack[-1].append(value_265)
                                with _roots.heap.scope_context:
                                    try:
                                        value_266 = local_t2p_l8348_21d0c130d0_2.get()
                                        value_267 = _Cell(value_266)
                                        value_268 = _Vector([value_267], 1)
                                        local_t2p_l8380_ca2d90a2a3_268 = _roots.bind(_Cell(value_268))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_270 = _roots.keep(local_t2p_l8380_ca2d90a2a3_268)
                                    value_271 = value_270
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_261, value_263, value_265, value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = value_273
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_275)
                            value_277 = value_276 + "): declaration"
                            value_278 = "slots.inject(" + value_277
                            value_279 = value_278
                            value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_279,))
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = _roots.keep(_Vector([value_242, value_281], 2))
                            local_t2p_l8381_b9bb0d1dd1_282 = _roots.bind(_Cell(value_282))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_284 = _roots.keep(local_t2p_l8381_b9bb0d1dd1_282)
                        value_285 = value_284
                    value_286 = _Cell(value_285)
                    _stmt_stack[-1].append(value_286)
                    value_287 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_236, value_238, value_240, value_286)
                    _stmt_stack[-1].append(value_287)
                    value_288 = value_287
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_217, value_289)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_291 = _Cell("active")
                            _stmt_stack[-1].append(value_291)
                            value_292 = _Cell(0.0)
                            _stmt_stack[-1].append(value_292)
                            value_293 = _Cell("()=>{disposeEffect()}")
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(False)
                            _stmt_stack[-1].append(value_294)
                            value_295 = _Cell(True)
                            _stmt_stack[-1].append(value_295)
                            value_296 = local_t2p_l8346_36d661d20a_0.get()
                            _stmt_stack[-1].append(value_296)
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = local_t2p_l8360_2384f4814a_26
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            def value_300(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_301 = capture0.get()
                                    value_302 = _Cell(value_301)
                                    value_303 = capture1.get()
                                    value_304 = _Cell(value_303)
                                    return value_300(value_302, value_304)
                                return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_66149____f7a1cd61a3), (state, capture0, capture1,))
                            value_305 = _roots.keep(value_300(value_297, value_299))
                            value_306 = _Cell(value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_291, value_292, value_293, value_294, value_295, value_306)
                            _stmt_stack[-1].append(value_307)
                            local_t2p_l8382_859bb20f4e_307 = value_307
                            _roots.scopes[-1].append(local_t2p_l8382_859bb20f4e_307)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_309 = local_t2p_l8351_5a5bd8be31_5.get()
                            _stmt_stack[-1].append(value_309)
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = local_t2p_l8382_859bb20f4e_307
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_310, value_312)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_314 = local_t2p_l8382_859bb20f4e_307
                        value_315 = value_314
                    value_316 = _roots.keep(value_315)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_317 = local_t2p_l8358_05cc65efe3_18
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318)
                            _stmt_stack[-1].append(value_319)
                            local_t2p_l8383_b5767193aa_319 = value_319
                            _roots.scopes[-1].append(local_t2p_l8383_b5767193aa_319)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_321 = local_t2p_l8352_a651aca646_6.get()
                            _stmt_stack[-1].append(value_321)
                            value_322 = _Cell(value_321)
                            _stmt_stack[-1].append(value_322)
                            value_323 = local_t2p_l8383_b5767193aa_319
                            value_324 = _Cell(value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_322, value_324)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_326 = local_t2p_l8383_b5767193aa_319
                        value_327 = value_326
                    value_328 = _roots.keep(value_327)
            except (_Return, _Thrown) as _stmt_error:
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
                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_329)
                return value_329
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4 = False
def fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4(state, local_t2p_l8467_49f9b9d822_0, local_t2p_l8468_efab922d5f_1, local_t2p_l8469_91dca0e2dd_2, local_t2p_l8470_4aee142214_3, local_t2p_l8471_658c7ebe61_4, local_t2p_l8472_2c9f4f64ba_5):
    "Generated function: fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4"
    global _linked_fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4, unit_36522bb3f655
    if not _linked_fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        _linked_fn_resource_0_mjs_t2p_call_66565____2fcbc11cf4 = True
    with state._heap.frame(state, (local_t2p_l8467_49f9b9d822_0, local_t2p_l8468_efab922d5f_1, local_t2p_l8469_91dca0e2dd_2, local_t2p_l8470_4aee142214_3, local_t2p_l8471_658c7ebe61_4, local_t2p_l8472_2c9f4f64ba_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8467_49f9b9d822_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8468_efab922d5f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8472_2c9f4f64ba_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8469_91dca0e2dd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8470_4aee142214_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_66565____bc57f4a0d7(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee = False
def fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee(state, local_t2p_l9035_503c4f6ac8_0, local_t2p_l9036_f8a7d97056_1, local_t2p_l9037_253bacbe55_2, local_t2p_l9038_bec48ae89d_3, local_t2p_l9039_6c7365a353_4, local_t2p_l9040_c7199e80a2_5, local_t2p_l9041_b27a310cd1_6, local_t2p_l9042_b683850467_7, local_t2p_l9043_db55ee10f3_8, local_t2p_l9044_62f3d81af8_9, local_t2p_l9045_8fc1160d90_10):
    "Generated function: fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee"
    global _linked_fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee = True
    with state._heap.frame(state, (local_t2p_l9035_503c4f6ac8_0, local_t2p_l9036_f8a7d97056_1, local_t2p_l9037_253bacbe55_2, local_t2p_l9038_bec48ae89d_3, local_t2p_l9039_6c7365a353_4, local_t2p_l9040_c7199e80a2_5, local_t2p_l9041_b27a310cd1_6, local_t2p_l9042_b683850467_7, local_t2p_l9043_db55ee10f3_8, local_t2p_l9044_62f3d81af8_9, local_t2p_l9045_8fc1160d90_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9035_503c4f6ac8_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9036_f8a7d97056_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9037_253bacbe55_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9038_bec48ae89d_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9039_6c7365a353_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9040_c7199e80a2_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9041_b27a310cd1_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9042_b683850467_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9044_62f3d81af8_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9043_db55ee10f3_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9045_8fc1160d90_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_method_68998____c5afe605ff(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36)
                _stmt_stack[-1].append(value_37)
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

_linked_fn_resource_0_mjs_t2p_call_70664____f988c37da1 = False
def fn_resource_0_mjs_t2p_call_70664____f988c37da1(state, local_t2p_l9284_d0593e1fc9_0, local_t2p_l9285_8c79dfc167_1, local_t2p_l9286_11346070f3_2, local_t2p_l9287_853e6e5306_3, local_t2p_l9288_ecfbfc8627_4, local_t2p_l9289_1980befd7e_5):
    "Generated function: fn_resource_0_mjs_t2p_call_70664____f988c37da1"
    global _linked_fn_resource_0_mjs_t2p_call_70664____f988c37da1, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_70664____f988c37da1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_70664____f988c37da1 = True
    with state._heap.frame(state, (local_t2p_l9284_d0593e1fc9_0, local_t2p_l9285_8c79dfc167_1, local_t2p_l9286_11346070f3_2, local_t2p_l9287_853e6e5306_3, local_t2p_l9288_ecfbfc8627_4, local_t2p_l9289_1980befd7e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9284_d0593e1fc9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9285_8c79dfc167_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9289_1980befd7e_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9286_11346070f3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9287_853e6e5306_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9289_1980befd7e_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_70664____d9a2075f3a(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_71067____643ccf9136 = False
def fn_resource_0_mjs_t2p_call_71067____643ccf9136(state, local_t2p_l9402_7dd4111d32_0, local_t2p_l9403_75bec1ea8e_1, local_t2p_l9404_140a247c70_2, local_t2p_l9405_685b08c1c2_3, local_t2p_l9406_aead88fbae_4, local_t2p_l9407_5f2d5ed123_5):
    "Generated function: fn_resource_0_mjs_t2p_call_71067____643ccf9136"
    global _linked_fn_resource_0_mjs_t2p_call_71067____643ccf9136, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_71067____643ccf9136:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_71067____643ccf9136 = True
    with state._heap.frame(state, (local_t2p_l9402_7dd4111d32_0, local_t2p_l9403_75bec1ea8e_1, local_t2p_l9404_140a247c70_2, local_t2p_l9405_685b08c1c2_3, local_t2p_l9406_aead88fbae_4, local_t2p_l9407_5f2d5ed123_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9402_7dd4111d32_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9403_75bec1ea8e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9407_5f2d5ed123_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9404_140a247c70_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9405_685b08c1c2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9407_5f2d5ed123_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9407_5f2d5ed123_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_71067____d4461465d9(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_fn_71459____ad8b281037 = False
def fn_resource_0_mjs_t2p_fn_71459____ad8b281037(state, local_t2p_l9460_bc6a0f3163_0, local_t2p_l9461_1de0301d0e_1, local_t2p_l9462_8788436e64_2, local_t2p_l9463_2eae7aa1c2_3, local_t2p_l9464_2e18119709_4, local_t2p_l9465_57943725ee_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_71459____ad8b281037"
    global _linked_fn_resource_0_mjs_t2p_fn_71459____ad8b281037, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_71459____ad8b281037:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_71459____ad8b281037 = True
    with state._heap.frame(state, (local_t2p_l9460_bc6a0f3163_0, local_t2p_l9461_1de0301d0e_1, local_t2p_l9462_8788436e64_2, local_t2p_l9463_2eae7aa1c2_3, local_t2p_l9464_2e18119709_4, local_t2p_l9465_57943725ee_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l9461_1de0301d0e_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_core")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l9466_5980928689_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l9466_5980928689_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l9466_5980928689_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "factoryVersion"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l9467_bf97c7c8e6_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l9467_bf97c7c8e6_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l9466_5980928689_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l9467_bf97c7c8e6_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l9468_c1b6093ec3_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l9468_c1b6093ec3_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l9468_c1b6093ec3_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l9466_5980928689_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l9467_bf97c7c8e6_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l9465_57943725ee_5.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l9469_52c3fe665d_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l9469_52c3fe665d_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_71552____aaa5a6a624 = False
def fn_resource_0_mjs_t2p_call_71552____aaa5a6a624(state, local_t2p_l9502_5a1d924043_0, local_t2p_l9503_057f2f98cb_1, local_t2p_l9504_6c085b3fbf_2, local_t2p_l9505_c0b136df02_3, local_t2p_l9506_e119c943aa_4, local_t2p_l9507_5df003c22c_5):
    "Generated function: fn_resource_0_mjs_t2p_call_71552____aaa5a6a624"
    global _linked_fn_resource_0_mjs_t2p_call_71552____aaa5a6a624, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_71552____aaa5a6a624:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_71552____aaa5a6a624 = True
    with state._heap.frame(state, (local_t2p_l9502_5a1d924043_0, local_t2p_l9503_057f2f98cb_1, local_t2p_l9504_6c085b3fbf_2, local_t2p_l9505_c0b136df02_3, local_t2p_l9506_e119c943aa_4, local_t2p_l9507_5df003c22c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9502_5a1d924043_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9503_057f2f98cb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9507_5df003c22c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9504_6c085b3fbf_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9505_c0b136df02_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9507_5df003c22c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_71552____f98cfc0737(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_71737____15e8ae9801 = False
def fn_resource_0_mjs_t2p_call_71737____15e8ae9801(state, local_t2p_l9530_cd0bf03e56_0, local_t2p_l9531_1d54a4e35d_1, local_t2p_l9532_7bd37020cc_2, local_t2p_l9533_7846ba72e1_3, local_t2p_l9534_5e4df4c281_4, local_t2p_l9535_271d7a0af5_5):
    "Generated function: fn_resource_0_mjs_t2p_call_71737____15e8ae9801"
    global _linked_fn_resource_0_mjs_t2p_call_71737____15e8ae9801, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_71737____15e8ae9801:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_71737____15e8ae9801 = True
    with state._heap.frame(state, (local_t2p_l9530_cd0bf03e56_0, local_t2p_l9531_1d54a4e35d_1, local_t2p_l9532_7bd37020cc_2, local_t2p_l9533_7846ba72e1_3, local_t2p_l9534_5e4df4c281_4, local_t2p_l9535_271d7a0af5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9530_cd0bf03e56_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9531_1d54a4e35d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9535_271d7a0af5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9532_7bd37020cc_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9533_7846ba72e1_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9534_5e4df4c281_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_71737____d72c082b3d(state, value_8, value_10, value_12, value_14, value_16, value_18)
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

_linked_fn_resource_0_mjs_t2p_class_expression_6475_d6a1342235 = False
def fn_resource_0_mjs_t2p_class_expression_6475_d6a1342235(state, local_t2p_l10076_d6d5ec7f0b_0, local_t2p_l10077_4f675884cd_1, local_t2p_l10078_2dfb27ed8f_2, local_t2p_l10079_98cf69adfd_3, local_t2p_l10080_b5911d4d76_4, local_t2p_l10081_82ea94d80c_5, local_t2p_l10082_6d71e667fb_6):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_6475_d6a1342235"
    global _linked_fn_resource_0_mjs_t2p_class_expression_6475_d6a1342235, unit_0f7ae018257e, unit_2a4ff9200202, unit_36522bb3f655, unit_3d0c4d3b503e, unit_48257737a064, unit_4c2ce7d21b60, unit_508c2b477129, unit_6f581fc356f0, unit_a28d0c353178, unit_a75de213592d, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_e54da5a4103e, unit_e8a5ae1c6959, unit_ea6b3ecffbf5, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_class_expression_6475_d6a1342235:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_class_expression_6475_d6a1342235 = True
    with state._heap.frame(state, (local_t2p_l10076_d6d5ec7f0b_0, local_t2p_l10077_4f675884cd_1, local_t2p_l10078_2dfb27ed8f_2, local_t2p_l10079_98cf69adfd_3, local_t2p_l10080_b5911d4d76_4, local_t2p_l10081_82ea94d80c_5, local_t2p_l10082_6d71e667fb_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("SlotRegistry")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l10083_3312007f5f_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l10083_3312007f5f_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("Service")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l10084_379666f2b0_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l10084_379666f2b0_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("SlotRegistry")
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l10083_3312007f5f_10
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l10084_379666f2b0_17
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        def value_38(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10, argument11):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_64750____b5dc347f22(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10), _Cell(argument11))
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture3.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture4.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture5.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture6.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture7.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture8.get()
                                value_56 = _storage._copy_1aae260824799b(value_55, True)
                                value_57 = _Cell(value_56)
                                return value_38(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_57)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_64750____b5dc347f22, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_64750____b5dc347f22), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_58 = _roots.keep(value_38(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37))
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l10084_379666f2b0_17
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_19, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l10085_ce39502e35_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l10085_ce39502e35_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l10085_ce39502e35_62
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("prototype")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l10086_4273bea5c2_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l10086_4273bea5c2_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l10086_4273bea5c2_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("inject")
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("inject")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(2.0)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l10083_3312007f5f_10
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l10084_379666f2b0_17
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_65513____90a4304228(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_93 = capture0.get()
                                value_94 = _Cell(value_93)
                                value_95 = capture1.get()
                                value_96 = _Cell(value_95)
                                value_97 = capture2.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture3.get()
                                value_100 = _Cell(value_99)
                                value_101 = capture4.get()
                                value_102 = _Cell(value_101)
                                value_103 = capture5.get()
                                value_104 = _Cell(value_103)
                                value_105 = capture6.get()
                                value_106 = _Cell(value_105)
                                value_107 = capture7.get()
                                value_108 = _Cell(value_107)
                                value_109 = capture8.get()
                                value_110 = _storage._copy_1aae260824799b(value_109, True)
                                value_111 = _Cell(value_110)
                                return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_111)
                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_65513____90a4304228, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_65513____90a4304228), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_112 = _roots.keep(value_92(value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_72, value_73, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_70, value_71, value_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l10086_4273bea5c2_67
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("install")
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell("install")
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(1.0)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l10083_3312007f5f_10
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l10084_379666f2b0_17
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        def value_140(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_66591____6d34c5767f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_141 = capture0.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture1.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture2.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture3.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture4.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture5.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture6.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture7.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture8.get()
                                value_158 = _storage._copy_1aae260824799b(value_157, True)
                                value_159 = _Cell(value_158)
                                return value_140(value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_159)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_66591____6d34c5767f, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_66591____6d34c5767f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_160 = _roots.keep(value_140(value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139))
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_120, value_121, value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_118, value_119, value_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_165 = local_t2p_l10086_4273bea5c2_67
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell("installLocale")
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("installLocale")
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(1.0)
                        _stmt_stack[-1].append(value_169)
                        value_170 = local_t2p_l10083_3312007f5f_10
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l10084_379666f2b0_17
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        def value_188(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_66840____376e94a9a4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_189 = capture0.get()
                                value_190 = _Cell(value_189)
                                value_191 = capture1.get()
                                value_192 = _Cell(value_191)
                                value_193 = capture2.get()
                                value_194 = _Cell(value_193)
                                value_195 = capture3.get()
                                value_196 = _Cell(value_195)
                                value_197 = capture4.get()
                                value_198 = _Cell(value_197)
                                value_199 = capture5.get()
                                value_200 = _Cell(value_199)
                                value_201 = capture6.get()
                                value_202 = _Cell(value_201)
                                value_203 = capture7.get()
                                value_204 = _Cell(value_203)
                                value_205 = capture8.get()
                                value_206 = _storage._copy_1aae260824799b(value_205, True)
                                value_207 = _Cell(value_206)
                                return value_188(value_190, value_192, value_194, value_196, value_198, value_200, value_202, value_204, value_207)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_66840____376e94a9a4, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_66840____376e94a9a4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_208 = _roots.keep(value_188(value_171, value_173, value_175, value_177, value_179, value_181, value_183, value_185, value_187))
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_168, value_169, value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_166, value_167, value_211)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l10086_4273bea5c2_67
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("provideRoot")
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("provideRoot")
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(1.0)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l10083_3312007f5f_10
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = local_t2p_l10084_379666f2b0_17
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        def value_236(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_67085____9521e6f4c1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_237 = capture0.get()
                                value_238 = _Cell(value_237)
                                value_239 = capture1.get()
                                value_240 = _Cell(value_239)
                                value_241 = capture2.get()
                                value_242 = _Cell(value_241)
                                value_243 = capture3.get()
                                value_244 = _Cell(value_243)
                                value_245 = capture4.get()
                                value_246 = _Cell(value_245)
                                value_247 = capture5.get()
                                value_248 = _Cell(value_247)
                                value_249 = capture6.get()
                                value_250 = _Cell(value_249)
                                value_251 = capture7.get()
                                value_252 = _Cell(value_251)
                                value_253 = capture8.get()
                                value_254 = _storage._copy_1aae260824799b(value_253, True)
                                value_255 = _Cell(value_254)
                                return value_236(value_238, value_240, value_242, value_244, value_246, value_248, value_250, value_252, value_255)
                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_67085____9521e6f4c1, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_67085____9521e6f4c1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_256 = _roots.keep(value_236(value_219, value_221, value_223, value_225, value_227, value_229, value_231, value_233, value_235))
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_216, value_217, value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_214, value_215, value_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_261 = local_t2p_l10086_4273bea5c2_67
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell("installScope")
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("installScope")
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(2.0)
                        _stmt_stack[-1].append(value_265)
                        value_266 = local_t2p_l10083_3312007f5f_10
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = local_t2p_l10084_379666f2b0_17
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        def value_284(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_67477____501934f275(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_285 = capture0.get()
                                value_286 = _Cell(value_285)
                                value_287 = capture1.get()
                                value_288 = _Cell(value_287)
                                value_289 = capture2.get()
                                value_290 = _Cell(value_289)
                                value_291 = capture3.get()
                                value_292 = _Cell(value_291)
                                value_293 = capture4.get()
                                value_294 = _Cell(value_293)
                                value_295 = capture5.get()
                                value_296 = _Cell(value_295)
                                value_297 = capture6.get()
                                value_298 = _Cell(value_297)
                                value_299 = capture7.get()
                                value_300 = _Cell(value_299)
                                value_301 = capture8.get()
                                value_302 = _storage._copy_1aae260824799b(value_301, True)
                                value_303 = _Cell(value_302)
                                return value_284(value_286, value_288, value_290, value_292, value_294, value_296, value_298, value_300, value_303)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_67477____501934f275, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_67477____501934f275), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_304 = _roots.keep(value_284(value_267, value_269, value_271, value_273, value_275, value_277, value_279, value_281, value_283))
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_264, value_265, value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_262, value_263, value_307)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_309 = local_t2p_l10086_4273bea5c2_67
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("bindStoreScope")
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell("bindStoreScope")
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(1.0)
                        _stmt_stack[-1].append(value_313)
                        value_314 = local_t2p_l10083_3312007f5f_10
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_326)
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = local_t2p_l10084_379666f2b0_17
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        def value_332(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_67832____d58e0f27d8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_333 = capture0.get()
                                value_334 = _Cell(value_333)
                                value_335 = capture1.get()
                                value_336 = _Cell(value_335)
                                value_337 = capture2.get()
                                value_338 = _Cell(value_337)
                                value_339 = capture3.get()
                                value_340 = _Cell(value_339)
                                value_341 = capture4.get()
                                value_342 = _Cell(value_341)
                                value_343 = capture5.get()
                                value_344 = _Cell(value_343)
                                value_345 = capture6.get()
                                value_346 = _Cell(value_345)
                                value_347 = capture7.get()
                                value_348 = _Cell(value_347)
                                value_349 = capture8.get()
                                value_350 = _storage._copy_1aae260824799b(value_349, True)
                                value_351 = _Cell(value_350)
                                return value_332(value_334, value_336, value_338, value_340, value_342, value_344, value_346, value_348, value_351)
                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_67832____d58e0f27d8, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_67832____d58e0f27d8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_352 = _roots.keep(value_332(value_315, value_317, value_319, value_321, value_323, value_325, value_327, value_329, value_331))
                        value_353 = _Cell(value_352)
                        _stmt_stack[-1].append(value_353)
                        value_354 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_312, value_313, value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_310, value_311, value_355)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_357 = local_t2p_l10086_4273bea5c2_67
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell("renderSlot")
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell("renderSlot")
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell(2.0)
                        _stmt_stack[-1].append(value_361)
                        value_362 = local_t2p_l10083_3312007f5f_10
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        value_366 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell(value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_368)
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = local_t2p_l10084_379666f2b0_17
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        def value_380(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_508c2b477129.fn_resource_0_mjs_t2p_call_68259____9d58e7f9fc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_381 = capture0.get()
                                value_382 = _Cell(value_381)
                                value_383 = capture1.get()
                                value_384 = _Cell(value_383)
                                value_385 = capture2.get()
                                value_386 = _Cell(value_385)
                                value_387 = capture3.get()
                                value_388 = _Cell(value_387)
                                value_389 = capture4.get()
                                value_390 = _Cell(value_389)
                                value_391 = capture5.get()
                                value_392 = _Cell(value_391)
                                value_393 = capture6.get()
                                value_394 = _Cell(value_393)
                                value_395 = capture7.get()
                                value_396 = _Cell(value_395)
                                value_397 = capture8.get()
                                value_398 = _storage._copy_1aae260824799b(value_397, True)
                                value_399 = _Cell(value_398)
                                return value_380(value_382, value_384, value_386, value_388, value_390, value_392, value_394, value_396, value_399)
                            return _Function(unit_508c2b477129.fn_resource_0_mjs_t2p_call_68259____9d58e7f9fc, invoke, clone, state._function_code(unit_508c2b477129.fn_resource_0_mjs_t2p_call_68259____9d58e7f9fc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_400 = _roots.keep(value_380(value_363, value_365, value_367, value_369, value_371, value_373, value_375, value_377, value_379))
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_360, value_361, value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        value_404 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_358, value_359, value_403)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_405 = local_t2p_l10086_4273bea5c2_67
                        value_406 = _Cell(value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = _Cell("entries")
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell("entries")
                        _stmt_stack[-1].append(value_408)
                        value_409 = _Cell(1.0)
                        _stmt_stack[-1].append(value_409)
                        value_410 = local_t2p_l10083_3312007f5f_10
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell(value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_418)
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_424)
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = local_t2p_l10084_379666f2b0_17
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        def value_428(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_68798____fee80b699c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_429 = capture0.get()
                                value_430 = _Cell(value_429)
                                value_431 = capture1.get()
                                value_432 = _Cell(value_431)
                                value_433 = capture2.get()
                                value_434 = _Cell(value_433)
                                value_435 = capture3.get()
                                value_436 = _Cell(value_435)
                                value_437 = capture4.get()
                                value_438 = _Cell(value_437)
                                value_439 = capture5.get()
                                value_440 = _Cell(value_439)
                                value_441 = capture6.get()
                                value_442 = _Cell(value_441)
                                value_443 = capture7.get()
                                value_444 = _Cell(value_443)
                                value_445 = capture8.get()
                                value_446 = _storage._copy_1aae260824799b(value_445, True)
                                value_447 = _Cell(value_446)
                                return value_428(value_430, value_432, value_434, value_436, value_438, value_440, value_442, value_444, value_447)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_68798____fee80b699c, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_68798____fee80b699c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_448 = _roots.keep(value_428(value_411, value_413, value_415, value_417, value_419, value_421, value_423, value_425, value_427))
                        value_449 = _Cell(value_448)
                        _stmt_stack[-1].append(value_449)
                        value_450 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_408, value_409, value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_406, value_407, value_451)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_453 = local_t2p_l10086_4273bea5c2_67
                        value_454 = _Cell(value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = _Cell("entriesOfSlot")
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell("entriesOfSlot")
                        _stmt_stack[-1].append(value_456)
                        value_457 = _Cell(1.0)
                        _stmt_stack[-1].append(value_457)
                        value_458 = local_t2p_l10083_3312007f5f_10
                        value_459 = _Cell(value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_460)
                        value_461 = _Cell(value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_462)
                        value_463 = _Cell(value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_464)
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_470)
                        value_471 = _Cell(value_470)
                        _stmt_stack[-1].append(value_471)
                        value_472 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_472)
                        value_473 = _Cell(value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = local_t2p_l10084_379666f2b0_17
                        value_475 = _Cell(value_474)
                        _stmt_stack[-1].append(value_475)
                        def value_476(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_68842____c4c34de0b7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_477 = capture0.get()
                                value_478 = _Cell(value_477)
                                value_479 = capture1.get()
                                value_480 = _Cell(value_479)
                                value_481 = capture2.get()
                                value_482 = _Cell(value_481)
                                value_483 = capture3.get()
                                value_484 = _Cell(value_483)
                                value_485 = capture4.get()
                                value_486 = _Cell(value_485)
                                value_487 = capture5.get()
                                value_488 = _Cell(value_487)
                                value_489 = capture6.get()
                                value_490 = _Cell(value_489)
                                value_491 = capture7.get()
                                value_492 = _Cell(value_491)
                                value_493 = capture8.get()
                                value_494 = _storage._copy_1aae260824799b(value_493, True)
                                value_495 = _Cell(value_494)
                                return value_476(value_478, value_480, value_482, value_484, value_486, value_488, value_490, value_492, value_495)
                            return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_68842____c4c34de0b7, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_68842____c4c34de0b7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_496 = _roots.keep(value_476(value_459, value_461, value_463, value_465, value_467, value_469, value_471, value_473, value_475))
                        value_497 = _Cell(value_496)
                        _stmt_stack[-1].append(value_497)
                        value_498 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_456, value_457, value_497)
                        _stmt_stack[-1].append(value_498)
                        value_499 = _Cell(value_498)
                        _stmt_stack[-1].append(value_499)
                        value_500 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_454, value_455, value_499)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_501 = local_t2p_l10086_4273bea5c2_67
                        value_502 = _Cell(value_501)
                        _stmt_stack[-1].append(value_502)
                        value_503 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_504)
                        value_505 = _Cell(1.0)
                        _stmt_stack[-1].append(value_505)
                        value_506 = local_t2p_l10083_3312007f5f_10
                        value_507 = _Cell(value_506)
                        _stmt_stack[-1].append(value_507)
                        value_508 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_508)
                        value_509 = _Cell(value_508)
                        _stmt_stack[-1].append(value_509)
                        value_510 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_510)
                        value_511 = _Cell(value_510)
                        _stmt_stack[-1].append(value_511)
                        value_512 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_512)
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_514)
                        value_515 = _Cell(value_514)
                        _stmt_stack[-1].append(value_515)
                        value_516 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_516)
                        value_517 = _Cell(value_516)
                        _stmt_stack[-1].append(value_517)
                        value_518 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_518)
                        value_519 = _Cell(value_518)
                        _stmt_stack[-1].append(value_519)
                        value_520 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_520)
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = local_t2p_l10084_379666f2b0_17
                        value_523 = _Cell(value_522)
                        _stmt_stack[-1].append(value_523)
                        def value_524(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_68898____c5d7a82d97(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_525 = capture0.get()
                                value_526 = _Cell(value_525)
                                value_527 = capture1.get()
                                value_528 = _Cell(value_527)
                                value_529 = capture2.get()
                                value_530 = _Cell(value_529)
                                value_531 = capture3.get()
                                value_532 = _Cell(value_531)
                                value_533 = capture4.get()
                                value_534 = _Cell(value_533)
                                value_535 = capture5.get()
                                value_536 = _Cell(value_535)
                                value_537 = capture6.get()
                                value_538 = _Cell(value_537)
                                value_539 = capture7.get()
                                value_540 = _Cell(value_539)
                                value_541 = capture8.get()
                                value_542 = _storage._copy_1aae260824799b(value_541, True)
                                value_543 = _Cell(value_542)
                                return value_524(value_526, value_528, value_530, value_532, value_534, value_536, value_538, value_540, value_543)
                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_68898____c5d7a82d97, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_68898____c5d7a82d97), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_544 = _roots.keep(value_524(value_507, value_509, value_511, value_513, value_515, value_517, value_519, value_521, value_523))
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        value_546 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_504, value_505, value_545)
                        _stmt_stack[-1].append(value_546)
                        value_547 = _Cell(value_546)
                        _stmt_stack[-1].append(value_547)
                        value_548 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_502, value_503, value_547)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_549 = local_t2p_l10086_4273bea5c2_67
                        value_550 = _Cell(value_549)
                        _stmt_stack[-1].append(value_550)
                        value_551 = _Cell("onEntryError")
                        _stmt_stack[-1].append(value_551)
                        value_552 = _Cell("onEntryError")
                        _stmt_stack[-1].append(value_552)
                        value_553 = _Cell(1.0)
                        _stmt_stack[-1].append(value_553)
                        value_554 = local_t2p_l10083_3312007f5f_10
                        value_555 = _Cell(value_554)
                        _stmt_stack[-1].append(value_555)
                        value_556 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_556)
                        value_557 = _Cell(value_556)
                        _stmt_stack[-1].append(value_557)
                        value_558 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_558)
                        value_559 = _Cell(value_558)
                        _stmt_stack[-1].append(value_559)
                        value_560 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_560)
                        value_561 = _Cell(value_560)
                        _stmt_stack[-1].append(value_561)
                        value_562 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_562)
                        value_563 = _Cell(value_562)
                        _stmt_stack[-1].append(value_563)
                        value_564 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_564)
                        value_565 = _Cell(value_564)
                        _stmt_stack[-1].append(value_565)
                        value_566 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell(value_566)
                        _stmt_stack[-1].append(value_567)
                        value_568 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_568)
                        value_569 = _Cell(value_568)
                        _stmt_stack[-1].append(value_569)
                        value_570 = local_t2p_l10084_379666f2b0_17
                        value_571 = _Cell(value_570)
                        _stmt_stack[-1].append(value_571)
                        def value_572(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_68946____f409bc01f0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_573 = capture0.get()
                                value_574 = _Cell(value_573)
                                value_575 = capture1.get()
                                value_576 = _Cell(value_575)
                                value_577 = capture2.get()
                                value_578 = _Cell(value_577)
                                value_579 = capture3.get()
                                value_580 = _Cell(value_579)
                                value_581 = capture4.get()
                                value_582 = _Cell(value_581)
                                value_583 = capture5.get()
                                value_584 = _Cell(value_583)
                                value_585 = capture6.get()
                                value_586 = _Cell(value_585)
                                value_587 = capture7.get()
                                value_588 = _Cell(value_587)
                                value_589 = capture8.get()
                                value_590 = _storage._copy_1aae260824799b(value_589, True)
                                value_591 = _Cell(value_590)
                                return value_572(value_574, value_576, value_578, value_580, value_582, value_584, value_586, value_588, value_591)
                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_68946____f409bc01f0, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_68946____f409bc01f0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_592 = _roots.keep(value_572(value_555, value_557, value_559, value_561, value_563, value_565, value_567, value_569, value_571))
                        value_593 = _Cell(value_592)
                        _stmt_stack[-1].append(value_593)
                        value_594 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_552, value_553, value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = _Cell(value_594)
                        _stmt_stack[-1].append(value_595)
                        value_596 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_550, value_551, value_595)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_597 = local_t2p_l10086_4273bea5c2_67
                        value_598 = _Cell(value_597)
                        _stmt_stack[-1].append(value_598)
                        value_599 = _Cell("spec")
                        _stmt_stack[-1].append(value_599)
                        value_600 = _Cell("spec")
                        _stmt_stack[-1].append(value_600)
                        value_601 = _Cell(1.0)
                        _stmt_stack[-1].append(value_601)
                        value_602 = local_t2p_l10083_3312007f5f_10
                        value_603 = _Cell(value_602)
                        _stmt_stack[-1].append(value_603)
                        value_604 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_604)
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_606)
                        value_607 = _Cell(value_606)
                        _stmt_stack[-1].append(value_607)
                        value_608 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_608)
                        value_609 = _Cell(value_608)
                        _stmt_stack[-1].append(value_609)
                        value_610 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell(value_610)
                        _stmt_stack[-1].append(value_611)
                        value_612 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_612)
                        value_613 = _Cell(value_612)
                        _stmt_stack[-1].append(value_613)
                        value_614 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_614)
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        value_616 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_616)
                        value_617 = _Cell(value_616)
                        _stmt_stack[-1].append(value_617)
                        value_618 = local_t2p_l10084_379666f2b0_17
                        value_619 = _Cell(value_618)
                        _stmt_stack[-1].append(value_619)
                        def value_620(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_621 = capture0.get()
                                value_622 = _Cell(value_621)
                                value_623 = capture1.get()
                                value_624 = _Cell(value_623)
                                value_625 = capture2.get()
                                value_626 = _Cell(value_625)
                                value_627 = capture3.get()
                                value_628 = _Cell(value_627)
                                value_629 = capture4.get()
                                value_630 = _Cell(value_629)
                                value_631 = capture5.get()
                                value_632 = _Cell(value_631)
                                value_633 = capture6.get()
                                value_634 = _Cell(value_633)
                                value_635 = capture7.get()
                                value_636 = _Cell(value_635)
                                value_637 = capture8.get()
                                value_638 = _storage._copy_1aae260824799b(value_637, True)
                                value_639 = _Cell(value_638)
                                return value_620(value_622, value_624, value_626, value_628, value_630, value_632, value_634, value_636, value_639)
                            return _Function(fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_68998____7bee2ed2ee), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_640 = _roots.keep(value_620(value_603, value_605, value_607, value_609, value_611, value_613, value_615, value_617, value_619))
                        value_641 = _Cell(value_640)
                        _stmt_stack[-1].append(value_641)
                        value_642 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_600, value_601, value_641)
                        _stmt_stack[-1].append(value_642)
                        value_643 = _Cell(value_642)
                        _stmt_stack[-1].append(value_643)
                        value_644 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_598, value_599, value_643)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_645 = local_t2p_l10086_4273bea5c2_67
                        value_646 = _Cell(value_645)
                        _stmt_stack[-1].append(value_646)
                        value_647 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_647)
                        value_648 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_648)
                        value_649 = _Cell(2.0)
                        _stmt_stack[-1].append(value_649)
                        value_650 = local_t2p_l10083_3312007f5f_10
                        value_651 = _Cell(value_650)
                        _stmt_stack[-1].append(value_651)
                        value_652 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_652)
                        value_653 = _Cell(value_652)
                        _stmt_stack[-1].append(value_653)
                        value_654 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_654)
                        value_655 = _Cell(value_654)
                        _stmt_stack[-1].append(value_655)
                        value_656 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_656)
                        value_657 = _Cell(value_656)
                        _stmt_stack[-1].append(value_657)
                        value_658 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_658)
                        value_659 = _Cell(value_658)
                        _stmt_stack[-1].append(value_659)
                        value_660 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_660)
                        value_661 = _Cell(value_660)
                        _stmt_stack[-1].append(value_661)
                        value_662 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_662)
                        value_663 = _Cell(value_662)
                        _stmt_stack[-1].append(value_663)
                        value_664 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_664)
                        value_665 = _Cell(value_664)
                        _stmt_stack[-1].append(value_665)
                        value_666 = local_t2p_l10084_379666f2b0_17
                        value_667 = _Cell(value_666)
                        _stmt_stack[-1].append(value_667)
                        def value_668(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_a75de213592d.fn_resource_0_mjs_t2p_call_69036____2837cffd3d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_669 = capture0.get()
                                value_670 = _Cell(value_669)
                                value_671 = capture1.get()
                                value_672 = _Cell(value_671)
                                value_673 = capture2.get()
                                value_674 = _Cell(value_673)
                                value_675 = capture3.get()
                                value_676 = _Cell(value_675)
                                value_677 = capture4.get()
                                value_678 = _Cell(value_677)
                                value_679 = capture5.get()
                                value_680 = _Cell(value_679)
                                value_681 = capture6.get()
                                value_682 = _Cell(value_681)
                                value_683 = capture7.get()
                                value_684 = _Cell(value_683)
                                value_685 = capture8.get()
                                value_686 = _storage._copy_1aae260824799b(value_685, True)
                                value_687 = _Cell(value_686)
                                return value_668(value_670, value_672, value_674, value_676, value_678, value_680, value_682, value_684, value_687)
                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_69036____2837cffd3d, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_69036____2837cffd3d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_688 = _roots.keep(value_668(value_651, value_653, value_655, value_657, value_659, value_661, value_663, value_665, value_667))
                        value_689 = _Cell(value_688)
                        _stmt_stack[-1].append(value_689)
                        value_690 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_648, value_649, value_689)
                        _stmt_stack[-1].append(value_690)
                        value_691 = _Cell(value_690)
                        _stmt_stack[-1].append(value_691)
                        value_692 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_646, value_647, value_691)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_693 = local_t2p_l10086_4273bea5c2_67
                        value_694 = _Cell(value_693)
                        _stmt_stack[-1].append(value_694)
                        value_695 = _Cell("getVersion")
                        _stmt_stack[-1].append(value_695)
                        value_696 = _Cell("getVersion")
                        _stmt_stack[-1].append(value_696)
                        value_697 = _Cell(1.0)
                        _stmt_stack[-1].append(value_697)
                        value_698 = local_t2p_l10083_3312007f5f_10
                        value_699 = _Cell(value_698)
                        _stmt_stack[-1].append(value_699)
                        value_700 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_700)
                        value_701 = _Cell(value_700)
                        _stmt_stack[-1].append(value_701)
                        value_702 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_702)
                        value_703 = _Cell(value_702)
                        _stmt_stack[-1].append(value_703)
                        value_704 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_704)
                        value_705 = _Cell(value_704)
                        _stmt_stack[-1].append(value_705)
                        value_706 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_706)
                        value_707 = _Cell(value_706)
                        _stmt_stack[-1].append(value_707)
                        value_708 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_708)
                        value_709 = _Cell(value_708)
                        _stmt_stack[-1].append(value_709)
                        value_710 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_710)
                        value_711 = _Cell(value_710)
                        _stmt_stack[-1].append(value_711)
                        value_712 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_712)
                        value_713 = _Cell(value_712)
                        _stmt_stack[-1].append(value_713)
                        value_714 = local_t2p_l10084_379666f2b0_17
                        value_715 = _Cell(value_714)
                        _stmt_stack[-1].append(value_715)
                        def value_716(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_69090____07b1de7941(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_717 = capture0.get()
                                value_718 = _Cell(value_717)
                                value_719 = capture1.get()
                                value_720 = _Cell(value_719)
                                value_721 = capture2.get()
                                value_722 = _Cell(value_721)
                                value_723 = capture3.get()
                                value_724 = _Cell(value_723)
                                value_725 = capture4.get()
                                value_726 = _Cell(value_725)
                                value_727 = capture5.get()
                                value_728 = _Cell(value_727)
                                value_729 = capture6.get()
                                value_730 = _Cell(value_729)
                                value_731 = capture7.get()
                                value_732 = _Cell(value_731)
                                value_733 = capture8.get()
                                value_734 = _storage._copy_1aae260824799b(value_733, True)
                                value_735 = _Cell(value_734)
                                return value_716(value_718, value_720, value_722, value_724, value_726, value_728, value_730, value_732, value_735)
                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_69090____07b1de7941, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_69090____07b1de7941), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_736 = _roots.keep(value_716(value_699, value_701, value_703, value_705, value_707, value_709, value_711, value_713, value_715))
                        value_737 = _Cell(value_736)
                        _stmt_stack[-1].append(value_737)
                        value_738 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_696, value_697, value_737)
                        _stmt_stack[-1].append(value_738)
                        value_739 = _Cell(value_738)
                        _stmt_stack[-1].append(value_739)
                        value_740 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_694, value_695, value_739)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_741 = local_t2p_l10086_4273bea5c2_67
                        value_742 = _Cell(value_741)
                        _stmt_stack[-1].append(value_742)
                        value_743 = _Cell("_register")
                        _stmt_stack[-1].append(value_743)
                        value_744 = _Cell("_register")
                        _stmt_stack[-1].append(value_744)
                        value_745 = _Cell(2.0)
                        _stmt_stack[-1].append(value_745)
                        value_746 = local_t2p_l10083_3312007f5f_10
                        value_747 = _Cell(value_746)
                        _stmt_stack[-1].append(value_747)
                        value_748 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_748)
                        value_749 = _Cell(value_748)
                        _stmt_stack[-1].append(value_749)
                        value_750 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_750)
                        value_751 = _Cell(value_750)
                        _stmt_stack[-1].append(value_751)
                        value_752 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_752)
                        value_753 = _Cell(value_752)
                        _stmt_stack[-1].append(value_753)
                        value_754 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_754)
                        value_755 = _Cell(value_754)
                        _stmt_stack[-1].append(value_755)
                        value_756 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_756)
                        value_757 = _Cell(value_756)
                        _stmt_stack[-1].append(value_757)
                        value_758 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_758)
                        value_759 = _Cell(value_758)
                        _stmt_stack[-1].append(value_759)
                        value_760 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_760)
                        value_761 = _Cell(value_760)
                        _stmt_stack[-1].append(value_761)
                        value_762 = local_t2p_l10084_379666f2b0_17
                        value_763 = _Cell(value_762)
                        _stmt_stack[-1].append(value_763)
                        def value_764(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_69140____943b8931d7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_765 = capture0.get()
                                value_766 = _Cell(value_765)
                                value_767 = capture1.get()
                                value_768 = _Cell(value_767)
                                value_769 = capture2.get()
                                value_770 = _Cell(value_769)
                                value_771 = capture3.get()
                                value_772 = _Cell(value_771)
                                value_773 = capture4.get()
                                value_774 = _Cell(value_773)
                                value_775 = capture5.get()
                                value_776 = _Cell(value_775)
                                value_777 = capture6.get()
                                value_778 = _Cell(value_777)
                                value_779 = capture7.get()
                                value_780 = _Cell(value_779)
                                value_781 = capture8.get()
                                value_782 = _storage._copy_1aae260824799b(value_781, True)
                                value_783 = _Cell(value_782)
                                return value_764(value_766, value_768, value_770, value_772, value_774, value_776, value_778, value_780, value_783)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_69140____943b8931d7, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_69140____943b8931d7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_784 = _roots.keep(value_764(value_747, value_749, value_751, value_753, value_755, value_757, value_759, value_761, value_763))
                        value_785 = _Cell(value_784)
                        _stmt_stack[-1].append(value_785)
                        value_786 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_744, value_745, value_785)
                        _stmt_stack[-1].append(value_786)
                        value_787 = _Cell(value_786)
                        _stmt_stack[-1].append(value_787)
                        value_788 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_742, value_743, value_787)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_789 = local_t2p_l10086_4273bea5c2_67
                        value_790 = _Cell(value_789)
                        _stmt_stack[-1].append(value_790)
                        value_791 = _Cell("_registerFactory")
                        _stmt_stack[-1].append(value_791)
                        value_792 = _Cell("_registerFactory")
                        _stmt_stack[-1].append(value_792)
                        value_793 = _Cell(2.0)
                        _stmt_stack[-1].append(value_793)
                        value_794 = local_t2p_l10083_3312007f5f_10
                        value_795 = _Cell(value_794)
                        _stmt_stack[-1].append(value_795)
                        value_796 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_796)
                        value_797 = _Cell(value_796)
                        _stmt_stack[-1].append(value_797)
                        value_798 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_798)
                        value_799 = _Cell(value_798)
                        _stmt_stack[-1].append(value_799)
                        value_800 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_800)
                        value_801 = _Cell(value_800)
                        _stmt_stack[-1].append(value_801)
                        value_802 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_802)
                        value_803 = _Cell(value_802)
                        _stmt_stack[-1].append(value_803)
                        value_804 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_804)
                        value_805 = _Cell(value_804)
                        _stmt_stack[-1].append(value_805)
                        value_806 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_806)
                        value_807 = _Cell(value_806)
                        _stmt_stack[-1].append(value_807)
                        value_808 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_808)
                        value_809 = _Cell(value_808)
                        _stmt_stack[-1].append(value_809)
                        value_810 = local_t2p_l10084_379666f2b0_17
                        value_811 = _Cell(value_810)
                        _stmt_stack[-1].append(value_811)
                        def value_812(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_69690____3d847f9953(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_813 = capture0.get()
                                value_814 = _Cell(value_813)
                                value_815 = capture1.get()
                                value_816 = _Cell(value_815)
                                value_817 = capture2.get()
                                value_818 = _Cell(value_817)
                                value_819 = capture3.get()
                                value_820 = _Cell(value_819)
                                value_821 = capture4.get()
                                value_822 = _Cell(value_821)
                                value_823 = capture5.get()
                                value_824 = _Cell(value_823)
                                value_825 = capture6.get()
                                value_826 = _Cell(value_825)
                                value_827 = capture7.get()
                                value_828 = _Cell(value_827)
                                value_829 = capture8.get()
                                value_830 = _storage._copy_1aae260824799b(value_829, True)
                                value_831 = _Cell(value_830)
                                return value_812(value_814, value_816, value_818, value_820, value_822, value_824, value_826, value_828, value_831)
                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_69690____3d847f9953, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_69690____3d847f9953), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_832 = _roots.keep(value_812(value_795, value_797, value_799, value_801, value_803, value_805, value_807, value_809, value_811))
                        value_833 = _Cell(value_832)
                        _stmt_stack[-1].append(value_833)
                        value_834 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_792, value_793, value_833)
                        _stmt_stack[-1].append(value_834)
                        value_835 = _Cell(value_834)
                        _stmt_stack[-1].append(value_835)
                        value_836 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_790, value_791, value_835)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_837 = local_t2p_l10086_4273bea5c2_67
                        value_838 = _Cell(value_837)
                        _stmt_stack[-1].append(value_838)
                        value_839 = _Cell("hostFace")
                        _stmt_stack[-1].append(value_839)
                        value_840 = _Cell("hostFace")
                        _stmt_stack[-1].append(value_840)
                        value_841 = _Cell(0.0)
                        _stmt_stack[-1].append(value_841)
                        value_842 = local_t2p_l10083_3312007f5f_10
                        value_843 = _Cell(value_842)
                        _stmt_stack[-1].append(value_843)
                        value_844 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_844)
                        value_845 = _Cell(value_844)
                        _stmt_stack[-1].append(value_845)
                        value_846 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_846)
                        value_847 = _Cell(value_846)
                        _stmt_stack[-1].append(value_847)
                        value_848 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_848)
                        value_849 = _Cell(value_848)
                        _stmt_stack[-1].append(value_849)
                        value_850 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_850)
                        value_851 = _Cell(value_850)
                        _stmt_stack[-1].append(value_851)
                        value_852 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_852)
                        value_853 = _Cell(value_852)
                        _stmt_stack[-1].append(value_853)
                        value_854 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_854)
                        value_855 = _Cell(value_854)
                        _stmt_stack[-1].append(value_855)
                        value_856 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_856)
                        value_857 = _Cell(value_856)
                        _stmt_stack[-1].append(value_857)
                        value_858 = local_t2p_l10084_379666f2b0_17
                        value_859 = _Cell(value_858)
                        _stmt_stack[-1].append(value_859)
                        def value_860(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_70521____5d3a5986fc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_861 = capture0.get()
                                value_862 = _Cell(value_861)
                                value_863 = capture1.get()
                                value_864 = _Cell(value_863)
                                value_865 = capture2.get()
                                value_866 = _Cell(value_865)
                                value_867 = capture3.get()
                                value_868 = _Cell(value_867)
                                value_869 = capture4.get()
                                value_870 = _Cell(value_869)
                                value_871 = capture5.get()
                                value_872 = _Cell(value_871)
                                value_873 = capture6.get()
                                value_874 = _Cell(value_873)
                                value_875 = capture7.get()
                                value_876 = _Cell(value_875)
                                value_877 = capture8.get()
                                value_878 = _storage._copy_1aae260824799b(value_877, True)
                                value_879 = _Cell(value_878)
                                return value_860(value_862, value_864, value_866, value_868, value_870, value_872, value_874, value_876, value_879)
                            return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_70521____5d3a5986fc, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_70521____5d3a5986fc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_880 = _roots.keep(value_860(value_843, value_845, value_847, value_849, value_851, value_853, value_855, value_857, value_859))
                        value_881 = _Cell(value_880)
                        _stmt_stack[-1].append(value_881)
                        value_882 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_840, value_841, value_881)
                        _stmt_stack[-1].append(value_882)
                        value_883 = _Cell(value_882)
                        _stmt_stack[-1].append(value_883)
                        value_884 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_838, value_839, value_883)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_885 = local_t2p_l10086_4273bea5c2_67
                        value_886 = _Cell(value_885)
                        _stmt_stack[-1].append(value_886)
                        value_887 = _Cell("rebuildRootBinding")
                        _stmt_stack[-1].append(value_887)
                        value_888 = _Cell("rebuildRootBinding")
                        _stmt_stack[-1].append(value_888)
                        value_889 = _Cell(0.0)
                        _stmt_stack[-1].append(value_889)
                        value_890 = local_t2p_l10083_3312007f5f_10
                        value_891 = _Cell(value_890)
                        _stmt_stack[-1].append(value_891)
                        value_892 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_892)
                        value_893 = _Cell(value_892)
                        _stmt_stack[-1].append(value_893)
                        value_894 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_894)
                        value_895 = _Cell(value_894)
                        _stmt_stack[-1].append(value_895)
                        value_896 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_896)
                        value_897 = _Cell(value_896)
                        _stmt_stack[-1].append(value_897)
                        value_898 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_898)
                        value_899 = _Cell(value_898)
                        _stmt_stack[-1].append(value_899)
                        value_900 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_900)
                        value_901 = _Cell(value_900)
                        _stmt_stack[-1].append(value_901)
                        value_902 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_902)
                        value_903 = _Cell(value_902)
                        _stmt_stack[-1].append(value_903)
                        value_904 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_904)
                        value_905 = _Cell(value_904)
                        _stmt_stack[-1].append(value_905)
                        value_906 = local_t2p_l10084_379666f2b0_17
                        value_907 = _Cell(value_906)
                        _stmt_stack[-1].append(value_907)
                        def value_908(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_71793____1d29bceb0a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_909 = capture0.get()
                                value_910 = _Cell(value_909)
                                value_911 = capture1.get()
                                value_912 = _Cell(value_911)
                                value_913 = capture2.get()
                                value_914 = _Cell(value_913)
                                value_915 = capture3.get()
                                value_916 = _Cell(value_915)
                                value_917 = capture4.get()
                                value_918 = _Cell(value_917)
                                value_919 = capture5.get()
                                value_920 = _Cell(value_919)
                                value_921 = capture6.get()
                                value_922 = _Cell(value_921)
                                value_923 = capture7.get()
                                value_924 = _Cell(value_923)
                                value_925 = capture8.get()
                                value_926 = _storage._copy_1aae260824799b(value_925, True)
                                value_927 = _Cell(value_926)
                                return value_908(value_910, value_912, value_914, value_916, value_918, value_920, value_922, value_924, value_927)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_71793____1d29bceb0a, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_71793____1d29bceb0a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_928 = _roots.keep(value_908(value_891, value_893, value_895, value_897, value_899, value_901, value_903, value_905, value_907))
                        value_929 = _Cell(value_928)
                        _stmt_stack[-1].append(value_929)
                        value_930 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_888, value_889, value_929)
                        _stmt_stack[-1].append(value_930)
                        value_931 = _Cell(value_930)
                        _stmt_stack[-1].append(value_931)
                        value_932 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_886, value_887, value_931)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_933 = local_t2p_l10086_4273bea5c2_67
                        value_934 = _Cell(value_933)
                        _stmt_stack[-1].append(value_934)
                        value_935 = _Cell("publishScopeRevision")
                        _stmt_stack[-1].append(value_935)
                        value_936 = _Cell("publishScopeRevision")
                        _stmt_stack[-1].append(value_936)
                        value_937 = _Cell(0.0)
                        _stmt_stack[-1].append(value_937)
                        value_938 = local_t2p_l10083_3312007f5f_10
                        value_939 = _Cell(value_938)
                        _stmt_stack[-1].append(value_939)
                        value_940 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_940)
                        value_941 = _Cell(value_940)
                        _stmt_stack[-1].append(value_941)
                        value_942 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_942)
                        value_943 = _Cell(value_942)
                        _stmt_stack[-1].append(value_943)
                        value_944 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_944)
                        value_945 = _Cell(value_944)
                        _stmt_stack[-1].append(value_945)
                        value_946 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_946)
                        value_947 = _Cell(value_946)
                        _stmt_stack[-1].append(value_947)
                        value_948 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_948)
                        value_949 = _Cell(value_948)
                        _stmt_stack[-1].append(value_949)
                        value_950 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_950)
                        value_951 = _Cell(value_950)
                        _stmt_stack[-1].append(value_951)
                        value_952 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_952)
                        value_953 = _Cell(value_952)
                        _stmt_stack[-1].append(value_953)
                        value_954 = local_t2p_l10084_379666f2b0_17
                        value_955 = _Cell(value_954)
                        _stmt_stack[-1].append(value_955)
                        def value_956(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_957 = capture0.get()
                                value_958 = _Cell(value_957)
                                value_959 = capture1.get()
                                value_960 = _Cell(value_959)
                                value_961 = capture2.get()
                                value_962 = _Cell(value_961)
                                value_963 = capture3.get()
                                value_964 = _Cell(value_963)
                                value_965 = capture4.get()
                                value_966 = _Cell(value_965)
                                value_967 = capture5.get()
                                value_968 = _Cell(value_967)
                                value_969 = capture6.get()
                                value_970 = _Cell(value_969)
                                value_971 = capture7.get()
                                value_972 = _Cell(value_971)
                                value_973 = capture8.get()
                                value_974 = _storage._copy_1aae260824799b(value_973, True)
                                value_975 = _Cell(value_974)
                                return value_956(value_958, value_960, value_962, value_964, value_966, value_968, value_970, value_972, value_975)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_976 = _roots.keep(value_956(value_939, value_941, value_943, value_945, value_947, value_949, value_951, value_953, value_955))
                        value_977 = _Cell(value_976)
                        _stmt_stack[-1].append(value_977)
                        value_978 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_936, value_937, value_977)
                        _stmt_stack[-1].append(value_978)
                        value_979 = _Cell(value_978)
                        _stmt_stack[-1].append(value_979)
                        value_980 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_934, value_935, value_979)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_981 = local_t2p_l10086_4273bea5c2_67
                        value_982 = _Cell(value_981)
                        _stmt_stack[-1].append(value_982)
                        value_983 = _Cell("resolveStore")
                        _stmt_stack[-1].append(value_983)
                        value_984 = _Cell("resolveStore")
                        _stmt_stack[-1].append(value_984)
                        value_985 = _Cell(2.0)
                        _stmt_stack[-1].append(value_985)
                        value_986 = local_t2p_l10083_3312007f5f_10
                        value_987 = _Cell(value_986)
                        _stmt_stack[-1].append(value_987)
                        value_988 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_988)
                        value_989 = _Cell(value_988)
                        _stmt_stack[-1].append(value_989)
                        value_990 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_990)
                        value_991 = _Cell(value_990)
                        _stmt_stack[-1].append(value_991)
                        value_992 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_992)
                        value_993 = _Cell(value_992)
                        _stmt_stack[-1].append(value_993)
                        value_994 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_994)
                        value_995 = _Cell(value_994)
                        _stmt_stack[-1].append(value_995)
                        value_996 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_996)
                        value_997 = _Cell(value_996)
                        _stmt_stack[-1].append(value_997)
                        value_998 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_998)
                        value_999 = _Cell(value_998)
                        _stmt_stack[-1].append(value_999)
                        value_1000 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_1000)
                        value_1001 = _Cell(value_1000)
                        _stmt_stack[-1].append(value_1001)
                        value_1002 = local_t2p_l10084_379666f2b0_17
                        value_1003 = _Cell(value_1002)
                        _stmt_stack[-1].append(value_1003)
                        def value_1004(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_72624____f865502964(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_1005 = capture0.get()
                                value_1006 = _Cell(value_1005)
                                value_1007 = capture1.get()
                                value_1008 = _Cell(value_1007)
                                value_1009 = capture2.get()
                                value_1010 = _Cell(value_1009)
                                value_1011 = capture3.get()
                                value_1012 = _Cell(value_1011)
                                value_1013 = capture4.get()
                                value_1014 = _Cell(value_1013)
                                value_1015 = capture5.get()
                                value_1016 = _Cell(value_1015)
                                value_1017 = capture6.get()
                                value_1018 = _Cell(value_1017)
                                value_1019 = capture7.get()
                                value_1020 = _Cell(value_1019)
                                value_1021 = capture8.get()
                                value_1022 = _storage._copy_1aae260824799b(value_1021, True)
                                value_1023 = _Cell(value_1022)
                                return value_1004(value_1006, value_1008, value_1010, value_1012, value_1014, value_1016, value_1018, value_1020, value_1023)
                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_72624____f865502964, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_72624____f865502964), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_1024 = _roots.keep(value_1004(value_987, value_989, value_991, value_993, value_995, value_997, value_999, value_1001, value_1003))
                        value_1025 = _Cell(value_1024)
                        _stmt_stack[-1].append(value_1025)
                        value_1026 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_984, value_985, value_1025)
                        _stmt_stack[-1].append(value_1026)
                        value_1027 = _Cell(value_1026)
                        _stmt_stack[-1].append(value_1027)
                        value_1028 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_982, value_983, value_1027)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1029 = local_t2p_l10086_4273bea5c2_67
                        value_1030 = _Cell(value_1029)
                        _stmt_stack[-1].append(value_1030)
                        value_1031 = _Cell("resolveFactoryStore")
                        _stmt_stack[-1].append(value_1031)
                        value_1032 = _Cell("resolveFactoryStore")
                        _stmt_stack[-1].append(value_1032)
                        value_1033 = _Cell(3.0)
                        _stmt_stack[-1].append(value_1033)
                        value_1034 = local_t2p_l10083_3312007f5f_10
                        value_1035 = _Cell(value_1034)
                        _stmt_stack[-1].append(value_1035)
                        value_1036 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_1036)
                        value_1037 = _Cell(value_1036)
                        _stmt_stack[-1].append(value_1037)
                        value_1038 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_1038)
                        value_1039 = _Cell(value_1038)
                        _stmt_stack[-1].append(value_1039)
                        value_1040 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_1040)
                        value_1041 = _Cell(value_1040)
                        _stmt_stack[-1].append(value_1041)
                        value_1042 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_1042)
                        value_1043 = _Cell(value_1042)
                        _stmt_stack[-1].append(value_1043)
                        value_1044 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_1044)
                        value_1045 = _Cell(value_1044)
                        _stmt_stack[-1].append(value_1045)
                        value_1046 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_1046)
                        value_1047 = _Cell(value_1046)
                        _stmt_stack[-1].append(value_1047)
                        value_1048 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_1048)
                        value_1049 = _Cell(value_1048)
                        _stmt_stack[-1].append(value_1049)
                        value_1050 = local_t2p_l10084_379666f2b0_17
                        value_1051 = _Cell(value_1050)
                        _stmt_stack[-1].append(value_1051)
                        def value_1052(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_73217____463d267f72(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_1053 = capture0.get()
                                value_1054 = _Cell(value_1053)
                                value_1055 = capture1.get()
                                value_1056 = _Cell(value_1055)
                                value_1057 = capture2.get()
                                value_1058 = _Cell(value_1057)
                                value_1059 = capture3.get()
                                value_1060 = _Cell(value_1059)
                                value_1061 = capture4.get()
                                value_1062 = _Cell(value_1061)
                                value_1063 = capture5.get()
                                value_1064 = _Cell(value_1063)
                                value_1065 = capture6.get()
                                value_1066 = _Cell(value_1065)
                                value_1067 = capture7.get()
                                value_1068 = _Cell(value_1067)
                                value_1069 = capture8.get()
                                value_1070 = _storage._copy_1aae260824799b(value_1069, True)
                                value_1071 = _Cell(value_1070)
                                return value_1052(value_1054, value_1056, value_1058, value_1060, value_1062, value_1064, value_1066, value_1068, value_1071)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_73217____463d267f72, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_73217____463d267f72), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_1072 = _roots.keep(value_1052(value_1035, value_1037, value_1039, value_1041, value_1043, value_1045, value_1047, value_1049, value_1051))
                        value_1073 = _Cell(value_1072)
                        _stmt_stack[-1].append(value_1073)
                        value_1074 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_1032, value_1033, value_1073)
                        _stmt_stack[-1].append(value_1074)
                        value_1075 = _Cell(value_1074)
                        _stmt_stack[-1].append(value_1075)
                        value_1076 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_1030, value_1031, value_1075)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1077 = local_t2p_l10086_4273bea5c2_67
                        value_1078 = _Cell(value_1077)
                        _stmt_stack[-1].append(value_1078)
                        value_1079 = _Cell("retainFactoryOccurrence")
                        _stmt_stack[-1].append(value_1079)
                        value_1080 = _Cell("retainFactoryOccurrence")
                        _stmt_stack[-1].append(value_1080)
                        value_1081 = _Cell(2.0)
                        _stmt_stack[-1].append(value_1081)
                        value_1082 = local_t2p_l10083_3312007f5f_10
                        value_1083 = _Cell(value_1082)
                        _stmt_stack[-1].append(value_1083)
                        value_1084 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_1084)
                        value_1085 = _Cell(value_1084)
                        _stmt_stack[-1].append(value_1085)
                        value_1086 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_1086)
                        value_1087 = _Cell(value_1086)
                        _stmt_stack[-1].append(value_1087)
                        value_1088 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_1088)
                        value_1089 = _Cell(value_1088)
                        _stmt_stack[-1].append(value_1089)
                        value_1090 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_1090)
                        value_1091 = _Cell(value_1090)
                        _stmt_stack[-1].append(value_1091)
                        value_1092 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_1092)
                        value_1093 = _Cell(value_1092)
                        _stmt_stack[-1].append(value_1093)
                        value_1094 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_1094)
                        value_1095 = _Cell(value_1094)
                        _stmt_stack[-1].append(value_1095)
                        value_1096 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_1096)
                        value_1097 = _Cell(value_1096)
                        _stmt_stack[-1].append(value_1097)
                        value_1098 = local_t2p_l10084_379666f2b0_17
                        value_1099 = _Cell(value_1098)
                        _stmt_stack[-1].append(value_1099)
                        def value_1100(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_74416____6e46995174(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_1101 = capture0.get()
                                value_1102 = _Cell(value_1101)
                                value_1103 = capture1.get()
                                value_1104 = _Cell(value_1103)
                                value_1105 = capture2.get()
                                value_1106 = _Cell(value_1105)
                                value_1107 = capture3.get()
                                value_1108 = _Cell(value_1107)
                                value_1109 = capture4.get()
                                value_1110 = _Cell(value_1109)
                                value_1111 = capture5.get()
                                value_1112 = _Cell(value_1111)
                                value_1113 = capture6.get()
                                value_1114 = _Cell(value_1113)
                                value_1115 = capture7.get()
                                value_1116 = _Cell(value_1115)
                                value_1117 = capture8.get()
                                value_1118 = _storage._copy_1aae260824799b(value_1117, True)
                                value_1119 = _Cell(value_1118)
                                return value_1100(value_1102, value_1104, value_1106, value_1108, value_1110, value_1112, value_1114, value_1116, value_1119)
                            return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_74416____6e46995174, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_74416____6e46995174), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_1120 = _roots.keep(value_1100(value_1083, value_1085, value_1087, value_1089, value_1091, value_1093, value_1095, value_1097, value_1099))
                        value_1121 = _Cell(value_1120)
                        _stmt_stack[-1].append(value_1121)
                        value_1122 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_1080, value_1081, value_1121)
                        _stmt_stack[-1].append(value_1122)
                        value_1123 = _Cell(value_1122)
                        _stmt_stack[-1].append(value_1123)
                        value_1124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_1078, value_1079, value_1123)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1125 = local_t2p_l10086_4273bea5c2_67
                        value_1126 = _Cell(value_1125)
                        _stmt_stack[-1].append(value_1126)
                        value_1127 = _Cell("releaseStoreScope")
                        _stmt_stack[-1].append(value_1127)
                        value_1128 = _Cell("releaseStoreScope")
                        _stmt_stack[-1].append(value_1128)
                        value_1129 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1129)
                        value_1130 = local_t2p_l10083_3312007f5f_10
                        value_1131 = _Cell(value_1130)
                        _stmt_stack[-1].append(value_1131)
                        value_1132 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_1132)
                        value_1133 = _Cell(value_1132)
                        _stmt_stack[-1].append(value_1133)
                        value_1134 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_1134)
                        value_1135 = _Cell(value_1134)
                        _stmt_stack[-1].append(value_1135)
                        value_1136 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_1136)
                        value_1137 = _Cell(value_1136)
                        _stmt_stack[-1].append(value_1137)
                        value_1138 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_1138)
                        value_1139 = _Cell(value_1138)
                        _stmt_stack[-1].append(value_1139)
                        value_1140 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_1140)
                        value_1141 = _Cell(value_1140)
                        _stmt_stack[-1].append(value_1141)
                        value_1142 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_1142)
                        value_1143 = _Cell(value_1142)
                        _stmt_stack[-1].append(value_1143)
                        value_1144 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_1144)
                        value_1145 = _Cell(value_1144)
                        _stmt_stack[-1].append(value_1145)
                        value_1146 = local_t2p_l10084_379666f2b0_17
                        value_1147 = _Cell(value_1146)
                        _stmt_stack[-1].append(value_1147)
                        def value_1148(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_74866____4ee5087d5a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_1149 = capture0.get()
                                value_1150 = _Cell(value_1149)
                                value_1151 = capture1.get()
                                value_1152 = _Cell(value_1151)
                                value_1153 = capture2.get()
                                value_1154 = _Cell(value_1153)
                                value_1155 = capture3.get()
                                value_1156 = _Cell(value_1155)
                                value_1157 = capture4.get()
                                value_1158 = _Cell(value_1157)
                                value_1159 = capture5.get()
                                value_1160 = _Cell(value_1159)
                                value_1161 = capture6.get()
                                value_1162 = _Cell(value_1161)
                                value_1163 = capture7.get()
                                value_1164 = _Cell(value_1163)
                                value_1165 = capture8.get()
                                value_1166 = _storage._copy_1aae260824799b(value_1165, True)
                                value_1167 = _Cell(value_1166)
                                return value_1148(value_1150, value_1152, value_1154, value_1156, value_1158, value_1160, value_1162, value_1164, value_1167)
                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_74866____4ee5087d5a, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_74866____4ee5087d5a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_1168 = _roots.keep(value_1148(value_1131, value_1133, value_1135, value_1137, value_1139, value_1141, value_1143, value_1145, value_1147))
                        value_1169 = _Cell(value_1168)
                        _stmt_stack[-1].append(value_1169)
                        value_1170 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_1128, value_1129, value_1169)
                        _stmt_stack[-1].append(value_1170)
                        value_1171 = _Cell(value_1170)
                        _stmt_stack[-1].append(value_1171)
                        value_1172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_1126, value_1127, value_1171)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1173 = local_t2p_l10086_4273bea5c2_67
                        value_1174 = _Cell(value_1173)
                        _stmt_stack[-1].append(value_1174)
                        value_1175 = _Cell("_acquire")
                        _stmt_stack[-1].append(value_1175)
                        value_1176 = _Cell("_acquire")
                        _stmt_stack[-1].append(value_1176)
                        value_1177 = _Cell(2.0)
                        _stmt_stack[-1].append(value_1177)
                        value_1178 = local_t2p_l10083_3312007f5f_10
                        value_1179 = _Cell(value_1178)
                        _stmt_stack[-1].append(value_1179)
                        value_1180 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_1180)
                        value_1181 = _Cell(value_1180)
                        _stmt_stack[-1].append(value_1181)
                        value_1182 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_1182)
                        value_1183 = _Cell(value_1182)
                        _stmt_stack[-1].append(value_1183)
                        value_1184 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_1184)
                        value_1185 = _Cell(value_1184)
                        _stmt_stack[-1].append(value_1185)
                        value_1186 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_1186)
                        value_1187 = _Cell(value_1186)
                        _stmt_stack[-1].append(value_1187)
                        value_1188 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_1188)
                        value_1189 = _Cell(value_1188)
                        _stmt_stack[-1].append(value_1189)
                        value_1190 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_1190)
                        value_1191 = _Cell(value_1190)
                        _stmt_stack[-1].append(value_1191)
                        value_1192 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_1192)
                        value_1193 = _Cell(value_1192)
                        _stmt_stack[-1].append(value_1193)
                        value_1194 = local_t2p_l10084_379666f2b0_17
                        value_1195 = _Cell(value_1194)
                        _stmt_stack[-1].append(value_1195)
                        def value_1196(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_75113____873278109a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_1197 = capture0.get()
                                value_1198 = _Cell(value_1197)
                                value_1199 = capture1.get()
                                value_1200 = _Cell(value_1199)
                                value_1201 = capture2.get()
                                value_1202 = _Cell(value_1201)
                                value_1203 = capture3.get()
                                value_1204 = _Cell(value_1203)
                                value_1205 = capture4.get()
                                value_1206 = _Cell(value_1205)
                                value_1207 = capture5.get()
                                value_1208 = _Cell(value_1207)
                                value_1209 = capture6.get()
                                value_1210 = _Cell(value_1209)
                                value_1211 = capture7.get()
                                value_1212 = _Cell(value_1211)
                                value_1213 = capture8.get()
                                value_1214 = _storage._copy_1aae260824799b(value_1213, True)
                                value_1215 = _Cell(value_1214)
                                return value_1196(value_1198, value_1200, value_1202, value_1204, value_1206, value_1208, value_1210, value_1212, value_1215)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_75113____873278109a, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_75113____873278109a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_1216 = _roots.keep(value_1196(value_1179, value_1181, value_1183, value_1185, value_1187, value_1189, value_1191, value_1193, value_1195))
                        value_1217 = _Cell(value_1216)
                        _stmt_stack[-1].append(value_1217)
                        value_1218 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_1176, value_1177, value_1217)
                        _stmt_stack[-1].append(value_1218)
                        value_1219 = _Cell(value_1218)
                        _stmt_stack[-1].append(value_1219)
                        value_1220 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_1174, value_1175, value_1219)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1221 = local_t2p_l10086_4273bea5c2_67
                        value_1222 = _Cell(value_1221)
                        _stmt_stack[-1].append(value_1222)
                        value_1223 = _Cell("_release")
                        _stmt_stack[-1].append(value_1223)
                        value_1224 = _Cell("_release")
                        _stmt_stack[-1].append(value_1224)
                        value_1225 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1225)
                        value_1226 = local_t2p_l10083_3312007f5f_10
                        value_1227 = _Cell(value_1226)
                        _stmt_stack[-1].append(value_1227)
                        value_1228 = local_t2p_l10076_d6d5ec7f0b_0.get()
                        _stmt_stack[-1].append(value_1228)
                        value_1229 = _Cell(value_1228)
                        _stmt_stack[-1].append(value_1229)
                        value_1230 = local_t2p_l10077_4f675884cd_1.get()
                        _stmt_stack[-1].append(value_1230)
                        value_1231 = _Cell(value_1230)
                        _stmt_stack[-1].append(value_1231)
                        value_1232 = local_t2p_l10078_2dfb27ed8f_2.get()
                        _stmt_stack[-1].append(value_1232)
                        value_1233 = _Cell(value_1232)
                        _stmt_stack[-1].append(value_1233)
                        value_1234 = local_t2p_l10079_98cf69adfd_3.get()
                        _stmt_stack[-1].append(value_1234)
                        value_1235 = _Cell(value_1234)
                        _stmt_stack[-1].append(value_1235)
                        value_1236 = local_t2p_l10080_b5911d4d76_4.get()
                        _stmt_stack[-1].append(value_1236)
                        value_1237 = _Cell(value_1236)
                        _stmt_stack[-1].append(value_1237)
                        value_1238 = local_t2p_l10081_82ea94d80c_5.get()
                        _stmt_stack[-1].append(value_1238)
                        value_1239 = _Cell(value_1238)
                        _stmt_stack[-1].append(value_1239)
                        value_1240 = local_t2p_l10082_6d71e667fb_6.get()
                        _stmt_stack[-1].append(value_1240)
                        value_1241 = _Cell(value_1240)
                        _stmt_stack[-1].append(value_1241)
                        value_1242 = local_t2p_l10084_379666f2b0_17
                        value_1243 = _Cell(value_1242)
                        _stmt_stack[-1].append(value_1243)
                        def value_1244(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                            def invoke(argument9, argument10):
                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_75274____881ed26211(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9), _Cell(argument10))
                            def clone():
                                value_1245 = capture0.get()
                                value_1246 = _Cell(value_1245)
                                value_1247 = capture1.get()
                                value_1248 = _Cell(value_1247)
                                value_1249 = capture2.get()
                                value_1250 = _Cell(value_1249)
                                value_1251 = capture3.get()
                                value_1252 = _Cell(value_1251)
                                value_1253 = capture4.get()
                                value_1254 = _Cell(value_1253)
                                value_1255 = capture5.get()
                                value_1256 = _Cell(value_1255)
                                value_1257 = capture6.get()
                                value_1258 = _Cell(value_1257)
                                value_1259 = capture7.get()
                                value_1260 = _Cell(value_1259)
                                value_1261 = capture8.get()
                                value_1262 = _storage._copy_1aae260824799b(value_1261, True)
                                value_1263 = _Cell(value_1262)
                                return value_1244(value_1246, value_1248, value_1250, value_1252, value_1254, value_1256, value_1258, value_1260, value_1263)
                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_75274____881ed26211, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_75274____881ed26211), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                        value_1264 = _roots.keep(value_1244(value_1227, value_1229, value_1231, value_1233, value_1235, value_1237, value_1239, value_1241, value_1243))
                        value_1265 = _Cell(value_1264)
                        _stmt_stack[-1].append(value_1265)
                        value_1266 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_1224, value_1225, value_1265)
                        _stmt_stack[-1].append(value_1266)
                        value_1267 = _Cell(value_1266)
                        _stmt_stack[-1].append(value_1267)
                        value_1268 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_1222, value_1223, value_1267)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1269 = local_t2p_l10083_3312007f5f_10
                        value_1270 = _Cell(value_1269)
                        _stmt_stack[-1].append(value_1270)
                        value_1271 = local_t2p_l10085_ce39502e35_62
                        value_1272 = _Cell(value_1271)
                        _stmt_stack[-1].append(value_1272)
                        value_1273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1270, value_1272)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1274 = local_t2p_l10085_ce39502e35_62
                    value_1275 = value_1274
                _roots.operands[0].append(value_1275)
                return value_1275
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_78307____4891688f94 = False
def fn_resource_0_mjs_t2p_call_78307____4891688f94(state, local_t2p_l10201_754fb86ca3_0, local_t2p_l10202_ec54185539_1, local_t2p_l10203_5f97ab85f9_2):
    "Generated function: fn_resource_0_mjs_t2p_call_78307____4891688f94"
    global _linked_fn_resource_0_mjs_t2p_call_78307____4891688f94, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_78307____4891688f94:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_78307____4891688f94 = True
    with state._heap.frame(state, (local_t2p_l10201_754fb86ca3_0, local_t2p_l10202_ec54185539_1, local_t2p_l10203_5f97ab85f9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10201_754fb86ca3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l10202_ec54185539_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l10203_5f97ab85f9_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_508c2b477129.fn_resource_0_mjs_t2p_method_78307____d03390ef1f(state, value_5, value_7, value_12)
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

_linked_fn_resource_0_mjs_t2p_fn_85749____bc3e0826ef = False
def fn_resource_0_mjs_t2p_fn_85749____bc3e0826ef(state, local_t2p_l10862_5b587ac6ae_0, local_t2p_l10863_f8c58c7ad6_1, local_t2p_l10864_891bc29ff8_2, local_t2p_l10865_b64fe3f9c9_3, local_t2p_l10866_cb149b2f82_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_85749____bc3e0826ef"
    global _linked_fn_resource_0_mjs_t2p_fn_85749____bc3e0826ef, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_fn_85749____bc3e0826ef:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_fn_85749____bc3e0826ef = True
    with state._heap.frame(state, (local_t2p_l10862_5b587ac6ae_0, local_t2p_l10863_f8c58c7ad6_1, local_t2p_l10864_891bc29ff8_2, local_t2p_l10865_b64fe3f9c9_3, local_t2p_l10866_cb149b2f82_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10863_f8c58c7ad6_1.get()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_86518____786fe8a46b = False
def fn_resource_0_mjs_t2p_fn_86518____786fe8a46b(state, local_t2p_l10994_3ade06e3a3_0, local_t2p_l10995_a3a10c0792_1, local_t2p_l10996_774c0705f7_2, local_t2p_l10997_cf94b3283d_3, local_t2p_l10998_4d31072661_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_86518____786fe8a46b"
    global _linked_fn_resource_0_mjs_t2p_fn_86518____786fe8a46b, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_86518____786fe8a46b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_86518____786fe8a46b = True
    with state._heap.frame(state, (local_t2p_l10994_3ade06e3a3_0, local_t2p_l10995_a3a10c0792_1, local_t2p_l10996_774c0705f7_2, local_t2p_l10997_cf94b3283d_3, local_t2p_l10998_4d31072661_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l10995_a3a10c0792_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l10999_54fbb2e947_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l10999_54fbb2e947_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l10999_54fbb2e947_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "unmount"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l11000_8b9b28fcc3_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l11000_8b9b28fcc3_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l10999_54fbb2e947_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l11000_8b9b28fcc3_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l11001_e16a07c699_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l11001_e16a07c699_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l11001_e16a07c699_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l10999_54fbb2e947_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l11000_8b9b28fcc3_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = _Vector([], 0)
                            local_t2p_l11002_0d93c3f0f6_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l11002_0d93c3f0f6_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_33)
                    _stmt_stack[-1].append(value_34)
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
