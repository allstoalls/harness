# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe = False
def fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe(state) -> None:
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_service_ts_Service_498_0ed31409b8.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("Service")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1_135d58562b_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l2_2f5406a576_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2_2f5406a576_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Service")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1_135d58562b_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1, argument2, argument3):
                                return fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2_2f5406a576_7
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_9, value_16, value_18)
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
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3_4724bf89c3_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("prototype")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4_683efe3e44_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4_683efe3e44_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l4_683efe3e44_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("symbols")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("symbols")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_29, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("filter")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("")
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(1.0)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1_135d58562b_5
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        def value_43(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_44 = capture0.get()
                                value_45 = _Cell(value_44)
                                return value_43(value_45)
                            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911), (state, capture0,))
                        value_46 = _roots.keep(value_43(value_42))
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_39, value_40, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("method")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_27, value_38, value_49, value_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l4_683efe3e44_24
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("symbols")
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("symbols")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_55, value_56, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("extend")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell("")
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(1.0)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l1_135d58562b_5
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        def value_69(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_70 = capture0.get()
                                value_71 = _Cell(value_70)
                                return value_69(value_71)
                            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025), (state, capture0,))
                        value_72 = _roots.keep(value_69(value_68))
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_65, value_66, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("method")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_53, value_64, value_75, value_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l4_683efe3e44_24
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("symbols")
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("symbols")
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_81, value_82, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("mergeIntercept")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("")
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(0.0)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l1_135d58562b_5
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        def value_95(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_96 = capture0.get()
                                value_97 = _Cell(value_96)
                                return value_95(value_97)
                            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1), (state, capture0,))
                        value_98 = _roots.keep(value_95(value_94))
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_91, value_92, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("method")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_79, value_90, value_101, value_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l4_683efe3e44_24
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("symbols")
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("symbols")
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_107, value_108, value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("resolveIntercept")
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_111, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("")
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(0.0)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l1_135d58562b_5
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        def value_121(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_122 = capture0.get()
                                value_123 = _Cell(value_122)
                                return value_121(value_123)
                            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739), (state, capture0,))
                        value_124 = _roots.keep(value_121(value_120))
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_117, value_118, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("method")
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_105, value_116, value_127, value_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l3_4724bf89c3_19
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(True)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_132, value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("hasInstance")
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_135, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("")
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(1.0)
                        _stmt_stack[-1].append(value_142)
                        value_143 = local_t2p_l1_135d58562b_5
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        def value_145(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_146 = capture0.get()
                                value_147 = _Cell(value_146)
                                return value_145(value_147)
                            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593), (state, capture0,))
                        value_148 = _roots.keep(value_145(value_144))
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_141, value_142, value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("method")
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_131, value_140, value_151, value_152)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l1_135d58562b_5
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l3_4724bf89c3_19
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_155, value_157)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_159 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l5_b0cb50bf84_159 = value_159
                                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_159)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_161 = local_t2p_l3_4724bf89c3_19
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell("init")
                                _stmt_stack[-1].append(value_163)
                                value_164 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell("symbols")
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell("symbols")
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_165, value_166, value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell("init")
                                _stmt_stack[-1].append(value_170)
                                value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_162, value_163, value_172)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_174 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l6_67104717c4_174 = value_174
                                _roots.scopes[-1].append(local_t2p_l6_67104717c4_174)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_176 = local_t2p_l3_4724bf89c3_19
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell("check")
                                _stmt_stack[-1].append(value_178)
                                value_179 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell("symbols")
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell("symbols")
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_180, value_181, value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell("check")
                                _stmt_stack[-1].append(value_185)
                                value_186 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_184, value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_177, value_178, value_187)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_189 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l7_cf2c831fd4_189 = value_189
                                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_189)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_191 = local_t2p_l3_4724bf89c3_19
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell("invoke")
                                _stmt_stack[-1].append(value_193)
                                value_194 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell("symbols")
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell("symbols")
                                _stmt_stack[-1].append(value_197)
                                value_198 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_195, value_196, value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell("invoke")
                                _stmt_stack[-1].append(value_200)
                                value_201 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_199, value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_192, value_193, value_202)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_204 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l8_73d7c64049_204 = value_204
                                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_204)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_206 = local_t2p_l3_4724bf89c3_19
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell("metadata")
                                _stmt_stack[-1].append(value_208)
                                value_209 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell("symbols")
                                _stmt_stack[-1].append(value_211)
                                value_212 = _Cell("symbols")
                                _stmt_stack[-1].append(value_212)
                                value_213 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_210, value_211, value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = _Cell("metadata")
                                _stmt_stack[-1].append(value_215)
                                value_216 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_214, value_215)
                                _stmt_stack[-1].append(value_216)
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_207, value_208, value_217)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_219 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l9_48b1474cb7_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_219)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_221 = local_t2p_l3_4724bf89c3_19
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = _Cell("extend")
                                _stmt_stack[-1].append(value_223)
                                value_224 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_224)
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = _Cell("symbols")
                                _stmt_stack[-1].append(value_226)
                                value_227 = _Cell("symbols")
                                _stmt_stack[-1].append(value_227)
                                value_228 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_225, value_226, value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = _Cell("extend")
                                _stmt_stack[-1].append(value_230)
                                value_231 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_229, value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                value_233 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_222, value_223, value_232)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_234 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l10_bfb1783f2d_234 = value_234
                                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_234)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_236 = local_t2p_l3_4724bf89c3_19
                                value_237 = _Cell(value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell("tracker")
                                _stmt_stack[-1].append(value_238)
                                value_239 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_239)
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = _Cell("symbols")
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell("symbols")
                                _stmt_stack[-1].append(value_242)
                                value_243 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_240, value_241, value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell(value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = _Cell("tracker")
                                _stmt_stack[-1].append(value_245)
                                value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_244, value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_237, value_238, value_247)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_249 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l11_3de17e38ad_249 = value_249
                                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_249)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_251 = local_t2p_l3_4724bf89c3_19
                                value_252 = _Cell(value_251)
                                _stmt_stack[-1].append(value_252)
                                value_253 = _Cell("mergeIntercept")
                                _stmt_stack[-1].append(value_253)
                                value_254 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_254)
                                value_255 = _Cell(value_254)
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell("symbols")
                                _stmt_stack[-1].append(value_256)
                                value_257 = _Cell("symbols")
                                _stmt_stack[-1].append(value_257)
                                value_258 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_255, value_256, value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = _Cell(value_258)
                                _stmt_stack[-1].append(value_259)
                                value_260 = _Cell("mergeIntercept")
                                _stmt_stack[-1].append(value_260)
                                value_261 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_259, value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_252, value_253, value_262)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_264 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l12_ce5cecb714_264 = value_264
                                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_264)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_266 = local_t2p_l3_4724bf89c3_19
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell("resolveIntercept")
                                _stmt_stack[-1].append(value_268)
                                value_269 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = _Cell("symbols")
                                _stmt_stack[-1].append(value_271)
                                value_272 = _Cell("symbols")
                                _stmt_stack[-1].append(value_272)
                                value_273 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_270, value_271, value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell("resolveIntercept")
                                _stmt_stack[-1].append(value_275)
                                value_276 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_274, value_275)
                                _stmt_stack[-1].append(value_276)
                                value_277 = _Cell(value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_267, value_268, value_277)
                            except (_Return, _Thrown) as _stmt_error:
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
                    value_279 = local_t2p_l3_4724bf89c3_19
                    value_280 = value_279
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_281)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841 = False
def fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_b692c8740207, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                value_8 = _Cell(value_7)
                value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
                local_t2p_l13_7c5e0b83ce_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l13_7c5e0b83ce_9
                _roots.operands[0].append(value_11)
                return value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc = False
def fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc(state) -> None:
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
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
                value_4 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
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
                value_7 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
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

_linked_fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf = False
def fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Service")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("Service_498")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501(state)
                    def clone():
                        return value_5()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l14_1e0578a88a_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l14_1e0578a88a_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__b732360b06 = False
def fn_vendor_cordis_src_service_ts_t2p_module__b732360b06(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__b732360b06"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__b732360b06, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__b732360b06:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__b732360b06 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isNullable")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5(state)
                    def clone():
                        return value_10()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Context")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./context.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3(state)
                    def clone():
                        return value_17()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("locate")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./reflect.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5(state)
                    def clone():
                        return value_24()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("createCallable")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state)
                    def clone():
                        return value_31()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("joinPrototype")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state)
                    def clone():
                        return value_38()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state)
                    def clone():
                        return value_45()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("symbols")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state)
                    def clone():
                        return value_52()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56], 8))
                local_t2p_l15_c11a0aeb31_57 = _roots.bind(_Cell(value_57))
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l15_c11a0aeb31_57
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5 = False
def fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3 = False
def fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3:
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5 = False
def fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5:
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b = False
def fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad = False
def fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l18_8601e4b9fd_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("symbols")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("symbols")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("isolate")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_5, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l17_abcbcd630c_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("name")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l17_abcbcd630c_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("ctx")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("symbols")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("symbols")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("isolate")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_28, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l17_abcbcd630c_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("name")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_39, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_23, value_46)
                value_48 = value_47
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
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
            try:
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911 = False
def fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911 = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l20_414de710bd_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21_5df930dc86_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0 = False
def fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0 = True
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("self")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l25_e68f9c066f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l25_e68f9c066f_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l23_70c7383ef8_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("Service")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("invoke")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_14, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_26 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("createCallable")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell("createCallable")
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_27, value_28, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_34 = local_t2p_l23_70c7383ef8_1.get()
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell(value_34)
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = _Cell("name")
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = local_t2p_l23_70c7383ef8_1.get()
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = local_t2p_l23_70c7383ef8_1.get()
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_44, value_45, value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _Cell("tracker")
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_42, value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _Cell(value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _roots.keep(_Vector([value_38, value_40, value_53], 3))
                                            local_t2p_l26_3953cfda15_54 = _roots.bind(_Cell(value_54))
                                        value_56 = _roots.keep(local_t2p_l26_3953cfda15_54)
                                        value_57 = value_56
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell("createCallable")
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(True)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_31, value_33, value_58, value_59, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l27_bbe1d21ecf_61 = value_61
                                    _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l25_e68f9c066f_6
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l27_bbe1d21ecf_61
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_66)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_68 = local_t2p_l27_bbe1d21ecf_61
                                value_69 = value_68
                            value_70 = _roots.keep(value_69)
                    except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_71 = _Cell("Object")
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(True)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_71, value_72)
                                            _stmt_stack[-1].append(value_73)
                                            local_t2p_l28_fa5f01525c_73 = value_73
                                            _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_73)
                                        with _roots.heap.statement_context:
                                            value_75 = local_t2p_l28_fa5f01525c_73
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = "create"
                                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_76, value_79)
                                            _stmt_stack[-1].append(value_80)
                                            local_t2p_l29_4c5d1997b2_80 = value_80
                                            _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_80)
                                        with _roots.heap.statement_context:
                                            value_82 = local_t2p_l28_fa5f01525c_73
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = local_t2p_l29_4c5d1997b2_80
                                            value_85 = _Cell(value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_83, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            local_t2p_l30_f4b3324412_86 = value_86
                                            _roots.scopes[-1].append(local_t2p_l30_f4b3324412_86)
                                        value_88 = local_t2p_l30_f4b3324412_86
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l28_fa5f01525c_73
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l29_4c5d1997b2_80
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        def value_94():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_95 = local_t2p_l23_70c7383ef8_1.get()
                                                    value_96 = _Cell(value_95)
                                                    value_97 = _Vector([value_96], 1)
                                                    local_t2p_l31_c45a39a612_97 = _roots.bind(_Cell(value_97))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_99 = _roots.keep(local_t2p_l31_c45a39a612_97)
                                                value_100 = value_99
                                            return value_100
                                        value_101 = _roots.keep(value_94())
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_89, value_91, value_93, value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = value_103
                                    local_t2p_l32_adacdc6612_104 = value_104
                                    _roots.scopes[-1].append(local_t2p_l32_adacdc6612_104)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l25_e68f9c066f_6
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l32_adacdc6612_104
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_107, value_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_111 = local_t2p_l32_adacdc6612_104
                                value_112 = value_111
                            value_113 = _roots.keep(value_112)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_114 = _Cell("Object")
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(True)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_114, value_115)
                        _stmt_stack[-1].append(value_116)
                        local_t2p_l33_2273933e52_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l33_2273933e52_116)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l33_2273933e52_116
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = "assign"
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_119, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l34_ff37ecc8ca_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_123)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l33_2273933e52_116
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l34_ff37ecc8ca_123
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_126, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l35_b2aa569bbd_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_129)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = local_t2p_l35_b2aa569bbd_129
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = local_t2p_l33_2273933e52_116
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = local_t2p_l34_ff37ecc8ca_123
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_137 = local_t2p_l25_e68f9c066f_6
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = local_t2p_l24_80c640f929_2.get()
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = _roots.keep(_Vector([value_140, value_142], 2))
                            local_t2p_l36_817f2a98e4_143 = _roots.bind(_Cell(value_143))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_145 = _roots.keep(local_t2p_l36_817f2a98e4_143)
                        value_146 = value_145
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_132, value_134, value_136, value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = value_148
                _roots.operands[0].append(value_149)
                return value_149
            except (_Return, _Thrown) as _stmt_error:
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
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_150)
                return value_150
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025 = False
def fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l38_1ba6fabe56_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l39_f5e4bdac94_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139 = False
def fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139 = True
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("Object")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(True)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l43_afdf41e8b9_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l43_afdf41e8b9_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "assign"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l44_98e87f3811_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l43_afdf41e8b9_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l44_98e87f3811_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l45_43479e4ff3_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l45_43479e4ff3_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l43_afdf41e8b9_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l44_98e87f3811_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l46_1d7e83e9bb_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l46_1d7e83e9bb_27.get()
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l47_e24738c294_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l47_e24738c294_30)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = local_t2p_l47_e24738c294_30
                                value_33 = value_32
                            value_34 = value_29.capacity
                            try:
                                value_29.cells.append(_Cell(value_33))
                                value_35 = len(value_29.cells)
                                value_29.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                                if value_29.capacity != value_34:
                                    value_29.owner = object()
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
                        _stmt_stack.append([])
                        try:
                            value_36 = _roots.keep(local_t2p_l46_1d7e83e9bb_27)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l42_cf6373f4d7_2.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_37, value_39)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l46_1d7e83e9bb_27)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_43)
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

