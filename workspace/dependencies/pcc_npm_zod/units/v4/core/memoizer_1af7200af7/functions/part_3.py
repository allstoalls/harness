# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a = False
def fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, local_t2p_l143_6d81c35155_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a, unit_232313f05355, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a = True
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, local_t2p_l143_6d81c35155_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("backEdges")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l144_afba9a0f90_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l144_afba9a0f90_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l142_7614050236_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_8b7296fc35.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("STATE")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_13, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l145_0cd52f4c23_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l145_0cd52f4c23_19
                    value_22 = value_21.tag
                    value_23 = value_22 == 0
                    value_24 = value_23
                    if not value_23:
                        value_25 = local_t2p_l145_0cd52f4c23_19
                        value_26 = value_25.tag
                        value_27 = value_26 == 1
                        value_24 = value_27
                    if value_24:
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_29)
                        value_28 = value_29
                    else:
                        value_30 = local_t2p_l145_0cd52f4c23_19
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("backEdges")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_28 = value_33
                    value_34 = _roots.keep(value_28)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = local_t2p_l144_afba9a0f90_8.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("undefined")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_40, value_44)
                        value_46 = not (value_45)
                        value_47 = value_46
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l146_e0c98ecf34_48 = _roots.bind(_Cell(value_48))
                    except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_50 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_50:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_51 = local_t2p_l146_e0c98ecf34_48.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                                    if value_53:
                                        def value_54():
                                            with _roots.heap.statement_context:
                                                value_55 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:401")
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell("isRef")
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell("function isRef(value) {\n    return value !== null && typeof value === \"object\";\n}")
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell(True)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = _Cell(True)
                                                _stmt_stack[-1].append(value_60)
                                                def value_61():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_61()
                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4), (state, ))
                                                value_62 = _roots.keep(value_61())
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_55, value_56, value_57, value_58, value_59, value_60, value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _Cell(value_64)
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_68 = local_t2p_l143_6d81c35155_4.get()
                                                        value_69 = _Cell(value_68)
                                                        value_70 = _Vector([value_69], 1)
                                                        local_t2p_l147_f90dc91665_70 = _roots.bind(_Cell(value_70))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_72 = _roots.keep(local_t2p_l147_f90dc91665_70)
                                                    value_73 = value_72
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell("isRef")
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell(True)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_65, value_67, value_74, value_75, value_76)
                                                _stmt_stack[-1].append(value_77)
                                                local_t2p_l146_e0c98ecf34_48.value = value_77
                                        value_54()
                                    else:
                                        def value_78():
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
                                        value_78()
                                with _roots.heap.statement_context:
                                    value_79 = local_t2p_l146_e0c98ecf34_48.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_80)
                                    if value_81:
                                        def value_82():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l144_afba9a0f90_8.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        local_t2p_l148_6d4368a803_85 = value_85
                                                        _roots.scopes[-1].append(local_t2p_l148_6d4368a803_85)
                                                    with _roots.heap.statement_context:
                                                        value_87 = local_t2p_l148_6d4368a803_85
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = "has"
                                                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        local_t2p_l149_a3697c3e83_92 = value_92
                                                        _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_92)
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l148_6d4368a803_85
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l149_a3697c3e83_92
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        local_t2p_l150_e87f8ce08f_98 = value_98
                                                        _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_98)
                                                    value_100 = local_t2p_l150_e87f8ce08f_98
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = local_t2p_l148_6d4368a803_85
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = local_t2p_l149_a3697c3e83_92
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_106 = local_t2p_l143_6d81c35155_4.get()
                                                            value_107 = _Cell(value_106)
                                                            value_108 = _Vector([value_107], 1)
                                                            local_t2p_l151_9fc4f6207a_108 = _roots.bind(_Cell(value_108))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_110 = _roots.keep(local_t2p_l151_9fc4f6207a_108)
                                                        value_111 = value_110
                                                    value_112 = _Cell(value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = value_113
                                                local_t2p_l146_e0c98ecf34_48.value = value_114
                                        value_82()
                                    else:
                                        def value_115():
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
                                        value_115()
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
                    value_116 = local_t2p_l146_e0c98ecf34_48.get()
                    _stmt_stack[-1].append(value_116)
                    value_117 = value_116
                _roots.operands[0].append(value_117)
                return value_117
            try:
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_118)
                return value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e, unit_5f1acd6a945c, unit_8b34cb6ffd73, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, local_t2p_l255_f3b5395029_3, local_t2p_l256_f6bd75e590_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368, unit_c5fed1039dd5, unit_dd267c808d1e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_e as unit_dd267c808d1e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368 = True
    with state._heap.frame(state, (local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, local_t2p_l255_f3b5395029_3, local_t2p_l256_f6bd75e590_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l252_8ef0626be3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l256_f6bd75e590_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l253_976a7ba71d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l254_9eb1c5a67d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l256_f6bd75e590_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4(state, local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, local_t2p_l342_b343c6b969_2, local_t2p_l343_a5205c3b57_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4, unit_5ab74dba4ee6, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_1 as unit_5ab74dba4ee6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4 = True
    with state._heap.frame(state, (local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, local_t2p_l342_b343c6b969_2, local_t2p_l343_a5205c3b57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l341_e05c5baa67_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l343_a5205c3b57_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l340_8671252379_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l343_a5205c3b57_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_c4232a743a(state, value_6, value_8, value_10, value_15)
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
