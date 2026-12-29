# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_chunk_react_virtual_mjs_t2p_module_depen_bf9ab13dac(state):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_depen_bf9ab13dac"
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

def fn_chunk_react_virtual_mjs_t2p_module_impor_a8ae053210(state):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_impor_a8ae053210"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l11_3de17e38ad_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l11_3de17e38ad_1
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_930____bdd5495a7f = False
def fn_chunk_react_virtual_mjs_t2p_fn_930____bdd5495a7f(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, local_t2p_l132_5f21fb8a24_5, local_t2p_l133_93c8fd8dd5_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_930____bdd5495a7f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_930____bdd5495a7f, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_aeda36f2ade4, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e68ed830658d, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_930____bdd5495a7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_930____bdd5495a7f = True
    with state._heap.frame(state, (local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, local_t2p_l132_5f21fb8a24_5, local_t2p_l133_93c8fd8dd5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("memoizedFunction")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l134_a802cd0be7_10 = value_10
                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l134_a802cd0be7_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("deps")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l135_096085a258_19 = value_19
                _roots.scopes[-1].append(local_t2p_l135_096085a258_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("result")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l136_ae846fa7aa_23 = value_23
                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("isInitial")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l137_81d478ef98_27 = value_27
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l134_a802cd0be7_10
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("memoizedFunction")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(0.0)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("function memoizedFunction(){const newDeps=getDeps();if(!(newDeps.length!==deps.length||newDeps.some((dep,index)=>deps[index]!==dep)))return result;deps=newDeps;result=fn(...newDeps);if((opts==null?void 0:opts.onChange)&&!(isInitial&&opts.skipInitialOnChange))opts.onChange(result);isInitial=false;return result}")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l131_8161343142_4.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l132_5f21fb8a24_5.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l133_93c8fd8dd5_6.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l135_096085a258_19
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l136_ae846fa7aa_23
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l137_81d478ef98_27
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6, argument7, argument8, argument9):
                        return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                        value_57 = _Cell(value_56)
                        value_58 = capture3.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture4.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture5.get()
                        value_63 = _Cell(value_62)
                        return value_48(value_51, value_54, value_57, value_59, value_61, value_63)
                    return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_64 = _roots.keep(value_48(value_37, value_39, value_41, value_43, value_45, value_47))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_31, value_32, value_33, value_34, value_35, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_30, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l135_096085a258_19
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l133_93c8fd8dd5_6.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("initialDeps")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l138_ca7e7b6362_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = local_t2p_l138_ca7e7b6362_74
                    value_77 = value_76.tag
                    value_78 = value_77 == 0
                    value_79 = value_78
                    if not value_78:
                        value_80 = local_t2p_l138_ca7e7b6362_74
                        value_81 = value_80.tag
                        value_82 = value_81 == 1
                        value_79 = value_82
                    if value_79:
                        with _roots.heap.scope_context:
                            try:
                                value_84 = _Vector([], 0)
                                local_t2p_l139_5521bc3a57_84 = _roots.bind(_Cell(value_84))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_86 = _roots.keep(local_t2p_l139_5521bc3a57_84)
                            value_87 = value_86
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_88)
                        _stmt_stack[-1].append(value_89)
                        value_83 = value_89
                    else:
                        value_90 = local_t2p_l138_ca7e7b6362_74
                        value_83 = value_90
                    value_91 = _roots.keep(value_83)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l136_ae846fa7aa_23
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l137_81d478ef98_27
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = True
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_105 = local_t2p_l134_a802cd0be7_10
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("memoizedFunction")
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_106, value_107)
                        _stmt_stack[-1].append(value_108)
                        local_t2p_l140_e536a2cffc_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_108)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_110 = "updateDeps"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        local_t2p_l141_870182163f_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l141_870182163f_111)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_113 = _Cell("")
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(1.0)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell("newDeps=>{deps=newDeps}")
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(True)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l135_096085a258_19
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            def value_120(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_121 = capture0.get()
                                    value_122 = _Cell(value_121)
                                    return value_120(value_122)
                                return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1360____7932048aa1), (state, capture0,))
                            value_123 = _roots.keep(value_120(value_119))
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_113, value_114, value_115, value_116, value_117, value_124)
                            _stmt_stack[-1].append(value_125)
                            local_t2p_l142_7614050236_125 = value_125
                            _roots.scopes[-1].append(local_t2p_l142_7614050236_125)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_127 = local_t2p_l140_e536a2cffc_108
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = local_t2p_l141_870182163f_111
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l142_7614050236_125
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(True)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_128, value_130, value_132, value_133)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_135 = local_t2p_l142_7614050236_125
                        value_136 = value_135
                    value_137 = _roots.keep(value_136)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_138 = local_t2p_l134_a802cd0be7_10
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                _stmt_stack[-1].append(value_140)
                _roots.operands[0].append(value_140)
                return value_140
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_141)
                return value_141
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_31410____978e4864aa = False
def fn_chunk_react_virtual_mjs_t2p_fn_31410____978e4864aa(state, local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1, local_t2p_l186_9ff616a9ae_2, local_t2p_l187_a8ac76b31e_3, local_t2p_l188_42f5e9db0d_4, local_t2p_l189_8a5c294126_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_31410____978e4864aa"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_31410____978e4864aa, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_31410____978e4864aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_31410____978e4864aa = True
    with state._heap.frame(state, (local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1, local_t2p_l186_9ff616a9ae_2, local_t2p_l187_a8ac76b31e_3, local_t2p_l188_42f5e9db0d_4, local_t2p_l189_8a5c294126_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l189_8a5c294126_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l185_cf50a3ed13_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l184_b59a86a168_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Lt")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_8, value_14, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_30587____2101d8ee8e = False
def fn_chunk_react_virtual_mjs_t2p_fn_30587____2101d8ee8e(state, local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, local_t2p_l208_22c452a454_2, local_t2p_l209_724b6680cc_3, local_t2p_l210_0f00f135c2_4, local_t2p_l211_804722c2e7_5, local_t2p_l212_c44a312e45_6, local_t2p_l213_82c75efeee_7, local_t2p_l214_0cab2ba1c0_8, local_t2p_l215_d22d0faa12_9, local_t2p_l216_8c17a7d239_10):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_30587____2101d8ee8e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_30587____2101d8ee8e, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_4e31027b0653, unit_51fda80c043a, unit_7ec2e00a4d29, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_30587____2101d8ee8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_30587____2101d8ee8e = True
    with state._heap.frame(state, (local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, local_t2p_l208_22c452a454_2, local_t2p_l209_724b6680cc_3, local_t2p_l210_0f00f135c2_4, local_t2p_l211_804722c2e7_5, local_t2p_l212_c44a312e45_6, local_t2p_l213_82c75efeee_7, local_t2p_l214_0cab2ba1c0_8, local_t2p_l215_d22d0faa12_9, local_t2p_l216_8c17a7d239_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l217_b4ca42f6f8_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("getStart")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l218_d0778f7314_18 = value_18
                _roots.scopes[-1].append(local_t2p_l218_d0778f7314_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("startIndex")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l219_02df5149c4_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("endIndex")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l220_e44eb8cb0e_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l217_b4ca42f6f8_14.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l212_c44a312e45_6.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("length")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = 1.0
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSubtract_364052____907cf2c74e(state, value_34, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l212_c44a312e45_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("length")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l215_d22d0faa12_9.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("Le")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_45, value_47, value_48)
                value_50 = value_49
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_52)
                if value_53:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_54)
                                local_t2p_l221_d6c300ab65_54 = value_54
                                _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_54)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l221_d6c300ab65_54
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell("startIndex")
                                _stmt_stack[-1].append(value_58)
                                value_59 = 0.0
                                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_57, value_58, value_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l221_d6c300ab65_54
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell("endIndex")
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l217_b4ca42f6f8_14.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_64, value_65, value_69)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_71 = local_t2p_l221_d6c300ab65_54
                            value_72 = value_71
                        _roots.operands[0].append(value_72)
                        return value_72
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l215_d22d0faa12_9.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = 1.0
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_74, value_77)
                        value_79 = value_78
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l222_6f0d581dde_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l222_6f0d581dde_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_83)
                    if value_84:
                        value_86 = local_t2p_l216_8c17a7d239_10.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_87, value_89)
                        value_91 = not (value_90)
                        value_92 = value_91
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
                        _stmt_stack[-1].append(value_93)
                        value_85 = value_93
                    else:
                        value_94 = local_t2p_l222_6f0d581dde_80
                        value_85 = value_94
                    value_95 = _roots.keep(value_85)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_96)
                if value_97:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_98 = _Cell("startIndex2")
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(False)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_98, value_99)
                            _stmt_stack[-1].append(value_100)
                            local_t2p_l223_5ab93ccfa9_100 = value_100
                            _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_100)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_102 = _Cell("endIndex2")
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(True)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                            _stmt_stack[-1].append(value_104)
                            local_t2p_l224_cf6aece5de_104 = _roots.bind(_Cell(value_104))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_106 = _Cell("limit")
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(False)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                            _stmt_stack[-1].append(value_108)
                            local_t2p_l225_a8efe57cb0_108 = value_108
                            _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_108)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_110 = local_t2p_l223_5ab93ccfa9_100
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l207_f203ca8f52_1.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l216_8c17a7d239_10.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l217_b4ca42f6f8_14.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l214_0cab2ba1c0_8.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _roots.keep(_Vector([value_119, value_123, value_125], 3))
                                    local_t2p_l226_6c9e9c148d_126 = _roots.bind(_Cell(value_126))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_128 = _roots.keep(local_t2p_l226_6c9e9c148d_126)
                                value_129 = value_128
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell("findNearestBinarySearchFlat")
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(True)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_115, value_117, value_130, value_131, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_111, value_134)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_136 = local_t2p_l224_cf6aece5de_104.get()
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l223_5ab93ccfa9_100
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_137, value_141)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_143 = local_t2p_l225_a8efe57cb0_108
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l214_0cab2ba1c0_8.get()
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l213_82c75efeee_7.get()
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_146, value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_150)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_152 = local_t2p_l224_cf6aece5de_104.get()
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = _Cell(value_152)
                                            _stmt_stack[-1].append(value_153)
                                            value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                                            _stmt_stack[-1].append(value_154)
                                            value_155 = _Cell(value_154)
                                            _stmt_stack[-1].append(value_155)
                                            value_156 = local_t2p_l217_b4ca42f6f8_14.get()
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = _Cell(value_156)
                                            _stmt_stack[-1].append(value_157)
                                            value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                                            _stmt_stack[-1].append(value_158)
                                            value_159 = _Cell(value_158)
                                            _stmt_stack[-1].append(value_159)
                                            value_160 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_155, value_159, value_160)
                                            value_162 = value_161
                                            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                                            _stmt_stack[-1].append(value_163)
                                            local_t2p_l227_2d4d13c241_163 = value_163
                                            _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_163)
                                        value_165 = local_t2p_l227_2d4d13c241_163
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_166)
                                        if value_167:
                                            value_169 = local_t2p_l216_8c17a7d239_10.get()
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = _Cell(value_169)
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = local_t2p_l224_cf6aece5de_104.get()
                                            _stmt_stack[-1].append(value_171)
                                            value_172 = _Cell(value_171)
                                            _stmt_stack[-1].append(value_172)
                                            value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = _Cell(value_173)
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = 2.0
                                            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_175,))
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = _Cell(value_176)
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsMultiply_364289____e8aaadae44(state, value_174, value_177)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = _Cell(value_178)
                                            _stmt_stack[-1].append(value_179)
                                            value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_170, value_179)
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = _Cell(value_180)
                                            _stmt_stack[-1].append(value_181)
                                            value_182 = local_t2p_l216_8c17a7d239_10.get()
                                            _stmt_stack[-1].append(value_182)
                                            value_183 = _Cell(value_182)
                                            _stmt_stack[-1].append(value_183)
                                            value_184 = local_t2p_l224_cf6aece5de_104.get()
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = _Cell(value_184)
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                            _stmt_stack[-1].append(value_186)
                                            value_187 = _Cell(value_186)
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = 2.0
                                            value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_188,))
                                            _stmt_stack[-1].append(value_189)
                                            value_190 = _Cell(value_189)
                                            _stmt_stack[-1].append(value_190)
                                            value_191 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsMultiply_364289____e8aaadae44(state, value_187, value_190)
                                            _stmt_stack[-1].append(value_191)
                                            value_192 = _Cell(value_191)
                                            _stmt_stack[-1].append(value_192)
                                            value_193 = 1.0
                                            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_193,))
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = _Cell(value_194)
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_192, value_195)
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = _Cell(value_196)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_183, value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = _Cell(value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_181, value_199)
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = _Cell(value_200)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = local_t2p_l225_a8efe57cb0_108
                                            value_203 = _Cell(value_202)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = _Cell(value_204)
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_201, value_205, value_206)
                                            value_208 = value_207
                                            value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_208,))
                                            _stmt_stack[-1].append(value_209)
                                            value_168 = value_209
                                        else:
                                            value_210 = local_t2p_l227_2d4d13c241_163
                                            value_168 = value_210
                                        value_211 = _roots.keep(value_168)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_212)
                                    value_214 = value_213
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_214:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        def value_215():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_216 = local_t2p_l224_cf6aece5de_104.get()
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _Cell(value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = _Cell("endIndex2")
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_217, value_218)
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToNumeric_155146____68cc8367a6(state, value_220)
                                                    _stmt_stack[-1].append(value_221)
                                                    local_t2p_l228_6a7fb1bc94_221 = value_221
                                                    _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_221)
                                                with _roots.heap.statement_context:
                                                    value_223 = local_t2p_l228_6a7fb1bc94_221
                                                    value_224 = _Cell(value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumericStep_156341____ce6a4a83f1(state, value_224, value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    local_t2p_l229_5aaa784563_226 = value_226
                                                    _roots.scopes[-1].append(local_t2p_l229_5aaa784563_226)
                                                with _roots.heap.statement_context:
                                                    value_228 = local_t2p_l224_cf6aece5de_104.get()
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = _Cell(value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = local_t2p_l229_5aaa784563_226
                                                    value_231 = _Cell(value_230)
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_229, value_231)
                                                value_233 = local_t2p_l228_6a7fb1bc94_221
                                                value_234 = value_233
                                            return value_234
                                        value_235 = _roots.keep(value_215())
                                    except (_Return, _Thrown) as _stmt_error:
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
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_236 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_236)
                                    local_t2p_l230_8e22a7c75d_236 = value_236
                                    _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_236)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_238 = local_t2p_l230_8e22a7c75d_236
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell("startIndex")
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = local_t2p_l223_5ab93ccfa9_100
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell(value_243)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_239, value_240, value_244)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_246 = local_t2p_l230_8e22a7c75d_236
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell("endIndex")
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = local_t2p_l224_cf6aece5de_104.get()
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_247, value_248, value_252)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_254 = local_t2p_l230_8e22a7c75d_236
                                value_255 = value_254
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
                value_256 = local_t2p_l218_d0778f7314_18
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell("getStart")
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(1.0)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell("index=>measurements[index].start")
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(False)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(True)
                _stmt_stack[-1].append(value_262)
                value_263 = local_t2p_l212_c44a312e45_6.get()
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                def value_265(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_266 = capture0.get()
                        value_267 = _storage._copy_e18b50ad06c684(value_266, True)
                        value_268 = _Cell(value_267)
                        return value_265(value_268)
                    return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4), (state, capture0,))
                value_269 = _roots.keep(value_265(value_264))
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_258, value_259, value_260, value_261, value_262, value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_257, value_272)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_274 = local_t2p_l219_02df5149c4_22.get()
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = local_t2p_l206_5d7f623191_0.get()
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_280)
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_282 = 0.0
                        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_282,))
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = local_t2p_l217_b4ca42f6f8_14.get()
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = local_t2p_l218_d0778f7314_18
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = local_t2p_l214_0cab2ba1c0_8.get()
                        _stmt_stack[-1].append(value_293)
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _roots.keep(_Vector([value_284, value_288, value_292, value_294], 4))
                        local_t2p_l231_a364d5672e_295 = _roots.bind(_Cell(value_295))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_297 = _roots.keep(local_t2p_l231_a364d5672e_295)
                    value_298 = value_297
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell("findNearestBinarySearch")
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell(True)
                _stmt_stack[-1].append(value_301)
                value_302 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_279, value_281, value_299, value_300, value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_275, value_303)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_305 = local_t2p_l220_e44eb8cb0e_26.get()
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = local_t2p_l219_02df5149c4_22.get()
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_306, value_310)
            except (_Return, _Thrown) as _stmt_error:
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
                value_312 = local_t2p_l215_d22d0faa12_9.get()
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = 1.0
                value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_314,))
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_313, value_316)
                value_318 = value_317
                value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_318,))
                _stmt_stack[-1].append(value_319)
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_320)
                if value_321:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_322 = local_t2p_l220_e44eb8cb0e_26.get()
                                        _stmt_stack[-1].append(value_322)
                                        value_323 = _Cell(value_322)
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323)
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = _Cell(value_324)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = local_t2p_l217_b4ca42f6f8_14.get()
                                        _stmt_stack[-1].append(value_326)
                                        value_327 = _Cell(value_326)
                                        _stmt_stack[-1].append(value_327)
                                        value_328 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_327)
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = _Cell(value_328)
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = _Cell("Lt")
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_325, value_329, value_330)
                                        value_332 = value_331
                                        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_332,))
                                        _stmt_stack[-1].append(value_333)
                                        local_t2p_l232_30d45adcf1_333 = value_333
                                        _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_333)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_335 = local_t2p_l232_30d45adcf1_333
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_336)
                                    if value_337:
                                        value_339 = local_t2p_l212_c44a312e45_6.get()
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = _Cell(value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = local_t2p_l220_e44eb8cb0e_26.get()
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = _Cell(value_341)
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = _Cell(value_343)
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_340, value_344)
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = _Cell(value_345)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = _Cell("end")
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_346, value_347)
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = _Cell(value_348)
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = local_t2p_l214_0cab2ba1c0_8.get()
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _Cell(value_350)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = local_t2p_l213_82c75efeee_7.get()
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _Cell(value_352)
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_351, value_353)
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _Cell(value_354)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = _Cell("Lt")
                                        _stmt_stack[-1].append(value_356)
                                        value_357 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_349, value_355, value_356)
                                        value_358 = value_357
                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_358,))
                                        _stmt_stack[-1].append(value_359)
                                        value_338 = value_359
                                    else:
                                        value_360 = local_t2p_l232_30d45adcf1_333
                                        value_338 = value_360
                                    value_361 = _roots.keep(value_338)
                                value_362 = _Cell(value_361)
                                _stmt_stack[-1].append(value_362)
                                value_363 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_362)
                                value_364 = value_363
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_364:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_365 = local_t2p_l220_e44eb8cb0e_26.get()
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = _Cell(value_365)
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = _Cell("endIndex")
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_366, value_367)
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = _Cell(value_368)
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToNumeric_155146____68cc8367a6(state, value_369)
                                            _stmt_stack[-1].append(value_370)
                                            local_t2p_l233_e0ea624ee3_370 = value_370
                                            _roots.scopes[-1].append(local_t2p_l233_e0ea624ee3_370)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_372 = local_t2p_l233_e0ea624ee3_370
                                            value_373 = _Cell(value_372)
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumericStep_156341____ce6a4a83f1(state, value_373, value_374)
                                            _stmt_stack[-1].append(value_375)
                                            local_t2p_l234_99f8724dff_375 = value_375
                                            _roots.scopes[-1].append(local_t2p_l234_99f8724dff_375)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_377 = local_t2p_l220_e44eb8cb0e_26.get()
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = _Cell(value_377)
                                            _stmt_stack[-1].append(value_378)
                                            value_379 = local_t2p_l234_99f8724dff_375
                                            value_380 = _Cell(value_379)
                                            _stmt_stack[-1].append(value_380)
                                            value_381 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_378, value_380)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_382 = local_t2p_l233_e0ea624ee3_370
                                        value_383 = value_382
                                except (_Return, _Thrown) as _stmt_error:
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
                else:
                    with _roots.heap.statement_context:
                        value_384 = local_t2p_l215_d22d0faa12_9.get()
                        _stmt_stack[-1].append(value_384)
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = 1.0
                        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_386,))
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell("Gt")
                        _stmt_stack[-1].append(value_389)
                        value_390 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_385, value_388, value_389)
                        value_391 = value_390
                        value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_391,))
                        _stmt_stack[-1].append(value_392)
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_393)
                        if value_394:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_395 = _Cell("endPerLane")
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = _Cell(False)
                                    _stmt_stack[-1].append(value_396)
                                    value_397 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_395, value_396)
                                    _stmt_stack[-1].append(value_397)
                                    local_t2p_l235_26c22d455c_397 = _roots.bind(_Cell(value_397))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_399 = _Cell("startPerLane")
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = _Cell(False)
                                    _stmt_stack[-1].append(value_400)
                                    value_401 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_399, value_400)
                                    _stmt_stack[-1].append(value_401)
                                    local_t2p_l236_fe30b3e5b5_401 = _roots.bind(_Cell(value_401))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_403 = local_t2p_l235_26c22d455c_397.get()
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_405 = _Cell("Array")
                                            _stmt_stack[-1].append(value_405)
                                            value_406 = _Cell(True)
                                            _stmt_stack[-1].append(value_406)
                                            value_407 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_405, value_406)
                                            _stmt_stack[-1].append(value_407)
                                            value_408 = _Cell(value_407)
                                            _stmt_stack[-1].append(value_408)
                                            value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_409)
                                            value_410 = _Cell(value_409)
                                            _stmt_stack[-1].append(value_410)
                                            def value_411():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_412 = local_t2p_l215_d22d0faa12_9.get()
                                                        value_413 = _Cell(value_412)
                                                        value_414 = _Vector([value_413], 1)
                                                        local_t2p_l237_c486ecb3d7_414 = _roots.bind(_Cell(value_414))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_416 = _roots.keep(local_t2p_l237_c486ecb3d7_414)
                                                    value_417 = value_416
                                                return value_417
                                            value_418 = _roots.keep(value_411())
                                            value_419 = _Cell(value_418)
                                            _stmt_stack[-1].append(value_419)
                                            value_420 = _Cell("Array")
                                            _stmt_stack[-1].append(value_420)
                                            value_421 = _Cell(True)
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_408, value_410, value_419, value_420, value_421)
                                            _stmt_stack[-1].append(value_422)
                                            local_t2p_l238_82cc8a8f4f_422 = value_422
                                            _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_422)
                                        _stmt_stack.append([])
                                        try:
                                            value_424 = local_t2p_l238_82cc8a8f4f_422
                                            value_425 = _Cell(value_424)
                                            _stmt_stack[-1].append(value_425)
                                            value_426 = "fill"
                                            value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_426,))
                                            _stmt_stack[-1].append(value_427)
                                            value_428 = _Cell(value_427)
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_425, value_428)
                                            _stmt_stack[-1].append(value_429)
                                            local_t2p_l239_4a1fc9c484_429 = value_429
                                            _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_429)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_431 = local_t2p_l238_82cc8a8f4f_422
                                            value_432 = _Cell(value_431)
                                            _stmt_stack[-1].append(value_432)
                                            value_433 = local_t2p_l239_4a1fc9c484_429
                                            value_434 = _Cell(value_433)
                                            _stmt_stack[-1].append(value_434)
                                            value_435 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_432, value_434)
                                            _stmt_stack[-1].append(value_435)
                                            local_t2p_l240_b2de68daa3_435 = value_435
                                            _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_435)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_437 = local_t2p_l240_b2de68daa3_435
                                        value_438 = _Cell(value_437)
                                        _stmt_stack[-1].append(value_438)
                                        value_439 = local_t2p_l238_82cc8a8f4f_422
                                        value_440 = _Cell(value_439)
                                        _stmt_stack[-1].append(value_440)
                                        value_441 = local_t2p_l239_4a1fc9c484_429
                                        value_442 = _Cell(value_441)
                                        _stmt_stack[-1].append(value_442)
                                        def value_443():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_444 = 0.0
                                                    value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_444,))
                                                    value_446 = _Cell(value_445)
                                                    value_447 = _Vector([value_446], 1)
                                                    local_t2p_l241_ea025e53d8_447 = _roots.bind(_Cell(value_447))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_449 = _roots.keep(local_t2p_l241_ea025e53d8_447)
                                                value_450 = value_449
                                            return value_450
                                        value_451 = _roots.keep(value_443())
                                        value_452 = _Cell(value_451)
                                        _stmt_stack[-1].append(value_452)
                                        value_453 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_438, value_440, value_442, value_452)
                                        _stmt_stack[-1].append(value_453)
                                        value_454 = value_453
                                    value_455 = _Cell(value_454)
                                    _stmt_stack[-1].append(value_455)
                                    value_456 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_404, value_455)
                                with _roots.heap.statement_context:
                                    while True:
                                        with _roots.heap.statement_context:
                                            def value_457():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_458 = local_t2p_l220_e44eb8cb0e_26.get()
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = _Cell(value_458)
                                                        _stmt_stack[-1].append(value_459)
                                                        value_460 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_459)
                                                        _stmt_stack[-1].append(value_460)
                                                        value_461 = _Cell(value_460)
                                                        _stmt_stack[-1].append(value_461)
                                                        value_462 = local_t2p_l217_b4ca42f6f8_14.get()
                                                        _stmt_stack[-1].append(value_462)
                                                        value_463 = _Cell(value_462)
                                                        _stmt_stack[-1].append(value_463)
                                                        value_464 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_463)
                                                        _stmt_stack[-1].append(value_464)
                                                        value_465 = _Cell(value_464)
                                                        _stmt_stack[-1].append(value_465)
                                                        value_466 = _Cell("Lt")
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_461, value_465, value_466)
                                                        value_468 = value_467
                                                        value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_468,))
                                                        _stmt_stack[-1].append(value_469)
                                                        local_t2p_l242_b6edf2537f_469 = value_469
                                                        _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_469)
                                                    value_471 = local_t2p_l242_b6edf2537f_469
                                                    value_472 = _Cell(value_471)
                                                    _stmt_stack[-1].append(value_472)
                                                    value_473 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_472)
                                                    if value_473:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_475 = local_t2p_l235_26c22d455c_397.get()
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = _Cell(value_475)
                                                                _stmt_stack[-1].append(value_476)
                                                                value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476)
                                                                _stmt_stack[-1].append(value_477)
                                                                local_t2p_l243_ca8ea9adc4_477 = value_477
                                                                _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_477)
                                                            with _roots.heap.statement_context:
                                                                value_479 = local_t2p_l243_ca8ea9adc4_477
                                                                value_480 = _Cell(value_479)
                                                                _stmt_stack[-1].append(value_480)
                                                                value_481 = "some"
                                                                value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_481,))
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = _Cell(value_482)
                                                                _stmt_stack[-1].append(value_483)
                                                                value_484 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_480, value_483)
                                                                _stmt_stack[-1].append(value_484)
                                                                local_t2p_l244_a1c0e986e2_484 = value_484
                                                                _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_484)
                                                            with _roots.heap.statement_context:
                                                                value_486 = local_t2p_l243_ca8ea9adc4_477
                                                                value_487 = _Cell(value_486)
                                                                _stmt_stack[-1].append(value_487)
                                                                value_488 = local_t2p_l244_a1c0e986e2_484
                                                                value_489 = _Cell(value_488)
                                                                _stmt_stack[-1].append(value_489)
                                                                value_490 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_487, value_489)
                                                                _stmt_stack[-1].append(value_490)
                                                                local_t2p_l245_2dbae27358_490 = value_490
                                                                _roots.scopes[-1].append(local_t2p_l245_2dbae27358_490)
                                                            value_492 = local_t2p_l245_2dbae27358_490
                                                            value_493 = _Cell(value_492)
                                                            _stmt_stack[-1].append(value_493)
                                                            value_494 = local_t2p_l243_ca8ea9adc4_477
                                                            value_495 = _Cell(value_494)
                                                            _stmt_stack[-1].append(value_495)
                                                            value_496 = local_t2p_l244_a1c0e986e2_484
                                                            value_497 = _Cell(value_496)
                                                            _stmt_stack[-1].append(value_497)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_498 = _Cell("")
                                                                    _stmt_stack[-1].append(value_498)
                                                                    value_499 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_499)
                                                                    value_500 = _Cell("pos=>pos<scrollOffset+outerSize")
                                                                    _stmt_stack[-1].append(value_500)
                                                                    value_501 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_501)
                                                                    value_502 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_502)
                                                                    value_503 = local_t2p_l213_82c75efeee_7.get()
                                                                    _stmt_stack[-1].append(value_503)
                                                                    value_504 = _Cell(value_503)
                                                                    _stmt_stack[-1].append(value_504)
                                                                    value_505 = local_t2p_l214_0cab2ba1c0_8.get()
                                                                    _stmt_stack[-1].append(value_505)
                                                                    value_506 = _Cell(value_505)
                                                                    _stmt_stack[-1].append(value_506)
                                                                    def value_507(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_508 = capture0.get()
                                                                            value_509 = _storage._copy_e18b50ad06c684(value_508, True)
                                                                            value_510 = _Cell(value_509)
                                                                            value_511 = capture1.get()
                                                                            value_512 = _storage._copy_e18b50ad06c684(value_511, True)
                                                                            value_513 = _Cell(value_512)
                                                                            return value_507(value_510, value_513)
                                                                        return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_31410___356ca72e64), (state, capture0, capture1,))
                                                                    value_514 = _roots.keep(value_507(value_504, value_506))
                                                                    value_515 = _Cell(value_514)
                                                                    _stmt_stack[-1].append(value_515)
                                                                    value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_498, value_499, value_500, value_501, value_502, value_515)
                                                                    _stmt_stack[-1].append(value_516)
                                                                    value_517 = _Cell(value_516)
                                                                    _stmt_stack[-1].append(value_517)
                                                                    value_518 = _roots.keep(_Vector([value_517], 1))
                                                                    local_t2p_l246_0cb76d6b74_518 = _roots.bind(_Cell(value_518))
                                                                value_520 = _roots.keep(local_t2p_l246_0cb76d6b74_518)
                                                                value_521 = value_520
                                                            value_522 = _Cell(value_521)
                                                            _stmt_stack[-1].append(value_522)
                                                            value_523 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_493, value_495, value_497, value_522)
                                                            _stmt_stack[-1].append(value_523)
                                                            value_524 = value_523
                                                        value_474 = value_524
                                                    else:
                                                        value_525 = local_t2p_l242_b6edf2537f_469
                                                        value_474 = value_525
                                                    value_526 = _roots.keep(value_474)
                                                return value_526
                                            value_527 = _roots.keep(value_457())
                                            value_528 = _Cell(value_527)
                                            _stmt_stack[-1].append(value_528)
                                            value_529 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_528)
                                            value_530 = value_529
                                        if not value_530:
                                            break
                                        try:
                                            def value_531():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_532 = _Cell("item")
                                                        _stmt_stack[-1].append(value_532)
                                                        value_533 = _Cell(False)
                                                        _stmt_stack[-1].append(value_533)
                                                        value_534 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_532, value_533)
                                                        _stmt_stack[-1].append(value_534)
                                                        local_t2p_l247_8ba40fafca_534 = value_534
                                                        _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_534)
                                                    with _roots.heap.statement_context:
                                                        value_536 = local_t2p_l247_8ba40fafca_534
                                                        value_537 = _Cell(value_536)
                                                        _stmt_stack[-1].append(value_537)
                                                        value_538 = local_t2p_l212_c44a312e45_6.get()
                                                        _stmt_stack[-1].append(value_538)
                                                        value_539 = _Cell(value_538)
                                                        _stmt_stack[-1].append(value_539)
                                                        value_540 = local_t2p_l220_e44eb8cb0e_26.get()
                                                        _stmt_stack[-1].append(value_540)
                                                        value_541 = _Cell(value_540)
                                                        _stmt_stack[-1].append(value_541)
                                                        value_542 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_541)
                                                        _stmt_stack[-1].append(value_542)
                                                        value_543 = _Cell(value_542)
                                                        _stmt_stack[-1].append(value_543)
                                                        value_544 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_539, value_543)
                                                        _stmt_stack[-1].append(value_544)
                                                        value_545 = _Cell(value_544)
                                                        _stmt_stack[-1].append(value_545)
                                                        value_546 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_537, value_545)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_547 = local_t2p_l235_26c22d455c_397.get()
                                                                _stmt_stack[-1].append(value_547)
                                                                value_548 = _Cell(value_547)
                                                                _stmt_stack[-1].append(value_548)
                                                                value_549 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_548)
                                                                _stmt_stack[-1].append(value_549)
                                                                local_t2p_l248_babe08786a_549 = value_549
                                                                _roots.scopes[-1].append(local_t2p_l248_babe08786a_549)
                                                            with _roots.heap.statement_context:
                                                                value_551 = local_t2p_l247_8ba40fafca_534
                                                                value_552 = _Cell(value_551)
                                                                _stmt_stack[-1].append(value_552)
                                                                value_553 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_552)
                                                                _stmt_stack[-1].append(value_553)
                                                                value_554 = _Cell(value_553)
                                                                _stmt_stack[-1].append(value_554)
                                                                value_555 = _Cell("lane")
                                                                _stmt_stack[-1].append(value_555)
                                                                value_556 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_554, value_555)
                                                                _stmt_stack[-1].append(value_556)
                                                                local_t2p_l249_fdaedc4341_556 = value_556
                                                                _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_556)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_558 = local_t2p_l247_8ba40fafca_534
                                                                    value_559 = _Cell(value_558)
                                                                    _stmt_stack[-1].append(value_559)
                                                                    value_560 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_559)
                                                                    _stmt_stack[-1].append(value_560)
                                                                    value_561 = _Cell(value_560)
                                                                    _stmt_stack[-1].append(value_561)
                                                                    value_562 = _Cell("end")
                                                                    _stmt_stack[-1].append(value_562)
                                                                    value_563 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_561, value_562)
                                                                    _stmt_stack[-1].append(value_563)
                                                                    local_t2p_l250_56655f14ae_563 = value_563
                                                                    _roots.scopes[-1].append(local_t2p_l250_56655f14ae_563)
                                                                with _roots.heap.statement_context:
                                                                    value_565 = local_t2p_l248_babe08786a_549
                                                                    value_566 = _Cell(value_565)
                                                                    _stmt_stack[-1].append(value_566)
                                                                    value_567 = local_t2p_l249_fdaedc4341_556
                                                                    value_568 = _Cell(value_567)
                                                                    _stmt_stack[-1].append(value_568)
                                                                    value_569 = local_t2p_l250_56655f14ae_563
                                                                    value_570 = _Cell(value_569)
                                                                    _stmt_stack[-1].append(value_570)
                                                                    value_571 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_571)
                                                                    value_572 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_566, value_568, value_570, value_571)
                                                                value_573 = local_t2p_l250_56655f14ae_563
                                                                value_574 = value_573
                                                            value_575 = _roots.keep(value_574)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_576 = local_t2p_l220_e44eb8cb0e_26.get()
                                                                _stmt_stack[-1].append(value_576)
                                                                value_577 = _Cell(value_576)
                                                                _stmt_stack[-1].append(value_577)
                                                                value_578 = _Cell("endIndex")
                                                                _stmt_stack[-1].append(value_578)
                                                                value_579 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_577, value_578)
                                                                _stmt_stack[-1].append(value_579)
                                                                value_580 = _Cell(value_579)
                                                                _stmt_stack[-1].append(value_580)
                                                                value_581 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToNumeric_155146____68cc8367a6(state, value_580)
                                                                _stmt_stack[-1].append(value_581)
                                                                local_t2p_l251_ee109d0e5e_581 = value_581
                                                                _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_581)
                                                            with _roots.heap.statement_context:
                                                                value_583 = local_t2p_l251_ee109d0e5e_581
                                                                value_584 = _Cell(value_583)
                                                                _stmt_stack[-1].append(value_584)
                                                                value_585 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_585)
                                                                value_586 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumericStep_156341____ce6a4a83f1(state, value_584, value_585)
                                                                _stmt_stack[-1].append(value_586)
                                                                local_t2p_l252_8ef0626be3_586 = value_586
                                                                _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_586)
                                                            with _roots.heap.statement_context:
                                                                value_588 = local_t2p_l220_e44eb8cb0e_26.get()
                                                                _stmt_stack[-1].append(value_588)
                                                                value_589 = _Cell(value_588)
                                                                _stmt_stack[-1].append(value_589)
                                                                value_590 = local_t2p_l252_8ef0626be3_586
                                                                value_591 = _Cell(value_590)
                                                                _stmt_stack[-1].append(value_591)
                                                                value_592 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_589, value_591)
                                                            value_593 = local_t2p_l251_ee109d0e5e_581
                                                            value_594 = value_593
                                            value_531()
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
                                with _roots.heap.statement_context:
                                    value_595 = local_t2p_l236_fe30b3e5b5_401.get()
                                    _stmt_stack[-1].append(value_595)
                                    value_596 = _Cell(value_595)
                                    _stmt_stack[-1].append(value_596)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_597 = _Cell("Array")
                                            _stmt_stack[-1].append(value_597)
                                            value_598 = _Cell(True)
                                            _stmt_stack[-1].append(value_598)
                                            value_599 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_597, value_598)
                                            _stmt_stack[-1].append(value_599)
                                            value_600 = _Cell(value_599)
                                            _stmt_stack[-1].append(value_600)
                                            value_601 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_601)
                                            value_602 = _Cell(value_601)
                                            _stmt_stack[-1].append(value_602)
                                            def value_603():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_604 = local_t2p_l215_d22d0faa12_9.get()
                                                        value_605 = _Cell(value_604)
                                                        value_606 = _Vector([value_605], 1)
                                                        local_t2p_l253_976a7ba71d_606 = _roots.bind(_Cell(value_606))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_608 = _roots.keep(local_t2p_l253_976a7ba71d_606)
                                                    value_609 = value_608
                                                return value_609
                                            value_610 = _roots.keep(value_603())
                                            value_611 = _Cell(value_610)
                                            _stmt_stack[-1].append(value_611)
                                            value_612 = _Cell("Array")
                                            _stmt_stack[-1].append(value_612)
                                            value_613 = _Cell(True)
                                            _stmt_stack[-1].append(value_613)
                                            value_614 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_600, value_602, value_611, value_612, value_613)
                                            _stmt_stack[-1].append(value_614)
                                            local_t2p_l254_9eb1c5a67d_614 = value_614
                                            _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_614)
                                        _stmt_stack.append([])
                                        try:
                                            value_616 = local_t2p_l254_9eb1c5a67d_614
                                            value_617 = _Cell(value_616)
                                            _stmt_stack[-1].append(value_617)
                                            value_618 = "fill"
                                            value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_618,))
                                            _stmt_stack[-1].append(value_619)
                                            value_620 = _Cell(value_619)
                                            _stmt_stack[-1].append(value_620)
                                            value_621 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_617, value_620)
                                            _stmt_stack[-1].append(value_621)
                                            local_t2p_l255_f3b5395029_621 = value_621
                                            _roots.scopes[-1].append(local_t2p_l255_f3b5395029_621)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_623 = local_t2p_l254_9eb1c5a67d_614
                                            value_624 = _Cell(value_623)
                                            _stmt_stack[-1].append(value_624)
                                            value_625 = local_t2p_l255_f3b5395029_621
                                            value_626 = _Cell(value_625)
                                            _stmt_stack[-1].append(value_626)
                                            value_627 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_624, value_626)
                                            _stmt_stack[-1].append(value_627)
                                            local_t2p_l256_f6bd75e590_627 = value_627
                                            _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_627)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_629 = local_t2p_l256_f6bd75e590_627
                                        value_630 = _Cell(value_629)
                                        _stmt_stack[-1].append(value_630)
                                        value_631 = local_t2p_l254_9eb1c5a67d_614
                                        value_632 = _Cell(value_631)
                                        _stmt_stack[-1].append(value_632)
                                        value_633 = local_t2p_l255_f3b5395029_621
                                        value_634 = _Cell(value_633)
                                        _stmt_stack[-1].append(value_634)
                                        def value_635():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_636 = local_t2p_l214_0cab2ba1c0_8.get()
                                                    _stmt_stack[-1].append(value_636)
                                                    value_637 = _Cell(value_636)
                                                    _stmt_stack[-1].append(value_637)
                                                    value_638 = local_t2p_l213_82c75efeee_7.get()
                                                    _stmt_stack[-1].append(value_638)
                                                    value_639 = _Cell(value_638)
                                                    _stmt_stack[-1].append(value_639)
                                                    value_640 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_637, value_639)
                                                    _stmt_stack[-1].append(value_640)
                                                    value_641 = _Cell(value_640)
                                                    _stmt_stack[-1].append(value_641)
                                                    value_642 = _roots.keep(_Vector([value_641], 1))
                                                    local_t2p_l257_5f50f1db47_642 = _roots.bind(_Cell(value_642))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_644 = _roots.keep(local_t2p_l257_5f50f1db47_642)
                                                value_645 = value_644
                                            return value_645
                                        value_646 = _roots.keep(value_635())
                                        value_647 = _Cell(value_646)
                                        _stmt_stack[-1].append(value_647)
                                        value_648 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_630, value_632, value_634, value_647)
                                        _stmt_stack[-1].append(value_648)
                                        value_649 = value_648
                                    value_650 = _Cell(value_649)
                                    _stmt_stack[-1].append(value_650)
                                    value_651 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_596, value_650)
                                with _roots.heap.statement_context:
                                    while True:
                                        with _roots.heap.statement_context:
                                            def value_652():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_653 = local_t2p_l219_02df5149c4_22.get()
                                                        _stmt_stack[-1].append(value_653)
                                                        value_654 = _Cell(value_653)
                                                        _stmt_stack[-1].append(value_654)
                                                        value_655 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_654)
                                                        _stmt_stack[-1].append(value_655)
                                                        value_656 = _Cell(value_655)
                                                        _stmt_stack[-1].append(value_656)
                                                        value_657 = 0.0
                                                        value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_657,))
                                                        _stmt_stack[-1].append(value_658)
                                                        value_659 = _Cell(value_658)
                                                        _stmt_stack[-1].append(value_659)
                                                        value_660 = _Cell("Ge")
                                                        _stmt_stack[-1].append(value_660)
                                                        value_661 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRelational_365140____715cd701ef(state, value_656, value_659, value_660)
                                                        value_662 = value_661
                                                        value_663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_662,))
                                                        _stmt_stack[-1].append(value_663)
                                                        local_t2p_l258_e93f55970c_663 = value_663
                                                        _roots.scopes[-1].append(local_t2p_l258_e93f55970c_663)
                                                    value_665 = local_t2p_l258_e93f55970c_663
                                                    value_666 = _Cell(value_665)
                                                    _stmt_stack[-1].append(value_666)
                                                    value_667 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_666)
                                                    if value_667:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_669 = local_t2p_l236_fe30b3e5b5_401.get()
                                                                _stmt_stack[-1].append(value_669)
                                                                value_670 = _Cell(value_669)
                                                                _stmt_stack[-1].append(value_670)
                                                                value_671 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_670)
                                                                _stmt_stack[-1].append(value_671)
                                                                local_t2p_l259_a965fa378c_671 = value_671
                                                                _roots.scopes[-1].append(local_t2p_l259_a965fa378c_671)
                                                            with _roots.heap.statement_context:
                                                                value_673 = local_t2p_l259_a965fa378c_671
                                                                value_674 = _Cell(value_673)
                                                                _stmt_stack[-1].append(value_674)
                                                                value_675 = "some"
                                                                value_676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_675,))
                                                                _stmt_stack[-1].append(value_676)
                                                                value_677 = _Cell(value_676)
                                                                _stmt_stack[-1].append(value_677)
                                                                value_678 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_674, value_677)
                                                                _stmt_stack[-1].append(value_678)
                                                                local_t2p_l260_14554628c3_678 = value_678
                                                                _roots.scopes[-1].append(local_t2p_l260_14554628c3_678)
                                                            with _roots.heap.statement_context:
                                                                value_680 = local_t2p_l259_a965fa378c_671
                                                                value_681 = _Cell(value_680)
                                                                _stmt_stack[-1].append(value_681)
                                                                value_682 = local_t2p_l260_14554628c3_678
                                                                value_683 = _Cell(value_682)
                                                                _stmt_stack[-1].append(value_683)
                                                                value_684 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_681, value_683)
                                                                _stmt_stack[-1].append(value_684)
                                                                local_t2p_l261_2cf8e99793_684 = value_684
                                                                _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_684)
                                                            value_686 = local_t2p_l261_2cf8e99793_684
                                                            value_687 = _Cell(value_686)
                                                            _stmt_stack[-1].append(value_687)
                                                            value_688 = local_t2p_l259_a965fa378c_671
                                                            value_689 = _Cell(value_688)
                                                            _stmt_stack[-1].append(value_689)
                                                            value_690 = local_t2p_l260_14554628c3_678
                                                            value_691 = _Cell(value_690)
                                                            _stmt_stack[-1].append(value_691)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_692 = _Cell("")
                                                                    _stmt_stack[-1].append(value_692)
                                                                    value_693 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_693)
                                                                    value_694 = _Cell("pos=>pos>=scrollOffset")
                                                                    _stmt_stack[-1].append(value_694)
                                                                    value_695 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_695)
                                                                    value_696 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_696)
                                                                    value_697 = local_t2p_l214_0cab2ba1c0_8.get()
                                                                    _stmt_stack[-1].append(value_697)
                                                                    value_698 = _Cell(value_697)
                                                                    _stmt_stack[-1].append(value_698)
                                                                    def value_699(capture0):
                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                            return unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                        def clone():
                                                                            value_700 = capture0.get()
                                                                            value_701 = _storage._copy_e18b50ad06c684(value_700, True)
                                                                            value_702 = _Cell(value_701)
                                                                            return value_699(value_702)
                                                                        return _Function(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb, invoke, clone, state._function_code(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_31620___ff9b2bf6bb), (state, capture0,))
                                                                    value_703 = _roots.keep(value_699(value_698))
                                                                    value_704 = _Cell(value_703)
                                                                    _stmt_stack[-1].append(value_704)
                                                                    value_705 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_692, value_693, value_694, value_695, value_696, value_704)
                                                                    _stmt_stack[-1].append(value_705)
                                                                    value_706 = _Cell(value_705)
                                                                    _stmt_stack[-1].append(value_706)
                                                                    value_707 = _roots.keep(_Vector([value_706], 1))
                                                                    local_t2p_l262_1a84a42345_707 = _roots.bind(_Cell(value_707))
                                                                value_709 = _roots.keep(local_t2p_l262_1a84a42345_707)
                                                                value_710 = value_709
                                                            value_711 = _Cell(value_710)
                                                            _stmt_stack[-1].append(value_711)
                                                            value_712 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_687, value_689, value_691, value_711)
                                                            _stmt_stack[-1].append(value_712)
                                                            value_713 = value_712
                                                        value_668 = value_713
                                                    else:
                                                        value_714 = local_t2p_l258_e93f55970c_663
                                                        value_668 = value_714
                                                    value_715 = _roots.keep(value_668)
                                                return value_715
                                            value_716 = _roots.keep(value_652())
                                            value_717 = _Cell(value_716)
                                            _stmt_stack[-1].append(value_717)
                                            value_718 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_717)
                                            value_719 = value_718
                                        if not value_719:
                                            break
                                        try:
                                            def value_720():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_721 = _Cell("item")
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = _Cell(False)
                                                        _stmt_stack[-1].append(value_722)
                                                        value_723 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_721, value_722)
                                                        _stmt_stack[-1].append(value_723)
                                                        local_t2p_l263_8a9df07565_723 = value_723
                                                        _roots.scopes[-1].append(local_t2p_l263_8a9df07565_723)
                                                    with _roots.heap.statement_context:
                                                        value_725 = local_t2p_l263_8a9df07565_723
                                                        value_726 = _Cell(value_725)
                                                        _stmt_stack[-1].append(value_726)
                                                        value_727 = local_t2p_l212_c44a312e45_6.get()
                                                        _stmt_stack[-1].append(value_727)
                                                        value_728 = _Cell(value_727)
                                                        _stmt_stack[-1].append(value_728)
                                                        value_729 = local_t2p_l219_02df5149c4_22.get()
                                                        _stmt_stack[-1].append(value_729)
                                                        value_730 = _Cell(value_729)
                                                        _stmt_stack[-1].append(value_730)
                                                        value_731 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_730)
                                                        _stmt_stack[-1].append(value_731)
                                                        value_732 = _Cell(value_731)
                                                        _stmt_stack[-1].append(value_732)
                                                        value_733 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_728, value_732)
                                                        _stmt_stack[-1].append(value_733)
                                                        value_734 = _Cell(value_733)
                                                        _stmt_stack[-1].append(value_734)
                                                        value_735 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_726, value_734)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_736 = local_t2p_l236_fe30b3e5b5_401.get()
                                                                _stmt_stack[-1].append(value_736)
                                                                value_737 = _Cell(value_736)
                                                                _stmt_stack[-1].append(value_737)
                                                                value_738 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_737)
                                                                _stmt_stack[-1].append(value_738)
                                                                local_t2p_l264_f5e4a8caf5_738 = value_738
                                                                _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_738)
                                                            with _roots.heap.statement_context:
                                                                value_740 = local_t2p_l263_8a9df07565_723
                                                                value_741 = _Cell(value_740)
                                                                _stmt_stack[-1].append(value_741)
                                                                value_742 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_741)
                                                                _stmt_stack[-1].append(value_742)
                                                                value_743 = _Cell(value_742)
                                                                _stmt_stack[-1].append(value_743)
                                                                value_744 = _Cell("lane")
                                                                _stmt_stack[-1].append(value_744)
                                                                value_745 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_743, value_744)
                                                                _stmt_stack[-1].append(value_745)
                                                                local_t2p_l265_b22032509d_745 = value_745
                                                                _roots.scopes[-1].append(local_t2p_l265_b22032509d_745)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_747 = local_t2p_l263_8a9df07565_723
                                                                    value_748 = _Cell(value_747)
                                                                    _stmt_stack[-1].append(value_748)
                                                                    value_749 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_748)
                                                                    _stmt_stack[-1].append(value_749)
                                                                    value_750 = _Cell(value_749)
                                                                    _stmt_stack[-1].append(value_750)
                                                                    value_751 = _Cell("start")
                                                                    _stmt_stack[-1].append(value_751)
                                                                    value_752 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_750, value_751)
                                                                    _stmt_stack[-1].append(value_752)
                                                                    local_t2p_l266_fee92970db_752 = value_752
                                                                    _roots.scopes[-1].append(local_t2p_l266_fee92970db_752)
                                                                with _roots.heap.statement_context:
                                                                    value_754 = local_t2p_l264_f5e4a8caf5_738
                                                                    value_755 = _Cell(value_754)
                                                                    _stmt_stack[-1].append(value_755)
                                                                    value_756 = local_t2p_l265_b22032509d_745
                                                                    value_757 = _Cell(value_756)
                                                                    _stmt_stack[-1].append(value_757)
                                                                    value_758 = local_t2p_l266_fee92970db_752
                                                                    value_759 = _Cell(value_758)
                                                                    _stmt_stack[-1].append(value_759)
                                                                    value_760 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_760)
                                                                    value_761 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_755, value_757, value_759, value_760)
                                                                value_762 = local_t2p_l266_fee92970db_752
                                                                value_763 = value_762
                                                            value_764 = _roots.keep(value_763)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_765 = local_t2p_l219_02df5149c4_22.get()
                                                                _stmt_stack[-1].append(value_765)
                                                                value_766 = _Cell(value_765)
                                                                _stmt_stack[-1].append(value_766)
                                                                value_767 = _Cell("startIndex")
                                                                _stmt_stack[-1].append(value_767)
                                                                value_768 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_766, value_767)
                                                                _stmt_stack[-1].append(value_768)
                                                                value_769 = _Cell(value_768)
                                                                _stmt_stack[-1].append(value_769)
                                                                value_770 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToNumeric_155146____68cc8367a6(state, value_769)
                                                                _stmt_stack[-1].append(value_770)
                                                                local_t2p_l267_652bd99482_770 = value_770
                                                                _roots.scopes[-1].append(local_t2p_l267_652bd99482_770)
                                                            with _roots.heap.statement_context:
                                                                value_772 = local_t2p_l267_652bd99482_770
                                                                value_773 = _Cell(value_772)
                                                                _stmt_stack[-1].append(value_773)
                                                                value_774 = _Cell(-1.0)
                                                                _stmt_stack[-1].append(value_774)
                                                                value_775 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumericStep_156341____ce6a4a83f1(state, value_773, value_774)
                                                                _stmt_stack[-1].append(value_775)
                                                                local_t2p_l268_7121389634_775 = value_775
                                                                _roots.scopes[-1].append(local_t2p_l268_7121389634_775)
                                                            with _roots.heap.statement_context:
                                                                value_777 = local_t2p_l219_02df5149c4_22.get()
                                                                _stmt_stack[-1].append(value_777)
                                                                value_778 = _Cell(value_777)
                                                                _stmt_stack[-1].append(value_778)
                                                                value_779 = local_t2p_l268_7121389634_775
                                                                value_780 = _Cell(value_779)
                                                                _stmt_stack[-1].append(value_780)
                                                                value_781 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_778, value_780)
                                                            value_782 = local_t2p_l267_652bd99482_770
                                                            value_783 = value_782
                                            value_720()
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
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_784():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_785 = _Cell("Math")
                                                            _stmt_stack[-1].append(value_785)
                                                            value_786 = _Cell(True)
                                                            _stmt_stack[-1].append(value_786)
                                                            value_787 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_785, value_786)
                                                            _stmt_stack[-1].append(value_787)
                                                            local_t2p_l269_2fffba3d24_787 = value_787
                                                            _roots.scopes[-1].append(local_t2p_l269_2fffba3d24_787)
                                                        with _roots.heap.statement_context:
                                                            value_789 = local_t2p_l269_2fffba3d24_787
                                                            value_790 = _Cell(value_789)
                                                            _stmt_stack[-1].append(value_790)
                                                            value_791 = "max"
                                                            value_792 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_791,))
                                                            _stmt_stack[-1].append(value_792)
                                                            value_793 = _Cell(value_792)
                                                            _stmt_stack[-1].append(value_793)
                                                            value_794 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_790, value_793)
                                                            _stmt_stack[-1].append(value_794)
                                                            local_t2p_l270_e75ef8568a_794 = value_794
                                                            _roots.scopes[-1].append(local_t2p_l270_e75ef8568a_794)
                                                        with _roots.heap.statement_context:
                                                            value_796 = local_t2p_l269_2fffba3d24_787
                                                            value_797 = _Cell(value_796)
                                                            _stmt_stack[-1].append(value_797)
                                                            value_798 = local_t2p_l270_e75ef8568a_794
                                                            value_799 = _Cell(value_798)
                                                            _stmt_stack[-1].append(value_799)
                                                            value_800 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_797, value_799)
                                                            _stmt_stack[-1].append(value_800)
                                                            local_t2p_l271_bf8de92c10_800 = value_800
                                                            _roots.scopes[-1].append(local_t2p_l271_bf8de92c10_800)
                                                        value_802 = local_t2p_l271_bf8de92c10_800
                                                        value_803 = _Cell(value_802)
                                                        _stmt_stack[-1].append(value_803)
                                                        value_804 = local_t2p_l269_2fffba3d24_787
                                                        value_805 = _Cell(value_804)
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = local_t2p_l270_e75ef8568a_794
                                                        value_807 = _Cell(value_806)
                                                        _stmt_stack[-1].append(value_807)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_808 = 0.0
                                                                value_809 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_808,))
                                                                _stmt_stack[-1].append(value_809)
                                                                value_810 = _Cell(value_809)
                                                                _stmt_stack[-1].append(value_810)
                                                                value_811 = local_t2p_l219_02df5149c4_22.get()
                                                                _stmt_stack[-1].append(value_811)
                                                                value_812 = _Cell(value_811)
                                                                _stmt_stack[-1].append(value_812)
                                                                value_813 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_812)
                                                                _stmt_stack[-1].append(value_813)
                                                                value_814 = _Cell(value_813)
                                                                _stmt_stack[-1].append(value_814)
                                                                value_815 = local_t2p_l219_02df5149c4_22.get()
                                                                _stmt_stack[-1].append(value_815)
                                                                value_816 = _Cell(value_815)
                                                                _stmt_stack[-1].append(value_816)
                                                                value_817 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_816)
                                                                _stmt_stack[-1].append(value_817)
                                                                value_818 = _Cell(value_817)
                                                                _stmt_stack[-1].append(value_818)
                                                                value_819 = local_t2p_l215_d22d0faa12_9.get()
                                                                _stmt_stack[-1].append(value_819)
                                                                value_820 = _Cell(value_819)
                                                                _stmt_stack[-1].append(value_820)
                                                                value_821 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsRemainder_364759____9af769df9c(state, value_818, value_820)
                                                                _stmt_stack[-1].append(value_821)
                                                                value_822 = _Cell(value_821)
                                                                _stmt_stack[-1].append(value_822)
                                                                value_823 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSubtract_364052____907cf2c74e(state, value_814, value_822)
                                                                _stmt_stack[-1].append(value_823)
                                                                value_824 = _Cell(value_823)
                                                                _stmt_stack[-1].append(value_824)
                                                                value_825 = _roots.keep(_Vector([value_810, value_824], 2))
                                                                local_t2p_l272_de3e04135b_825 = _roots.bind(_Cell(value_825))
                                                            value_827 = _roots.keep(local_t2p_l272_de3e04135b_825)
                                                            value_828 = value_827
                                                        value_829 = _Cell(value_828)
                                                        _stmt_stack[-1].append(value_829)
                                                        value_830 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_803, value_805, value_807, value_829)
                                                        _stmt_stack[-1].append(value_830)
                                                        value_831 = value_830
                                                    local_t2p_l273_599ca134c8_831 = value_831
                                                    _roots.scopes[-1].append(local_t2p_l273_599ca134c8_831)
                                                _stmt_stack.append([])
                                                try:
                                                    value_833 = local_t2p_l219_02df5149c4_22.get()
                                                    _stmt_stack[-1].append(value_833)
                                                    value_834 = _Cell(value_833)
                                                    _stmt_stack[-1].append(value_834)
                                                    value_835 = local_t2p_l273_599ca134c8_831
                                                    value_836 = _Cell(value_835)
                                                    _stmt_stack[-1].append(value_836)
                                                    value_837 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_834, value_836)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_838 = local_t2p_l273_599ca134c8_831
                                                value_839 = value_838
                                            return value_839
                                        value_840 = _roots.keep(value_784())
                                        value_841 = value_840
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_842():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_843 = _Cell("Math")
                                                            _stmt_stack[-1].append(value_843)
                                                            value_844 = _Cell(True)
                                                            _stmt_stack[-1].append(value_844)
                                                            value_845 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_843, value_844)
                                                            _stmt_stack[-1].append(value_845)
                                                            local_t2p_l274_814c01004e_845 = value_845
                                                            _roots.scopes[-1].append(local_t2p_l274_814c01004e_845)
                                                        with _roots.heap.statement_context:
                                                            value_847 = local_t2p_l274_814c01004e_845
                                                            value_848 = _Cell(value_847)
                                                            _stmt_stack[-1].append(value_848)
                                                            value_849 = "min"
                                                            value_850 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_849,))
                                                            _stmt_stack[-1].append(value_850)
                                                            value_851 = _Cell(value_850)
                                                            _stmt_stack[-1].append(value_851)
                                                            value_852 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_848, value_851)
                                                            _stmt_stack[-1].append(value_852)
                                                            local_t2p_l275_13f950b6f8_852 = value_852
                                                            _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_852)
                                                        with _roots.heap.statement_context:
                                                            value_854 = local_t2p_l274_814c01004e_845
                                                            value_855 = _Cell(value_854)
                                                            _stmt_stack[-1].append(value_855)
                                                            value_856 = local_t2p_l275_13f950b6f8_852
                                                            value_857 = _Cell(value_856)
                                                            _stmt_stack[-1].append(value_857)
                                                            value_858 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_855, value_857)
                                                            _stmt_stack[-1].append(value_858)
                                                            local_t2p_l276_55f02fefb6_858 = value_858
                                                            _roots.scopes[-1].append(local_t2p_l276_55f02fefb6_858)
                                                        value_860 = local_t2p_l276_55f02fefb6_858
                                                        value_861 = _Cell(value_860)
                                                        _stmt_stack[-1].append(value_861)
                                                        value_862 = local_t2p_l274_814c01004e_845
                                                        value_863 = _Cell(value_862)
                                                        _stmt_stack[-1].append(value_863)
                                                        value_864 = local_t2p_l275_13f950b6f8_852
                                                        value_865 = _Cell(value_864)
                                                        _stmt_stack[-1].append(value_865)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_866 = local_t2p_l217_b4ca42f6f8_14.get()
                                                                _stmt_stack[-1].append(value_866)
                                                                value_867 = _Cell(value_866)
                                                                _stmt_stack[-1].append(value_867)
                                                                value_868 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_867)
                                                                _stmt_stack[-1].append(value_868)
                                                                value_869 = _Cell(value_868)
                                                                _stmt_stack[-1].append(value_869)
                                                                value_870 = local_t2p_l220_e44eb8cb0e_26.get()
                                                                _stmt_stack[-1].append(value_870)
                                                                value_871 = _Cell(value_870)
                                                                _stmt_stack[-1].append(value_871)
                                                                value_872 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_871)
                                                                _stmt_stack[-1].append(value_872)
                                                                value_873 = _Cell(value_872)
                                                                _stmt_stack[-1].append(value_873)
                                                                value_874 = local_t2p_l215_d22d0faa12_9.get()
                                                                _stmt_stack[-1].append(value_874)
                                                                value_875 = _Cell(value_874)
                                                                _stmt_stack[-1].append(value_875)
                                                                value_876 = 1.0
                                                                value_877 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_876,))
                                                                _stmt_stack[-1].append(value_877)
                                                                value_878 = _Cell(value_877)
                                                                _stmt_stack[-1].append(value_878)
                                                                value_879 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSubtract_364052____907cf2c74e(state, value_875, value_878)
                                                                _stmt_stack[-1].append(value_879)
                                                                value_880 = _Cell(value_879)
                                                                _stmt_stack[-1].append(value_880)
                                                                value_881 = local_t2p_l220_e44eb8cb0e_26.get()
                                                                _stmt_stack[-1].append(value_881)
                                                                value_882 = _Cell(value_881)
                                                                _stmt_stack[-1].append(value_882)
                                                                value_883 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_882)
                                                                _stmt_stack[-1].append(value_883)
                                                                value_884 = _Cell(value_883)
                                                                _stmt_stack[-1].append(value_884)
                                                                value_885 = local_t2p_l215_d22d0faa12_9.get()
                                                                _stmt_stack[-1].append(value_885)
                                                                value_886 = _Cell(value_885)
                                                                _stmt_stack[-1].append(value_886)
                                                                value_887 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsRemainder_364759____9af769df9c(state, value_884, value_886)
                                                                _stmt_stack[-1].append(value_887)
                                                                value_888 = _Cell(value_887)
                                                                _stmt_stack[-1].append(value_888)
                                                                value_889 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSubtract_364052____907cf2c74e(state, value_880, value_888)
                                                                _stmt_stack[-1].append(value_889)
                                                                value_890 = _Cell(value_889)
                                                                _stmt_stack[-1].append(value_890)
                                                                value_891 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_873, value_890)
                                                                _stmt_stack[-1].append(value_891)
                                                                value_892 = _Cell(value_891)
                                                                _stmt_stack[-1].append(value_892)
                                                                value_893 = _roots.keep(_Vector([value_869, value_892], 2))
                                                                local_t2p_l277_0aa4415d08_893 = _roots.bind(_Cell(value_893))
                                                            value_895 = _roots.keep(local_t2p_l277_0aa4415d08_893)
                                                            value_896 = value_895
                                                        value_897 = _Cell(value_896)
                                                        _stmt_stack[-1].append(value_897)
                                                        value_898 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_861, value_863, value_865, value_897)
                                                        _stmt_stack[-1].append(value_898)
                                                        value_899 = value_898
                                                    local_t2p_l278_ed361bf816_899 = value_899
                                                    _roots.scopes[-1].append(local_t2p_l278_ed361bf816_899)
                                                _stmt_stack.append([])
                                                try:
                                                    value_901 = local_t2p_l220_e44eb8cb0e_26.get()
                                                    _stmt_stack[-1].append(value_901)
                                                    value_902 = _Cell(value_901)
                                                    _stmt_stack[-1].append(value_902)
                                                    value_903 = local_t2p_l278_ed361bf816_899
                                                    value_904 = _Cell(value_903)
                                                    _stmt_stack[-1].append(value_904)
                                                    value_905 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_902, value_904)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_906 = local_t2p_l278_ed361bf816_899
                                                value_907 = value_906
                                            return value_907
                                        value_908 = _roots.keep(value_842())
                                        value_909 = value_908
                        else:
                            pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_910 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_910)
                        local_t2p_l279_6d31a1df08_910 = value_910
                        _roots.scopes[-1].append(local_t2p_l279_6d31a1df08_910)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_912 = local_t2p_l279_6d31a1df08_910
                        value_913 = _Cell(value_912)
                        _stmt_stack[-1].append(value_913)
                        value_914 = _Cell("startIndex")
                        _stmt_stack[-1].append(value_914)
                        value_915 = local_t2p_l219_02df5149c4_22.get()
                        _stmt_stack[-1].append(value_915)
                        value_916 = _Cell(value_915)
                        _stmt_stack[-1].append(value_916)
                        value_917 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_916)
                        _stmt_stack[-1].append(value_917)
                        value_918 = _Cell(value_917)
                        _stmt_stack[-1].append(value_918)
                        value_919 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_913, value_914, value_918)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_920 = local_t2p_l279_6d31a1df08_910
                        value_921 = _Cell(value_920)
                        _stmt_stack[-1].append(value_921)
                        value_922 = _Cell("endIndex")
                        _stmt_stack[-1].append(value_922)
                        value_923 = local_t2p_l220_e44eb8cb0e_26.get()
                        _stmt_stack[-1].append(value_923)
                        value_924 = _Cell(value_923)
                        _stmt_stack[-1].append(value_924)
                        value_925 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_924)
                        _stmt_stack[-1].append(value_925)
                        value_926 = _Cell(value_925)
                        _stmt_stack[-1].append(value_926)
                        value_927 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_921, value_922, value_926)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_928 = local_t2p_l279_6d31a1df08_910
                    value_929 = value_928
                _roots.operands[0].append(value_929)
                return value_929
            except (_Return, _Thrown) as _stmt_error:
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
                value_930 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_930)
                return value_930
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d = False
def fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d(state, local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3, local_t2p_l284_dfa7d30a39_4, local_t2p_l285_2425caa580_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d = True
    with state._heap.frame(state, (local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3, local_t2p_l284_dfa7d30a39_4, local_t2p_l285_2425caa580_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l280_ccb2842d97_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l281_864fd093f5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l285_2425caa580_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l282_eccd916f33_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l283_a60f7df81f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l284_dfa7d30a39_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l285_2425caa580_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l285_2425caa580_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l285_2425caa580_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l285_2425caa580_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(3.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l285_2425caa580_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(4.0)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = fn_chunk_react_virtual_mjs_t2p_fn_30587____2101d8ee8e(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28, value_33, value_38, value_43)
                _stmt_stack[-1].append(value_44)
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1743____af7cb1d6d7 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1743____af7cb1d6d7(state, local_t2p_l633_e0a42c7c9f_0, local_t2p_l634_a026369f9e_1, local_t2p_l635_82f0ee5a18_2, local_t2p_l636_6650c94c34_3, local_t2p_l637_47b830c661_4, local_t2p_l638_6444e06f1d_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1743____af7cb1d6d7"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1743____af7cb1d6d7, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1743____af7cb1d6d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1743____af7cb1d6d7 = True
    with state._heap.frame(state, (local_t2p_l633_e0a42c7c9f_0, local_t2p_l634_a026369f9e_1, local_t2p_l635_82f0ee5a18_2, local_t2p_l636_6650c94c34_3, local_t2p_l637_47b830c661_4, local_t2p_l638_6444e06f1d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l634_a026369f9e_1.get()
                        local_t2p_l639_d53044111a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l639_d53044111a_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l639_d53044111a_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "apply"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l640_85f8367caa_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l640_85f8367caa_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l639_d53044111a_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l640_85f8367caa_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l641_85da2fe7a1_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l641_85da2fe7a1_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l641_85da2fe7a1_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l639_d53044111a_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l640_85f8367caa_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l633_e0a42c7c9f_0.get()
                            value_29 = _Cell(value_28)
                            value_30 = local_t2p_l635_82f0ee5a18_2.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_29, value_31], 2)
                            local_t2p_l642_998f1173c8_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l642_998f1173c8_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_23, value_25, value_27, value_36)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9 = False
def fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9(state, local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2, local_t2p_l780_fbfd6948bc_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9, unit_30ef3e2726d9, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9 = True
    with state._heap.frame(state, (local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2, local_t2p_l780_fbfd6948bc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l780_fbfd6948bc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l777_73013fae5a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l778_53aa33fb10_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l780_fbfd6948bc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39(state, value_6, value_8, value_10, value_15)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4938____30ed6ecd49 = False
def fn_chunk_react_virtual_mjs_t2p_fn_4938____30ed6ecd49(state, local_t2p_l1082_f5e6d694dc_0, local_t2p_l1083_5432959034_1, local_t2p_l1084_e30b5e190e_2, local_t2p_l1085_1218bcd9c5_3, local_t2p_l1086_57a3be4a1d_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4938____30ed6ecd49"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4938____30ed6ecd49, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4938____30ed6ecd49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4938____30ed6ecd49 = True
    with state._heap.frame(state, (local_t2p_l1082_f5e6d694dc_0, local_t2p_l1083_5432959034_1, local_t2p_l1084_e30b5e190e_2, local_t2p_l1085_1218bcd9c5_3, local_t2p_l1086_57a3be4a1d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1082_f5e6d694dc_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("options")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("horizontal")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_13)
                if value_14:
                    value_16 = local_t2p_l1086_57a3be4a1d_4.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell("scrollX")
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_17, value_18)
                    _stmt_stack[-1].append(value_19)
                    value_15 = value_19
                else:
                    value_20 = local_t2p_l1086_57a3be4a1d_4.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell("scrollY")
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_21, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_15 = value_23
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b = False
def fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b(state, local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2, local_t2p_l2406_fa14c38769_3, local_t2p_l2407_7f7a6a023f_4, local_t2p_l2408_d4fd08d81c_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b, unit_010ddc700f9b, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b = True
    with state._heap.frame(state, (local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2, local_t2p_l2406_fa14c38769_3, local_t2p_l2407_7f7a6a023f_4, local_t2p_l2408_d4fd08d81c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2403_13502bb314_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2404_3c43f612dd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2408_d4fd08d81c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2405_4b627aeded_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2406_fa14c38769_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2408_d4fd08d81c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_16467____2fe6bb2c43(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a = False
def fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a(state, local_t2p_l2640_114ba95d4a_0, local_t2p_l2641_2af6a898cf_1, local_t2p_l2642_8807389f7f_2, local_t2p_l2643_b630276fe1_3, local_t2p_l2644_0ead6f4b59_4, local_t2p_l2645_da16324bab_5, local_t2p_l2646_8ecc23b773_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a, unit_4d89f1d7a209, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a = True
    with state._heap.frame(state, (local_t2p_l2640_114ba95d4a_0, local_t2p_l2641_2af6a898cf_1, local_t2p_l2642_8807389f7f_2, local_t2p_l2643_b630276fe1_3, local_t2p_l2644_0ead6f4b59_4, local_t2p_l2645_da16324bab_5, local_t2p_l2646_8ecc23b773_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2640_114ba95d4a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2641_2af6a898cf_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2642_8807389f7f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2646_8ecc23b773_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2643_b630276fe1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2644_0ead6f4b59_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2646_8ecc23b773_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2646_8ecc23b773_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_15750____47b42ad45b(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1 = False
def fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1(state, local_t2p_l2768_93acb6b521_0, local_t2p_l2769_022f3063b1_1, local_t2p_l2770_a2500dc49a_2, local_t2p_l2771_750fd8f00f_3, local_t2p_l2772_2f3dbbb2c9_4, local_t2p_l2773_6a20345c5f_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1, unit_4e31027b0653
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        _linked_fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1 = True
    with state._heap.frame(state, (local_t2p_l2768_93acb6b521_0, local_t2p_l2769_022f3063b1_1, local_t2p_l2770_a2500dc49a_2, local_t2p_l2771_750fd8f00f_3, local_t2p_l2772_2f3dbbb2c9_4, local_t2p_l2773_6a20345c5f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2768_93acb6b521_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2769_022f3063b1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2773_6a20345c5f_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2770_a2500dc49a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2771_750fd8f00f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_19879____52dbbb5277(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011 = False
def fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011(state, local_t2p_l2791_6cf931f913_0, local_t2p_l2792_6d9003f2f5_1, local_t2p_l2793_29f223a44c_2, local_t2p_l2794_0ab71f0033_3, local_t2p_l2795_9ff50ed9f5_4, local_t2p_l2796_53cb465322_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011, unit_4d89f1d7a209, unit_aeda36f2ade4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011 = True
    with state._heap.frame(state, (local_t2p_l2791_6cf931f913_0, local_t2p_l2792_6d9003f2f5_1, local_t2p_l2793_29f223a44c_2, local_t2p_l2794_0ab71f0033_3, local_t2p_l2795_9ff50ed9f5_4, local_t2p_l2796_53cb465322_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2791_6cf931f913_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2792_6d9003f2f5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2796_53cb465322_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2793_29f223a44c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2794_0ab71f0033_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2796_53cb465322_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_fn_19926____b7b550d0e9(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f = False
def fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f(state, local_t2p_l2915_36d60b393e_0, local_t2p_l2916_b1498708fd_1, local_t2p_l2917_e0050da074_2, local_t2p_l2918_61dee35bd0_3, local_t2p_l2919_b29aa9998b_4, local_t2p_l2920_82316b4fda_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f, unit_010ddc700f9b, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f = True
    with state._heap.frame(state, (local_t2p_l2915_36d60b393e_0, local_t2p_l2916_b1498708fd_1, local_t2p_l2917_e0050da074_2, local_t2p_l2918_61dee35bd0_3, local_t2p_l2919_b29aa9998b_4, local_t2p_l2920_82316b4fda_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2915_36d60b393e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2916_b1498708fd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2920_82316b4fda_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2917_e0050da074_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2918_61dee35bd0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2920_82316b4fda_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_20756____cf3ee3807a(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_23578____d34662718d = False
def fn_chunk_react_virtual_mjs_t2p_fn_23578____d34662718d(state, local_t2p_l3091_0ba2c82943_0, local_t2p_l3092_494ca6ec88_1, local_t2p_l3093_cf4d473430_2, local_t2p_l3094_66de9611a2_3, local_t2p_l3095_86cc3503ae_4, local_t2p_l3096_f84b64351e_5, local_t2p_l3097_bc729bb12d_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_23578____d34662718d"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_23578____d34662718d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_23578____d34662718d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_23578____d34662718d = True
    with state._heap.frame(state, (local_t2p_l3091_0ba2c82943_0, local_t2p_l3092_494ca6ec88_1, local_t2p_l3093_cf4d473430_2, local_t2p_l3094_66de9611a2_3, local_t2p_l3095_86cc3503ae_4, local_t2p_l3096_f84b64351e_5, local_t2p_l3097_bc729bb12d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3092_494ca6ec88_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l3093_cf4d473430_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l3097_bc729bb12d_6.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_21], 1))
                        local_t2p_l3098_e963d931f1_22 = _roots.bind(_Cell(value_22))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l3098_e963d931f1_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("notUndefined")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_11, value_13, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("start")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_30, value_31)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105 = False
def fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105(state, local_t2p_l3412_b398baef69_0, local_t2p_l3413_019533262e_1, local_t2p_l3414_fd6500aaad_2, local_t2p_l3415_db84b79d22_3, local_t2p_l3416_442bdf858d_4, local_t2p_l3417_de4d0dd0af_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105, unit_4b904c3060f4, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105 = True
    with state._heap.frame(state, (local_t2p_l3412_b398baef69_0, local_t2p_l3413_019533262e_1, local_t2p_l3414_fd6500aaad_2, local_t2p_l3415_db84b79d22_3, local_t2p_l3416_442bdf858d_4, local_t2p_l3417_de4d0dd0af_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3412_b398baef69_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3413_019533262e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3417_de4d0dd0af_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3414_fd6500aaad_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3415_db84b79d22_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3417_de4d0dd0af_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3417_de4d0dd0af_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_26337____8db85a9d1a = False
def fn_chunk_react_virtual_mjs_t2p_fn_26337____8db85a9d1a(state, local_t2p_l3418_bb84134dcd_0, local_t2p_l3419_d000d2b686_1, local_t2p_l3420_a864d23461_2, local_t2p_l3421_74c0d8045e_3, local_t2p_l3422_775086789b_4, local_t2p_l3423_845dd0b560_5, local_t2p_l3424_d24daca6a5_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_26337____8db85a9d1a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_26337____8db85a9d1a, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_26337____8db85a9d1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_26337____8db85a9d1a = True
    with state._heap.frame(state, (local_t2p_l3418_bb84134dcd_0, local_t2p_l3419_d000d2b686_1, local_t2p_l3420_a864d23461_2, local_t2p_l3421_74c0d8045e_3, local_t2p_l3422_775086789b_4, local_t2p_l3423_845dd0b560_5, local_t2p_l3424_d24daca6a5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l3424_d24daca6a5_6.get()
                        local_t2p_l3425_330ce8f53c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l3425_330ce8f53c_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l3425_330ce8f53c_8
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
                    if value_12:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l3426_51c0f60b32_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l3426_51c0f60b32_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = local_t2p_l3426_51c0f60b32_14
                            value_17 = value_16
                        value_13 = value_17
                    else:
                        value_18 = local_t2p_l3425_330ce8f53c_8
                        value_13 = value_18
                    value_19 = _roots.keep(value_13)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDestructurable_393861___9620217792(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l3427_fa9da9f98b_21 = value_21
                _roots.scopes[-1].append(local_t2p_l3427_fa9da9f98b_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_23 = local_t2p_l3427_fa9da9f98b_21
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("behavior")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l3428_2a1a751935_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l3428_2a1a751935_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l3428_2a1a751935_26
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_29)
                    value_30 = _storage._equal_e18b50ad06c684(value_28, value_29)
                    if value_30:
                        value_32 = "auto"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_31 = value_33
                    else:
                        value_34 = local_t2p_l3428_2a1a751935_26
                        value_31 = value_34
                    value_35 = _roots.keep(value_31)
                local_t2p_l3429_63710d4066_35 = value_35
                _roots.scopes[-1].append(local_t2p_l3429_63710d4066_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = _Cell("offset")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l3430_8832e9f036_39 = value_39
                _roots.scopes[-1].append(local_t2p_l3430_8832e9f036_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = _Cell("now")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(False)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l3431_7efa26e397_43 = value_43
                _roots.scopes[-1].append(local_t2p_l3431_7efa26e397_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l3430_8832e9f036_39
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l3419_d000d2b686_1.get()
                        local_t2p_l3432_b567047241_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l3432_b567047241_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l3432_b567047241_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "getScrollOffset"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l3433_3dfeed0be0_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l3433_3dfeed0be0_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l3432_b567047241_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l3433_3dfeed0be0_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l3434_2dadb68442_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l3434_2dadb68442_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l3434_2dadb68442_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l3432_b567047241_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l3433_3dfeed0be0_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = _Vector([], 0)
                            local_t2p_l3435_16ace346fe_68 = _roots.bind(_Cell(value_68))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_70 = _roots.keep(local_t2p_l3435_16ace346fe_68)
                        value_71 = value_70
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_63, value_65, value_67, value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l3423_845dd0b560_5.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAdd_362615____53b3610b0f(state, value_75, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l3431_7efa26e397_43
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                with _roots.heap.scope_context:
                    try:
                        value_83 = local_t2p_l3419_d000d2b686_1.get()
                        local_t2p_l3436_7659c0dd3a_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l3436_7659c0dd3a_83)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l3436_7659c0dd3a_83
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = "now"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_86, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l3437_6e9effaa11_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l3437_6e9effaa11_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l3436_7659c0dd3a_83
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l3437_6e9effaa11_90
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_93, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l3438_7e72767801_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l3438_7e72767801_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = local_t2p_l3438_7e72767801_96
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l3436_7659c0dd3a_83
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l3437_6e9effaa11_90
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    with _roots.heap.scope_context:
                        try:
                            value_104 = _Vector([], 0)
                            local_t2p_l3439_52c1a563ac_104 = _roots.bind(_Cell(value_104))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_106 = _roots.keep(local_t2p_l3439_52c1a563ac_104)
                        value_107 = value_106
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_99, value_101, value_103, value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = value_109
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_111)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_113 = local_t2p_l3419_d000d2b686_1.get()
                        local_t2p_l3440_f3d3d34c4e_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l3440_f3d3d34c4e_113)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_115 = "scrollState"
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                        local_t2p_l3441_0678027da0_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l3441_0678027da0_116)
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
                                    value_118 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_118)
                                    local_t2p_l3442_1323d90cc9_118 = value_118
                                    _roots.scopes[-1].append(local_t2p_l3442_1323d90cc9_118)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_120 = local_t2p_l3442_1323d90cc9_118
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("index")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_121, value_122, value_124)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_126 = local_t2p_l3442_1323d90cc9_118
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell("align")
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = "start"
                                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_127, value_128, value_131)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l3442_1323d90cc9_118
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l3429_63710d4066_35
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_134, value_135, value_137)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_139 = local_t2p_l3442_1323d90cc9_118
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell("startedAt")
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = local_t2p_l3431_7efa26e397_43
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_140, value_141, value_145)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_147 = local_t2p_l3442_1323d90cc9_118
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell("lastTargetOffset")
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l3430_8832e9f036_39
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_148, value_149, value_153)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_155 = local_t2p_l3442_1323d90cc9_118
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell("stableFrames")
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = 0.0
                                    value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_158,))
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_156, value_157, value_160)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_162 = local_t2p_l3442_1323d90cc9_118
                                value_163 = value_162
                            local_t2p_l3443_b18d8a1614_163 = value_163
                            _roots.scopes[-1].append(local_t2p_l3443_b18d8a1614_163)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_165 = local_t2p_l3440_f3d3d34c4e_113
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = local_t2p_l3441_0678027da0_116
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l3443_b18d8a1614_163
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(True)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_166, value_168, value_170, value_171)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_173 = local_t2p_l3443_b18d8a1614_163
                        value_174 = value_173
                    value_175 = _roots.keep(value_174)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_176 = local_t2p_l3419_d000d2b686_1.get()
                        local_t2p_l3444_f1d2d15340_176 = value_176
                        _roots.scopes[-1].append(local_t2p_l3444_f1d2d15340_176)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_178 = local_t2p_l3444_f1d2d15340_176
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = "_scrollToOffset"
                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_179, value_182)
                        _stmt_stack[-1].append(value_183)
                        local_t2p_l3445_fef477ac8b_183 = value_183
                        _roots.scopes[-1].append(local_t2p_l3445_fef477ac8b_183)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_185 = local_t2p_l3444_f1d2d15340_176
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = local_t2p_l3445_fef477ac8b_183
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_186, value_188)
                        _stmt_stack[-1].append(value_189)
                        local_t2p_l3446_624f51f0cd_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l3446_624f51f0cd_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_191 = local_t2p_l3446_624f51f0cd_189
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = local_t2p_l3444_f1d2d15340_176
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    value_195 = local_t2p_l3445_fef477ac8b_183
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_197 = local_t2p_l3430_8832e9f036_39
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_201 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_201)
                                    local_t2p_l3447_fb377e4c0a_201 = value_201
                                    _roots.scopes[-1].append(local_t2p_l3447_fb377e4c0a_201)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_203 = local_t2p_l3447_fb377e4c0a_201
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell("adjustments")
                                    _stmt_stack[-1].append(value_205)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_206 = 0.0
                                            value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_206,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = value_208
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_204, value_205, value_210)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_212 = local_t2p_l3447_fb377e4c0a_201
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = local_t2p_l3429_63710d4066_35
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_213, value_214, value_216)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_218 = local_t2p_l3447_fb377e4c0a_201
                                value_219 = value_218
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _roots.keep(_Vector([value_200, value_220], 2))
                            local_t2p_l3448_6dc95846fa_221 = _roots.bind(_Cell(value_221))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_223 = _roots.keep(local_t2p_l3448_6dc95846fa_221)
                        value_224 = value_223
                    value_225 = _Cell(value_224)
                    _stmt_stack[-1].append(value_225)
                    value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_192, value_194, value_196, value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = value_226
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_228 = local_t2p_l3419_d000d2b686_1.get()
                        local_t2p_l3449_c758abe69d_228 = value_228
                        _roots.scopes[-1].append(local_t2p_l3449_c758abe69d_228)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_230 = local_t2p_l3449_c758abe69d_228
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = "scheduleScrollReconcile"
                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_231, value_234)
                        _stmt_stack[-1].append(value_235)
                        local_t2p_l3450_4d56c8ac06_235 = value_235
                        _roots.scopes[-1].append(local_t2p_l3450_4d56c8ac06_235)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_237 = local_t2p_l3449_c758abe69d_228
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = local_t2p_l3450_4d56c8ac06_235
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_238, value_240)
                        _stmt_stack[-1].append(value_241)
                        local_t2p_l3451_d935fdf43f_241 = value_241
                        _roots.scopes[-1].append(local_t2p_l3451_d935fdf43f_241)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_243 = local_t2p_l3451_d935fdf43f_241
                    value_244 = _Cell(value_243)
                    _stmt_stack[-1].append(value_244)
                    value_245 = local_t2p_l3449_c758abe69d_228
                    value_246 = _Cell(value_245)
                    _stmt_stack[-1].append(value_246)
                    value_247 = local_t2p_l3450_4d56c8ac06_235
                    value_248 = _Cell(value_247)
                    _stmt_stack[-1].append(value_248)
                    with _roots.heap.scope_context:
                        try:
                            value_249 = _Vector([], 0)
                            local_t2p_l3452_c8393e8ce0_249 = _roots.bind(_Cell(value_249))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_251 = _roots.keep(local_t2p_l3452_c8393e8ce0_249)
                        value_252 = value_251
                    value_253 = _Cell(value_252)
                    _stmt_stack[-1].append(value_253)
                    value_254 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_244, value_246, value_248, value_253)
                    _stmt_stack[-1].append(value_254)
                    value_255 = value_254
            except (_Return, _Thrown) as _stmt_error:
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
                value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_31970____aff94962c9 = False
def fn_chunk_react_virtual_mjs_t2p_fn_31970____aff94962c9(state, local_t2p_l3944_24e588108a_0, local_t2p_l3945_ac5a2f3ef6_1, local_t2p_l3946_93fa35773b_2, local_t2p_l3947_3bdba7f0fb_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_31970____aff94962c9"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_31970____aff94962c9, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_31970____aff94962c9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_31970____aff94962c9 = True
    with state._heap.frame(state, (local_t2p_l3944_24e588108a_0, local_t2p_l3945_ac5a2f3ef6_1, local_t2p_l3946_93fa35773b_2, local_t2p_l3947_3bdba7f0fb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3944_24e588108a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32013____cff4f0f5c2 = False
def fn_chunk_react_virtual_mjs_t2p_fn_32013____cff4f0f5c2(state, local_t2p_l3953_56a970fccb_0, local_t2p_l3954_edf888695b_1, local_t2p_l3955_8a8e7a6926_2, local_t2p_l3956_267d56f0a1_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32013____cff4f0f5c2"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32013____cff4f0f5c2, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32013____cff4f0f5c2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32013____cff4f0f5c2 = True
    with state._heap.frame(state, (local_t2p_l3953_56a970fccb_0, local_t2p_l3954_edf888695b_1, local_t2p_l3955_8a8e7a6926_2, local_t2p_l3956_267d56f0a1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3953_56a970fccb_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d = False
def fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d(state, local_t2p_l4065_f99ebb45b4_0, local_t2p_l4066_0900b02570_1, local_t2p_l4067_3b73f62dc8_2, local_t2p_l4068_ea3e576ffe_3, local_t2p_l4069_acbfb57b1f_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d = True
    with state._heap.frame(state, (local_t2p_l4065_f99ebb45b4_0, local_t2p_l4066_0900b02570_1, local_t2p_l4067_3b73f62dc8_2, local_t2p_l4068_ea3e576ffe_3, local_t2p_l4069_acbfb57b1f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4065_f99ebb45b4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4069_acbfb57b1f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4066_0900b02570_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4067_3b73f62dc8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_32440____aa857bb958(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs__initialization__35857d03c9 = False
def fn_chunk_react_virtual_mjs__initialization__35857d03c9(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs__initialization__35857d03c9"
    global _linked_fn_chunk_react_virtual_mjs__initialization__35857d03c9, unit_010ddc700f9b
    if not _linked_fn_chunk_react_virtual_mjs__initialization__35857d03c9:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        _linked_fn_chunk_react_virtual_mjs__initialization__35857d03c9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs__initialization__4bee67c0ea(state)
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