_linked_fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1 = False
def fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1 = True
    with state._heap.frame(state, (local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l49_dfa465f779_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l50_a93244f920_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4 = False
def fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4, unit_232313f05355, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b692c8740207, unit_b9f644c79035, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4 = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("values")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l53_5fc9cb59f5_5 = value_5
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = _Cell("intercept")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l54_0591951947_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("value")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l55_88de113ff7_13 = value_13
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("merge")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l56_3eec12e389_17 = value_17
                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l53_5fc9cb59f5_5
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l57_b6d032597d_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l57_b6d032597d_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l54_0591951947_9.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l52_4223434bf1_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("ctx")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("Context")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("Context")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_37, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("intercept")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_35, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l54_0591951947_9.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l52_4223434bf1_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("name")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_56)
                        value_58 = value_57
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_51, value_60)
                        value_62 = value_61
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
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
                    if not value_66:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_67 = _Cell("Object")
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(True)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_67, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    local_t2p_l58_6c79e4146d_69 = value_69
                                    _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_69)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l58_6c79e4146d_69
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = "hasOwn"
                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_72, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l59_1390630493_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l59_1390630493_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l58_6c79e4146d_69
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l59_1390630493_76
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_79, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    local_t2p_l60_9f8a8b22eb_82 = value_82
                                    _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_82)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_84 = local_t2p_l60_9f8a8b22eb_82
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = local_t2p_l58_6c79e4146d_69
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = local_t2p_l59_1390630493_76
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_90 = local_t2p_l54_0591951947_9.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = local_t2p_l52_4223434bf1_1.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell("name")
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _roots.keep(_Vector([value_93, value_98], 2))
                                        local_t2p_l61_2f58a2b6a6_99 = _roots.bind(_Cell(value_99))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_101 = _roots.keep(local_t2p_l61_2f58a2b6a6_99)
                                    value_102 = value_101
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_85, value_87, value_89, value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = value_104
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                            if value_107:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_108 = local_t2p_l53_5fc9cb59f5_5
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109)
                                            _stmt_stack[-1].append(value_110)
                                            local_t2p_l62_b3013a9588_110 = value_110
                                            _roots.scopes[-1].append(local_t2p_l62_b3013a9588_110)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_112 = local_t2p_l62_b3013a9588_110
                                            value_113 = _Cell(value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = "unshift"
                                            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell(value_115)
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_113, value_116)
                                            _stmt_stack[-1].append(value_117)
                                            local_t2p_l63_db453540ac_117 = value_117
                                            _roots.scopes[-1].append(local_t2p_l63_db453540ac_117)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_119 = local_t2p_l62_b3013a9588_110
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = local_t2p_l63_db453540ac_117
                                            value_122 = _Cell(value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_120, value_122)
                                            _stmt_stack[-1].append(value_123)
                                            local_t2p_l64_adcd6ff785_123 = value_123
                                            _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_123)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_125 = local_t2p_l64_adcd6ff785_123
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = local_t2p_l62_b3013a9588_110
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = local_t2p_l63_db453540ac_117
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        def value_131():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_132 = local_t2p_l54_0591951947_9.get()
                                                    _stmt_stack[-1].append(value_132)
                                                    value_133 = _Cell(value_132)
                                                    _stmt_stack[-1].append(value_133)
                                                    value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = _Cell(value_134)
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = local_t2p_l52_4223434bf1_1.get()
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = _Cell(value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = _Cell("name")
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_137, value_138)
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_135, value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = _Cell(value_141)
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = _roots.keep(_Vector([value_142], 1))
                                                    local_t2p_l65_f9c133897b_143 = _roots.bind(_Cell(value_143))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_145 = _roots.keep(local_t2p_l65_f9c133897b_143)
                                                value_146 = value_145
                                            return value_146
                                        value_147 = _roots.keep(value_131())
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_126, value_128, value_130, value_148)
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
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_151():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_152 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_152)
                                                    value_153 = _Cell(True)
                                                    _stmt_stack[-1].append(value_153)
                                                    value_154 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_152, value_153)
                                                    _stmt_stack[-1].append(value_154)
                                                    local_t2p_l66_5e235f308e_154 = value_154
                                                    _roots.scopes[-1].append(local_t2p_l66_5e235f308e_154)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_156 = local_t2p_l66_5e235f308e_154
                                                    value_157 = _Cell(value_156)
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = "getPrototypeOf"
                                                    value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = _Cell(value_159)
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_157, value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    local_t2p_l67_c324e1f797_161 = value_161
                                                    _roots.scopes[-1].append(local_t2p_l67_c324e1f797_161)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_163 = local_t2p_l66_5e235f308e_154
                                                    value_164 = _Cell(value_163)
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = local_t2p_l67_c324e1f797_161
                                                    value_166 = _Cell(value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_164, value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    local_t2p_l68_7c1e8a52bd_167 = value_167
                                                    _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_167)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_169 = local_t2p_l68_7c1e8a52bd_167
                                                value_170 = _Cell(value_169)
                                                _stmt_stack[-1].append(value_170)
                                                value_171 = local_t2p_l66_5e235f308e_154
                                                value_172 = _Cell(value_171)
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = local_t2p_l67_c324e1f797_161
                                                value_174 = _Cell(value_173)
                                                _stmt_stack[-1].append(value_174)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_175 = local_t2p_l54_0591951947_9.get()
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = _Cell(value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _roots.keep(_Vector([value_178], 1))
                                                        local_t2p_l69_b7c6e616fa_179 = _roots.bind(_Cell(value_179))
                                                    value_181 = _roots.keep(local_t2p_l69_b7c6e616fa_179)
                                                    value_182 = value_181
                                                value_183 = _Cell(value_182)
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_170, value_172, value_174, value_183)
                                                _stmt_stack[-1].append(value_184)
                                                value_185 = value_184
                                            return value_185
                                        value_186 = _roots.keep(value_151())
                                        local_t2p_l70_df915044d4_186 = value_186
                                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_186)
                                    _stmt_stack.append([])
                                    try:
                                        value_188 = local_t2p_l54_0591951947_9.get()
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = local_t2p_l70_df915044d4_186
                                        value_191 = _Cell(value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_189, value_191)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_193 = local_t2p_l70_df915044d4_186
                                    value_194 = value_193
                                value_195 = _roots.keep(value_194)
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
                value_196 = local_t2p_l55_88de113ff7_13
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_198 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell("locate")
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell("locate")
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_199, value_200, value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_206 = local_t2p_l52_4223434bf1_1.get()
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_209, value_210, value_211)
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = _Cell("caller")
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_213, value_214)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = _Cell(value_215)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_207, value_216)
                                        _stmt_stack[-1].append(value_217)
                                        local_t2p_l71_410ee583b3_217 = value_217
                                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_217)
                                    value_219 = local_t2p_l71_410ee583b3_217
                                    value_220 = value_219.tag
                                    value_221 = value_220 == 0
                                    value_222 = value_221
                                    if not value_221:
                                        value_223 = local_t2p_l71_410ee583b3_217
                                        value_224 = value_223.tag
                                        value_225 = value_224 == 1
                                        value_222 = value_225
                                    if value_222:
                                        value_227 = local_t2p_l52_4223434bf1_1.get()
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = _Cell("ctx")
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_228, value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_226 = value_230
                                    else:
                                        value_231 = local_t2p_l71_410ee583b3_217
                                        value_226 = value_231
                                    value_232 = _roots.keep(value_226)
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = local_t2p_l52_4223434bf1_1.get()
                                _stmt_stack[-1].append(value_234)
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = _Cell("name")
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_235, value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell(value_237)
                                _stmt_stack[-1].append(value_238)
                                value_239 = _roots.keep(_Vector([value_233, value_238], 2))
                                local_t2p_l72_8a8b358134_239 = _roots.bind(_Cell(value_239))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_241 = _roots.keep(local_t2p_l72_8a8b358134_239)
                            value_242 = value_241
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("locate")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(True)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_203, value_205, value_243, value_244, value_245)
                        _stmt_stack[-1].append(value_246)
                        local_t2p_l73_0c46b7f83c_246 = value_246
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_246)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_248 = local_t2p_l73_0c46b7f83c_246
                    value_249 = value_248.tag
                    value_250 = value_249 == 0
                    value_251 = value_250
                    if not value_250:
                        value_252 = local_t2p_l73_0c46b7f83c_246
                        value_253 = value_252.tag
                        value_254 = value_253 == 1
                        value_251 = value_254
                    if value_251:
                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_256)
                        value_255 = value_256
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_257 = local_t2p_l73_0c46b7f83c_246
                                value_258 = _Cell(value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = _Cell("fiber")
                                _stmt_stack[-1].append(value_259)
                                value_260 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_258, value_259)
                                _stmt_stack[-1].append(value_260)
                                local_t2p_l74_dfd2936577_260 = value_260
                                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_260)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_262 = local_t2p_l74_dfd2936577_260
                            value_263 = value_262.tag
                            value_264 = value_263 == 0
                            value_265 = value_264
                            if not value_264:
                                value_266 = local_t2p_l74_dfd2936577_260
                                value_267 = value_266.tag
                                value_268 = value_267 == 1
                                value_265 = value_268
                            if value_265:
                                value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_270)
                                value_269 = value_270
                            else:
                                value_271 = local_t2p_l74_dfd2936577_260
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = _Cell("inject")
                                _stmt_stack[-1].append(value_273)
                                value_274 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_272, value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = local_t2p_l52_4223434bf1_1.get()
                                _stmt_stack[-1].append(value_276)
                                value_277 = _Cell(value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = _Cell("name")
                                _stmt_stack[-1].append(value_278)
                                value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_277, value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_275, value_280)
                                _stmt_stack[-1].append(value_281)
                                value_269 = value_281
                            value_282 = _roots.keep(value_269)
                        value_255 = value_282
                    value_283 = _roots.keep(value_255)
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_197, value_284)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_286 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell("isNullable")
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell("isNullable")
                _stmt_stack[-1].append(value_289)
                value_290 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_287, value_288, value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_294 = local_t2p_l55_88de113ff7_13
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = _roots.keep(_Vector([value_297], 1))
                        local_t2p_l75_8904cfc5f1_298 = _roots.bind(_Cell(value_298))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_300 = _roots.keep(local_t2p_l75_8904cfc5f1_298)
                    value_301 = value_300
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell("isNullable")
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell(True)
                _stmt_stack[-1].append(value_304)
                value_305 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_291, value_293, value_302, value_303, value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_306)
                value_308 = not (value_307)
                value_309 = value_308
                value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_309,))
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_311)
                if value_312:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_313 = local_t2p_l53_5fc9cb59f5_5
                                value_314 = _Cell(value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_314)
                                _stmt_stack[-1].append(value_315)
                                local_t2p_l76_7abea40ec6_315 = value_315
                                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_315)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_317 = local_t2p_l76_7abea40ec6_315
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = "unshift"
                                value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                                _stmt_stack[-1].append(value_320)
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_318, value_321)
                                _stmt_stack[-1].append(value_322)
                                local_t2p_l77_93acd82ba8_322 = value_322
                                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_322)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_324 = local_t2p_l76_7abea40ec6_315
                                value_325 = _Cell(value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = local_t2p_l77_93acd82ba8_322
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_325, value_327)
                                _stmt_stack[-1].append(value_328)
                                local_t2p_l78_74f2c69a00_328 = value_328
                                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_328)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_330 = local_t2p_l78_74f2c69a00_328
                            value_331 = _Cell(value_330)
                            _stmt_stack[-1].append(value_331)
                            value_332 = local_t2p_l76_7abea40ec6_315
                            value_333 = _Cell(value_332)
                            _stmt_stack[-1].append(value_333)
                            value_334 = local_t2p_l77_93acd82ba8_322
                            value_335 = _Cell(value_334)
                            _stmt_stack[-1].append(value_335)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_336 = local_t2p_l55_88de113ff7_13
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _roots.keep(_Vector([value_339], 1))
                                    local_t2p_l79_e582939d8a_340 = _roots.bind(_Cell(value_340))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_342 = _roots.keep(local_t2p_l79_e582939d8a_340)
                                value_343 = value_342
                            value_344 = _Cell(value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_331, value_333, value_335, value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = value_345
                    except (_Return, _Thrown) as _stmt_error:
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
                value_347 = local_t2p_l56_3eec12e389_17
                value_348 = _Cell(value_347)
                _stmt_stack[-1].append(value_348)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_349 = local_t2p_l52_4223434bf1_1.get()
                        _stmt_stack[-1].append(value_349)
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell("symbols")
                        _stmt_stack[-1].append(value_353)
                        value_354 = _Cell("symbols")
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_352, value_353, value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell("mergeIntercept")
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_356, value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        value_360 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_350, value_359)
                        _stmt_stack[-1].append(value_360)
                        local_t2p_l80_57d75c6e32_360 = value_360
                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_360)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_362 = local_t2p_l80_57d75c6e32_360
                    value_363 = value_362.tag
                    value_364 = value_363 == 0
                    value_365 = value_364
                    if not value_364:
                        value_366 = local_t2p_l80_57d75c6e32_360
                        value_367 = value_366.tag
                        value_368 = value_367 == 1
                        value_365 = value_368
                    if value_365:
                        value_370 = local_t2p_l51_495981ac44_0.get()
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell("Service")
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_371, value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell("prototype")
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_374, value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_378)
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell("symbols")
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell("symbols")
                        _stmt_stack[-1].append(value_381)
                        value_382 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_379, value_380, value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = _Cell("mergeIntercept")
                        _stmt_stack[-1].append(value_384)
                        value_385 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_383, value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = _Cell(value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_377, value_386)
                        _stmt_stack[-1].append(value_387)
                        value_369 = value_387
                    else:
                        value_388 = local_t2p_l80_57d75c6e32_360
                        value_369 = value_388
                    value_389 = _roots.keep(value_369)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_348, value_390)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_392 = local_t2p_l56_3eec12e389_17
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393)
                        _stmt_stack[-1].append(value_394)
                        local_t2p_l81_ac80d6242e_394 = value_394
                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_394)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_396 = local_t2p_l81_ac80d6242e_394
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = "apply"
                        value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_398,))
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_397, value_400)
                        _stmt_stack[-1].append(value_401)
                        local_t2p_l82_620cd159b2_401 = value_401
                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_401)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_403 = local_t2p_l81_ac80d6242e_394
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = local_t2p_l82_620cd159b2_401
                        value_406 = _Cell(value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_404, value_406)
                        _stmt_stack[-1].append(value_407)
                        local_t2p_l83_8862fa430a_407 = value_407
                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_407)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_409 = local_t2p_l83_8862fa430a_407
                    value_410 = _Cell(value_409)
                    _stmt_stack[-1].append(value_410)
                    value_411 = local_t2p_l81_ac80d6242e_394
                    value_412 = _Cell(value_411)
                    _stmt_stack[-1].append(value_412)
                    value_413 = local_t2p_l82_620cd159b2_401
                    value_414 = _Cell(value_413)
                    _stmt_stack[-1].append(value_414)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_415 = local_t2p_l52_4223434bf1_1.get()
                            _stmt_stack[-1].append(value_415)
                            value_416 = _Cell(value_415)
                            _stmt_stack[-1].append(value_416)
                            value_417 = local_t2p_l53_5fc9cb59f5_5
                            value_418 = _Cell(value_417)
                            _stmt_stack[-1].append(value_418)
                            value_419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_418)
                            _stmt_stack[-1].append(value_419)
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            value_421 = _roots.keep(_Vector([value_416, value_420], 2))
                            local_t2p_l84_b80febd6a6_421 = _roots.bind(_Cell(value_421))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_423 = _roots.keep(local_t2p_l84_b80febd6a6_421)
                        value_424 = value_423
                    value_425 = _Cell(value_424)
                    _stmt_stack[-1].append(value_425)
                    value_426 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_410, value_412, value_414, value_425)
                    _stmt_stack[-1].append(value_426)
                    value_427 = value_426
                _roots.operands[0].append(value_427)
                return value_427
            except (_Return, _Thrown) as _stmt_error:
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
                value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_428)
                return value_428
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739"
    with state._heap.frame(state, (local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l85_d19e62c43f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l86_e42fdd540d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4(state, value_5, value_7)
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

_linked_fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c = False
def fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c = True
    with state._heap.frame(state, (local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("constructor")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l91_73f9084c56_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l90_7eadb0def4_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                value_11 = not (value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    try:
                        value_16 = False
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = local_t2p_l91_73f9084c56_6.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l90_7eadb0def4_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("constructor")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l91_73f9084c56_6.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                        value_31 = value_30
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_31:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_32():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_33 = local_t2p_l91_73f9084c56_6.get()
                                                    _stmt_stack[-1].append(value_33)
                                                    value_34 = _Cell(value_33)
                                                    _stmt_stack[-1].append(value_34)
                                                    value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                                                    _stmt_stack[-1].append(value_35)
                                                    value_36 = _Cell(value_35)
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = _Cell("prototype")
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    local_t2p_l92_887e886a3b_38 = value_38
                                                    _roots.scopes[-1].append(local_t2p_l92_887e886a3b_38)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_40 = local_t2p_l92_887e886a3b_38
                                                value_41 = value_40.tag
                                                value_42 = value_41 == 0
                                                value_43 = value_42
                                                if not value_42:
                                                    value_44 = local_t2p_l92_887e886a3b_38
                                                    value_45 = value_44.tag
                                                    value_46 = value_45 == 1
                                                    value_43 = value_46
                                                if value_43:
                                                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_48)
                                                    value_47 = value_48
                                                else:
                                                    value_49 = local_t2p_l92_887e886a3b_38
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell("constructor")
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_47 = value_52
                                                value_53 = _roots.keep(value_47)
                                            return value_53
                                        value_54 = _roots.keep(value_32())
                                        local_t2p_l93_bae8f70828_54 = value_54
                                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_54)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_56 = local_t2p_l91_73f9084c56_6.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l93_bae8f70828_54
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_57, value_59)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_61 = local_t2p_l93_bae8f70828_54
                                    value_62 = value_61
                                value_63 = _roots.keep(value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l91_73f9084c56_6.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l89_8ab40717a2_1.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_67, value_69)
                            value_71 = value_70
                            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                            if value_74:
                                try:
                                    value_75 = True
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                                    _roots.operands[0].append(value_76)
                                    return value_76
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
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_77 = local_t2p_l91_73f9084c56_6.get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell("constructor")
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_78, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        local_t2p_l94_457d2acd90_80 = value_80
                                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_80)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_82 = local_t2p_l94_457d2acd90_80
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_83)
                                    if value_84:
                                        def value_86():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_87 = _Cell("Object")
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = _Cell(True)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_87, value_88)
                                                            _stmt_stack[-1].append(value_89)
                                                            local_t2p_l95_83189293b8_89 = value_89
                                                            _roots.scopes[-1].append(local_t2p_l95_83189293b8_89)
                                                        with _roots.heap.statement_context:
                                                            value_91 = local_t2p_l95_83189293b8_89
                                                            value_92 = _Cell(value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = "getPrototypeOf"
                                                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            local_t2p_l96_15cb31a92e_96 = value_96
                                                            _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_96)
                                                        with _roots.heap.statement_context:
                                                            value_98 = local_t2p_l95_83189293b8_89
                                                            value_99 = _Cell(value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = local_t2p_l96_15cb31a92e_96
                                                            value_101 = _Cell(value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                                                            _stmt_stack[-1].append(value_102)
                                                            local_t2p_l97_710aa6b62f_102 = value_102
                                                            _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_102)
                                                        value_104 = local_t2p_l97_710aa6b62f_102
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = local_t2p_l95_83189293b8_89
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = local_t2p_l96_15cb31a92e_96
                                                        value_109 = _Cell(value_108)
                                                        _stmt_stack[-1].append(value_109)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_110 = local_t2p_l91_73f9084c56_6.get()
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = _Cell(value_110)
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = _Cell(value_112)
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = _roots.keep(_Vector([value_113], 1))
                                                                local_t2p_l98_fb80d8a83a_114 = _roots.bind(_Cell(value_114))
                                                            value_116 = _roots.keep(local_t2p_l98_fb80d8a83a_114)
                                                            value_117 = value_116
                                                        value_118 = _Cell(value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = value_119
                                                    local_t2p_l99_92f082e013_120 = value_120
                                                    _roots.scopes[-1].append(local_t2p_l99_92f082e013_120)
                                                _stmt_stack.append([])
                                                try:
                                                    value_122 = local_t2p_l91_73f9084c56_6.get()
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = local_t2p_l99_92f082e013_120
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_123, value_125)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_127 = local_t2p_l99_92f082e013_120
                                                value_128 = value_127
                                            return value_128
                                        value_129 = _roots.keep(value_86())
                                        value_85 = value_129
                                    else:
                                        value_130 = local_t2p_l94_457d2acd90_80
                                        value_85 = value_130
                                    value_131 = _roots.keep(value_85)
                                value_132 = _roots.keep(value_131)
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
            try:
                value_133 = False
                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_133,))
                _roots.operands[0].append(value_134)
                return value_134
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593 = False
def fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593 = True
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l100_b145b592de_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l101_11840e347f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l102_cfdbf1cea5_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582 = False
def fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3, local_t2p_l107_4e12ac27c8_4):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582 = True
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3, local_t2p_l107_4e12ac27c8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l104_7e36effbcb_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("ctx")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l105_94afa48e74_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_7, value_8, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l104_7e36effbcb_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("name")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_13, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("self")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l108_d9cd7b3475_20 = value_20
                _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("tracker")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l109_9cb708f1bd_24 = value_24
                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        try:
                            value_26 = local_t2p_l106_ce297db04e_3.get()
                            local_t2p_l110_ea352cdc7a_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_26)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_28 = local_t2p_l110_ea352cdc7a_26
                        value_29 = value_28.tag
                        value_30 = value_29 == 0
                        value_31 = value_30
                        if not value_30:
                            value_32 = local_t2p_l110_ea352cdc7a_26
                            value_33 = value_32.tag
                            value_34 = value_33 == 1
                            value_31 = value_34
                        if value_31:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l104_7e36effbcb_1.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = "provide"
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_40, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l111_90fcc95819_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l111_90fcc95819_44)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_46 = local_t2p_l111_90fcc95819_44
                                    local_t2p_l106_ce297db04e_3.value = value_46
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_47 = local_t2p_l111_90fcc95819_44
                                value_48 = value_47
                            value_35 = value_48
                        else:
                            value_49 = local_t2p_l110_ea352cdc7a_26
                            value_35 = value_49
                        value_50 = _roots.keep(value_35)
                    value_51 = _roots.keep(value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l106_ce297db04e_3.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_53)
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = "string"
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_57, value_60)
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                if value_65:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_66 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("normalizeServiceName")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("normalizeServiceName")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_67, value_68, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_74 = local_t2p_l106_ce297db04e_3.get()
                                            value_75 = _Cell(value_74)
                                            value_76 = _Vector([value_75], 1)
                                            local_t2p_l112_d2555c70f0_76 = _roots.bind(_Cell(value_76))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_78 = _roots.keep(local_t2p_l112_d2555c70f0_76)
                                        value_79 = value_78
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("normalizeServiceName")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(True)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_71, value_73, value_80, value_81, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    local_t2p_l113_2af19f2002_83 = value_83
                                    _roots.scopes[-1].append(local_t2p_l113_2af19f2002_83)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_85 = local_t2p_l113_2af19f2002_83
                                    local_t2p_l106_ce297db04e_3.value = value_85
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = local_t2p_l113_2af19f2002_83
                                value_87 = value_86
                            value_88 = _roots.keep(value_87)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_89 = local_t2p_l108_d9cd7b3475_20
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l104_7e36effbcb_1.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l109_9cb708f1bd_24
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_96 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l114_c1b047f1d0_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l114_c1b047f1d0_96
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell("associate")
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l106_ce297db04e_3.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_99, value_100, value_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l114_c1b047f1d0_96
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("property")
                        _stmt_stack[-1].append(value_106)
                        value_107 = "ctx"
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_105, value_106, value_109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_111 = local_t2p_l114_c1b047f1d0_96
                    value_112 = value_111
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_113)
            except (_Return, _Thrown) as _stmt_error:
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
                value_115 = local_t2p_l108_d9cd7b3475_20
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("symbols")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("symbols")
                _stmt_stack[-1].append(value_122)
                value_123 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_120, value_121, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell("invoke")
                _stmt_stack[-1].append(value_125)
                value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_118, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_129)
                if value_130:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_131 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell("createCallable")
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell("createCallable")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_132, value_133, value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_139 = local_t2p_l106_ce297db04e_3.get()
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = _Cell(value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell("joinPrototype")
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell("joinPrototype")
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_142, value_143, value_144)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = _Cell(value_147)
                                            _stmt_stack[-1].append(value_148)
                                            def value_149():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_150 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = _Cell(True)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_150, value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                local_t2p_l115_7d3eede67d_152 = value_152
                                                                _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_152)
                                                            with _roots.heap.statement_context:
                                                                value_154 = local_t2p_l115_7d3eede67d_152
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = "getPrototypeOf"
                                                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = _Cell(value_157)
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_155, value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                local_t2p_l116_1b5eaeac14_159 = value_159
                                                                _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_159)
                                                            with _roots.heap.statement_context:
                                                                value_161 = local_t2p_l115_7d3eede67d_152
                                                                value_162 = _Cell(value_161)
                                                                _stmt_stack[-1].append(value_162)
                                                                value_163 = local_t2p_l116_1b5eaeac14_159
                                                                value_164 = _Cell(value_163)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_162, value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                local_t2p_l117_eddef7ff3e_165 = value_165
                                                                _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_165)
                                                            value_167 = local_t2p_l117_eddef7ff3e_165
                                                            value_168 = _Cell(value_167)
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = local_t2p_l115_7d3eede67d_152
                                                            value_170 = _Cell(value_169)
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = local_t2p_l116_1b5eaeac14_159
                                                            value_172 = _Cell(value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_173 = local_t2p_l104_7e36effbcb_1.get()
                                                                    value_174 = _Cell(value_173)
                                                                    value_175 = _Vector([value_174], 1)
                                                                    local_t2p_l118_0f6ac37989_175 = _roots.bind(_Cell(value_175))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_177 = _roots.keep(local_t2p_l118_0f6ac37989_175)
                                                                value_178 = value_177
                                                            value_179 = _Cell(value_178)
                                                            _stmt_stack[-1].append(value_179)
                                                            value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_168, value_170, value_172, value_179)
                                                            _stmt_stack[-1].append(value_180)
                                                            value_181 = value_180
                                                        value_182 = _Cell(value_181)
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell("Function")
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _Cell(True)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_183, value_184)
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = _Cell(value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell("prototype")
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_186, value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _roots.keep(_Vector([value_182, value_189], 2))
                                                        local_t2p_l119_ee62bc8e3f_190 = _roots.bind(_Cell(value_190))
                                                    value_192 = _roots.keep(local_t2p_l119_ee62bc8e3f_190)
                                                    value_193 = value_192
                                                return value_193
                                            value_194 = _roots.keep(value_149())
                                            value_195 = _Cell(value_194)
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = _Cell("joinPrototype")
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = _Cell(True)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_146, value_148, value_195, value_196, value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = _Cell(value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = local_t2p_l109_9cb708f1bd_24
                                            value_201 = _Cell(value_200)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201)
                                            _stmt_stack[-1].append(value_202)
                                            value_203 = _Cell(value_202)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = _roots.keep(_Vector([value_140, value_199, value_203], 3))
                                            local_t2p_l120_83e9545801_204 = _roots.bind(_Cell(value_204))
                                        value_206 = _roots.keep(local_t2p_l120_83e9545801_204)
                                        value_207 = value_206
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell("createCallable")
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(True)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_136, value_138, value_208, value_209, value_210)
                                    _stmt_stack[-1].append(value_211)
                                    local_t2p_l121_e79894b9e9_211 = value_211
                                    _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_211)
                                _stmt_stack.append([])
                                try:
                                    value_213 = local_t2p_l108_d9cd7b3475_20
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = local_t2p_l121_e79894b9e9_211
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_214, value_216)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_218 = local_t2p_l121_e79894b9e9_211
                                value_219 = value_218
                            value_220 = _roots.keep(value_219)
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_221 = local_t2p_l108_d9cd7b3475_20
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                        _stmt_stack[-1].append(value_223)
                        local_t2p_l122_6062ad4e09_223 = value_223
                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_223)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_225 = "ctx"
                        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                        local_t2p_l123_b768544202_226 = value_226
                        _roots.scopes[-1].append(local_t2p_l123_b768544202_226)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_228 = local_t2p_l105_94afa48e74_2.get()
                            local_t2p_l124_90f030d837_228 = value_228
                            _roots.scopes[-1].append(local_t2p_l124_90f030d837_228)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_230 = local_t2p_l122_6062ad4e09_223
                            value_231 = _Cell(value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = local_t2p_l123_b768544202_226
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l124_90f030d837_228
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(True)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_231, value_233, value_235, value_236)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_238 = local_t2p_l124_90f030d837_228
                        value_239 = value_238
                    value_240 = _roots.keep(value_239)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_241 = local_t2p_l108_d9cd7b3475_20
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242)
                        _stmt_stack[-1].append(value_243)
                        local_t2p_l125_dfc203f750_243 = value_243
                        _roots.scopes[-1].append(local_t2p_l125_dfc203f750_243)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_245 = "name"
                        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                        local_t2p_l126_a538c967b7_246 = value_246
                        _roots.scopes[-1].append(local_t2p_l126_a538c967b7_246)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_248 = local_t2p_l106_ce297db04e_3.get()
                            local_t2p_l127_ca7e0756c7_248 = value_248
                            _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_248)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_250 = local_t2p_l125_dfc203f750_243
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = local_t2p_l126_a538c967b7_246
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = local_t2p_l127_ca7e0756c7_248
                            value_255 = _Cell(value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = _Cell(True)
                            _stmt_stack[-1].append(value_256)
                            value_257 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_251, value_253, value_255, value_256)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_258 = local_t2p_l127_ca7e0756c7_248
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
                value_261 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_264)
                value_265 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_262, value_263, value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_269 = local_t2p_l108_d9cd7b3475_20
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell("symbols")
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell("symbols")
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_274, value_275, value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell("tracker")
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_278, value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = local_t2p_l109_9cb708f1bd_24
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _roots.keep(_Vector([value_272, value_281, value_285], 3))
                        local_t2p_l128_3a025aedb1_286 = _roots.bind(_Cell(value_286))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_288 = _roots.keep(local_t2p_l128_3a025aedb1_286)
                    value_289 = value_288
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell(True)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_266, value_268, value_290, value_291, value_292)
                _stmt_stack[-1].append(value_293)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_294 = local_t2p_l108_d9cd7b3475_20
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell("ctx")
                        _stmt_stack[-1].append(value_298)
                        value_299 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_297, value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell("reflect")
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_300, value_301)
                        _stmt_stack[-1].append(value_302)
                        local_t2p_l129_56603719a4_302 = value_302
                        _roots.scopes[-1].append(local_t2p_l129_56603719a4_302)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_304 = local_t2p_l129_56603719a4_302
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = "provide"
                        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_305, value_308)
                        _stmt_stack[-1].append(value_309)
                        local_t2p_l130_57da4bd172_309 = value_309
                        _roots.scopes[-1].append(local_t2p_l130_57da4bd172_309)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_311 = local_t2p_l129_56603719a4_302
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = local_t2p_l130_57da4bd172_309
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_312, value_314)
                        _stmt_stack[-1].append(value_315)
                        local_t2p_l131_8161343142_315 = value_315
                        _roots.scopes[-1].append(local_t2p_l131_8161343142_315)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_317 = local_t2p_l131_8161343142_315
                    value_318 = _Cell(value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = local_t2p_l129_56603719a4_302
                    value_320 = _Cell(value_319)
                    _stmt_stack[-1].append(value_320)
                    value_321 = local_t2p_l130_57da4bd172_309
                    value_322 = _Cell(value_321)
                    _stmt_stack[-1].append(value_322)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_323 = local_t2p_l106_ce297db04e_3.get()
                            _stmt_stack[-1].append(value_323)
                            value_324 = _Cell(value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = local_t2p_l108_d9cd7b3475_20
                            value_326 = _Cell(value_325)
                            _stmt_stack[-1].append(value_326)
                            value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = local_t2p_l104_7e36effbcb_1.get()
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_331)
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = _Cell("symbols")
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell("symbols")
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_332, value_333, value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell("check")
                            _stmt_stack[-1].append(value_337)
                            value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_336, value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_330, value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = _roots.keep(_Vector([value_324, value_328, value_341], 3))
                            local_t2p_l132_5f21fb8a24_342 = _roots.bind(_Cell(value_342))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_344 = _roots.keep(local_t2p_l132_5f21fb8a24_342)
                        value_345 = value_344
                    value_346 = _Cell(value_345)
                    _stmt_stack[-1].append(value_346)
                    value_347 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_318, value_320, value_322, value_346)
                    _stmt_stack[-1].append(value_347)
                    value_348 = value_347
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_349 = local_t2p_l108_d9cd7b3475_20
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                _stmt_stack[-1].append(value_351)
                _roots.operands[0].append(value_351)
                return value_351
            except (_Return, _Thrown) as _stmt_error:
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
                value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_352)
                return value_352
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634 = False
def fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2, local_t2p_l136_ae846fa7aa_3):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634 = True
    with state._heap.frame(state, (local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2, local_t2p_l136_ae846fa7aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l133_93c8fd8dd5_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l134_a802cd0be7_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l135_096085a258_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l135_096085a258_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l136_ae846fa7aa_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582(state, value_6, value_8, value_13, value_18, value_20)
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

def fn_vendor_cordis_src_service_ts_t2p_module__e93b1f9fe7(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__e93b1f9fe7"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_service_ts_Service_498_0ed31409b8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f = False
def fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f(state) -> None:
    "Generated function: fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f"
    global _linked_fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe), (state, ))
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
                value_10 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_cordis_src_service_ts_t2p_module__b732360b06(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cordis_src_service_ts_t2p_module__b732360b06, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__b732360b06), (state, ))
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
            _stmt_stack.append([])
            try:
                value_19 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/service.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_service_ts_Service_498_044be01ccc = False
def fn_vendor_cordis_src_service_ts_Service_498_044be01ccc(state):
    "Generated function: fn_vendor_cordis_src_service_ts_Service_498_044be01ccc"
    global _linked_fn_vendor_cordis_src_service_ts_Service_498_044be01ccc, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_Service_498_044be01ccc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_Service_498_044be01ccc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Service")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c = False
def fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c = True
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

def fn_vendor_cordis_src_service_ts__initializa_c33ef41d54(state) -> None:
    "Generated function: fn_vendor_cordis_src_service_ts__initializa_c33ef41d54"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f(state)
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
