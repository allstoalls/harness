# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9 = False
def fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9(state) -> None:
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_context_ts_Context_224_4026dc848b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("Context")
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
                        value_9 = _Cell("Context")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1_135d58562b_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1, argument2, argument3):
                                return fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce), (state, capture0,))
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
                        value_26 = local_t2p_l3_4724bf89c3_19
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("is")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("is")
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(1.0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l1_135d58562b_5
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        def value_33(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_34 = capture0.get()
                                value_35 = _Cell(value_34)
                                return value_33(value_35)
                            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092), (state, capture0,))
                        value_36 = _roots.keep(value_33(value_32))
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_29, value_30, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_27, value_28, value_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l4_683efe3e44_24
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_43 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(True)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_43, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l5_b0cb50bf84_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l5_b0cb50bf84_45
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = "for"
                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                                _stmt_stack[-1].append(value_52)
                                local_t2p_l6_67104717c4_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l6_67104717c4_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l5_b0cb50bf84_45
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l6_67104717c4_52
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                                _stmt_stack[-1].append(value_58)
                                local_t2p_l7_cf2c831fd4_58 = value_58
                                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_58)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = local_t2p_l7_cf2c831fd4_58
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l5_b0cb50bf84_45
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l6_67104717c4_52
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            with _roots.heap.scope_context:
                                try:
                                    value_66 = "nodejs.util.inspect.custom"
                                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                    value_68 = _Cell(value_67)
                                    value_69 = _Vector([value_68], 1)
                                    local_t2p_l8_73d7c64049_69 = _roots.bind(_Cell(value_69))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_71 = _roots.keep(local_t2p_l8_73d7c64049_69)
                                value_72 = value_71
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = value_74
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("")
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(0.0)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l1_135d58562b_5
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        def value_83(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_84 = capture0.get()
                                value_85 = _Cell(value_84)
                                return value_83(value_85)
                            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2), (state, capture0,))
                        value_86 = _roots.keep(value_83(value_82))
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_79, value_80, value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("method")
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_42, value_78, value_89, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l4_683efe3e44_24
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("extend")
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("extend")
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(0.0)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l1_135d58562b_5
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                return value_99(value_101)
                            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d), (state, capture0,))
                        value_102 = _roots.keep(value_99(value_98))
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_95, value_96, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_93, value_94, value_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l4_683efe3e44_24
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("isolate")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("isolate")
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(2.0)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l1_135d58562b_5
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        def value_114(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_115 = capture0.get()
                                value_116 = _Cell(value_115)
                                return value_114(value_116)
                            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60), (state, capture0,))
                        value_117 = _roots.keep(value_114(value_113))
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_110, value_111, value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_108, value_109, value_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l4_683efe3e44_24
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("intercept")
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("intercept")
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(2.0)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l1_135d58562b_5
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        def value_129(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_130 = capture0.get()
                                value_131 = _Cell(value_130)
                                return value_129(value_131)
                            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c), (state, capture0,))
                        value_132 = _roots.keep(value_129(value_128))
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_125, value_126, value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_123, value_124, value_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l1_135d58562b_5
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l3_4724bf89c3_19
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_138, value_140)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_142 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l9_48b1474cb7_142 = value_142
                                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_142)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_144 = local_t2p_l3_4724bf89c3_19
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell("root")
                                _stmt_stack[-1].append(value_146)
                                value_147 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell("symbols")
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell("symbols")
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_148, value_149, value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = _Cell("root")
                                _stmt_stack[-1].append(value_153)
                                value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_152, value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_145, value_146, value_155)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_157 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l10_bfb1783f2d_157 = value_157
                                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_157)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_159 = local_t2p_l3_4724bf89c3_19
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell("effect")
                                _stmt_stack[-1].append(value_161)
                                value_162 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell("symbols")
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell("symbols")
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_163, value_164, value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell("effect")
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_160, value_161, value_170)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_172 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l11_3de17e38ad_172 = value_172
                                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_172)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_174 = local_t2p_l3_4724bf89c3_19
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell("filter")
                                _stmt_stack[-1].append(value_176)
                                value_177 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell("symbols")
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell("symbols")
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_178, value_179, value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell("filter")
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_182, value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_175, value_176, value_185)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_187 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l12_ce5cecb714_187 = value_187
                                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_187)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_189 = local_t2p_l3_4724bf89c3_19
                                value_190 = _Cell(value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell("isolate")
                                _stmt_stack[-1].append(value_191)
                                value_192 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell("symbols")
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell("symbols")
                                _stmt_stack[-1].append(value_195)
                                value_196 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_193, value_194, value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell("isolate")
                                _stmt_stack[-1].append(value_198)
                                value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_190, value_191, value_200)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_202 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l13_7c5e0b83ce_202 = value_202
                                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_202)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_204 = local_t2p_l3_4724bf89c3_19
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell("intercept")
                                _stmt_stack[-1].append(value_206)
                                value_207 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = _Cell("symbols")
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell("symbols")
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_208, value_209, value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell("intercept")
                                _stmt_stack[-1].append(value_213)
                                value_214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_212, value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_205, value_206, value_215)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_217 = local_t2p_l3_4724bf89c3_19
                                local_t2p_l14_1e0578a88a_217 = value_217
                                _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_217)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_219 = local_t2p_l1_135d58562b_5
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = _Cell("Context")
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_220, value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = _Cell(value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell("is")
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_223, value_224)
                                        _stmt_stack[-1].append(value_225)
                                        local_t2p_l15_c11a0aeb31_225 = value_225
                                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_225)
                                    with _roots.heap.statement_context:
                                        value_227 = _Cell("Symbol")
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(True)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_227, value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _Cell("toPrimitive")
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_230, value_231)
                                        _stmt_stack[-1].append(value_232)
                                        local_t2p_l16_0ee134e0ea_232 = value_232
                                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_232)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_234 = _Cell("")
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = _Cell("")
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell(False)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = _Cell(True)
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = local_t2p_l1_135d58562b_5
                                            value_240 = _Cell(value_239)
                                            _stmt_stack[-1].append(value_240)
                                            def value_241(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_242 = capture0.get()
                                                    value_243 = _Cell(value_242)
                                                    return value_241(value_243)
                                                return _Function(fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e), (state, capture0,))
                                            value_244 = _roots.keep(value_241(value_240))
                                            value_245 = _Cell(value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_234, value_235, value_236, value_237, value_238, value_245)
                                            _stmt_stack[-1].append(value_246)
                                            local_t2p_l17_abcbcd630c_246 = value_246
                                            _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_246)
                                        with _roots.heap.statement_context:
                                            value_248 = local_t2p_l15_c11a0aeb31_225
                                            value_249 = _Cell(value_248)
                                            _stmt_stack[-1].append(value_249)
                                            value_250 = local_t2p_l16_0ee134e0ea_232
                                            value_251 = _Cell(value_250)
                                            _stmt_stack[-1].append(value_251)
                                            value_252 = local_t2p_l17_abcbcd630c_246
                                            value_253 = _Cell(value_252)
                                            _stmt_stack[-1].append(value_253)
                                            value_254 = _Cell(True)
                                            _stmt_stack[-1].append(value_254)
                                            value_255 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_249, value_251, value_253, value_254)
                                        value_256 = local_t2p_l17_abcbcd630c_246
                                        value_257 = value_256
                                    value_258 = _roots.keep(value_257)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                    with _roots.heap.statement_context:
                                        value_259 = local_t2p_l1_135d58562b_5
                                        value_260 = _Cell(value_259)
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = _Cell("Context")
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_260, value_261)
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = _Cell(value_262)
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = _Cell("prototype")
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_263, value_264)
                                        _stmt_stack[-1].append(value_265)
                                        local_t2p_l18_8601e4b9fd_265 = value_265
                                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_265)
                                    with _roots.heap.statement_context:
                                        value_267 = local_t2p_l1_135d58562b_5
                                        value_268 = _Cell(value_267)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = _Cell("Context")
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_268, value_269)
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = _Cell(value_270)
                                        _stmt_stack[-1].append(value_271)
                                        value_272 = _Cell("is")
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_271, value_272)
                                        _stmt_stack[-1].append(value_273)
                                        local_t2p_l19_4c1a73dcb3_273 = value_273
                                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_273)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_275 = True
                                            value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
                                            local_t2p_l20_414de710bd_276 = value_276
                                            _roots.scopes[-1].append(local_t2p_l20_414de710bd_276)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_278 = local_t2p_l18_8601e4b9fd_265
                                            value_279 = _Cell(value_278)
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = local_t2p_l19_4c1a73dcb3_273
                                            value_281 = _Cell(value_280)
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = local_t2p_l20_414de710bd_276
                                            value_283 = _Cell(value_282)
                                            _stmt_stack[-1].append(value_283)
                                            value_284 = _Cell(True)
                                            _stmt_stack[-1].append(value_284)
                                            value_285 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_279, value_281, value_283, value_284)
                                        value_286 = local_t2p_l20_414de710bd_276
                                        value_287 = value_286
                                    value_288 = _roots.keep(value_287)
                            except (_Return, _Thrown) as _stmt_error:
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
                    value_289 = local_t2p_l3_4724bf89c3_19
                    value_290 = value_289
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_291)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50 = False
def fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50, unit_14789ed3641d, unit_276400ce220d, unit_2e5ff991553d, unit_5b13a77dc822, unit_adc6ddd27694, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50:
        from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                value_12 = _Cell(value_11)
                value_13 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12], 6)
                local_t2p_l21_5df930dc86_13 = _roots.bind(_Cell(value_13))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l21_5df930dc86_13
                _roots.operands[0].append(value_15)
                return value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0 = False
def fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0(state) -> None:
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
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
                value_4 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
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
                value_7 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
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

_linked_fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617 = False
def fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Context")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("Context_2241")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a(state)
                    def clone():
                        return value_5()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l22_ac72df1520_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l22_ac72df1520_10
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

_linked_fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9 = False
def fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("EventsService")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./events.ts")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("LoggerService")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./logger.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961(state)
                    def clone():
                        return value_10()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("ReflectService")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./reflect.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9(state)
                    def clone():
                        return value_17()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("RegistryService")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./registry.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513(state)
                    def clone():
                        return value_24()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d(state)
                    def clone():
                        return value_31()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d(state)
                    def clone():
                        return value_38()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("symbols")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d(state)
                    def clone():
                        return value_45()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("Fiber")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("./fiber.ts")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__b521387872(state)
                    def clone():
                        return value_52()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__b521387872, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__b521387872), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56], 8))
                local_t2p_l23_70c7383ef8_57 = _roots.bind(_Cell(value_57))
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l23_70c7383ef8_57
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

_linked_fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620 = False
def fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620, unit_2e5ff991553d
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961 = False
def fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9 = False
def fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9:
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513 = False
def fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513, unit_14789ed3641d
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513:
        from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d = False
def fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_context_ts_t2p_module__b521387872 = False
def fn_vendor_cordis_src_context_ts_t2p_module__b521387872(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__b521387872"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__b521387872, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__b521387872:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__b521387872 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a = False
def fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l26_3953cfda15_2.get()
                        local_t2p_l27_bbe1d21ecf_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_4)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = local_t2p_l27_bbe1d21ecf_4
                    value_7 = value_6.tag
                    value_8 = value_7 == 0
                    value_9 = value_8
                    if not value_8:
                        value_10 = local_t2p_l27_bbe1d21ecf_4
                        value_11 = value_10.tag
                        value_12 = value_11 == 1
                        value_9 = value_12
                    if value_9:
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_14)
                        value_13 = value_14
                    else:
                        value_15 = local_t2p_l27_bbe1d21ecf_4
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l24_80c640f929_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("Context")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("is")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_16, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_13 = value_25
                    value_26 = _roots.keep(value_13)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_27)
                value_29 = not (value_28)
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                value_34 = not (value_33)
                value_35 = value_34
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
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
            try:
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_37)
                return value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092 = False
def fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092 = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l29_4c5d1997b2_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l30_f4b3324412_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808 = False
def fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808 = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l35_b2aa569bbd_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l35_b2aa569bbd_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "for"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l36_817f2a98e4_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l35_b2aa569bbd_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l36_817f2a98e4_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l37_91a9f6584d_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l37_91a9f6584d_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l35_b2aa569bbd_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l36_817f2a98e4_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = "cordis.is"
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l38_1ba6fabe56_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l38_1ba6fabe56_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_35)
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

def fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e"
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l43_afdf41e8b9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l40_8779ef86a9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l41_2e65edf862_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf = False
def fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = "Context <"
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l45_43479e4ff3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("fiber")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("name")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = ">"
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_5, value_20)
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
            try:
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2"
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l47_e24738c294_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf(state, value_5, value_7)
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

_linked_fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440 = False
def fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440, unit_232313f05355, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440 = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l51_495981ac44_2.get()
                        local_t2p_l52_4223434bf1_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_4)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = local_t2p_l52_4223434bf1_4
                    value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._equal_e18b50ad06c684(value_6, value_7)
                    if value_8:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_10)
                                local_t2p_l53_5fc9cb59f5_10 = value_10
                                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_10)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = local_t2p_l53_5fc9cb59f5_10
                            value_13 = value_12
                        value_9 = value_13
                    else:
                        value_14 = local_t2p_l52_4223434bf1_4
                        value_9 = value_14
                    value_15 = _roots.keep(value_9)
                local_t2p_l54_0591951947_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("shadow")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l55_88de113ff7_19 = value_19
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("self")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l56_3eec12e389_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l55_88de113ff7_19
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(True)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l57_b6d032597d_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l57_b6d032597d_29
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = "getOwnPropertyDescriptor"
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l58_6c79e4146d_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l57_b6d032597d_29
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l58_6c79e4146d_36
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                _stmt_stack[-1].append(value_42)
                                local_t2p_l59_1390630493_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l59_1390630493_42)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = local_t2p_l59_1390630493_42
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l57_b6d032597d_29
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l58_6c79e4146d_36
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l50_a93244f920_1.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_53, value_54, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell("shadow")
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _roots.keep(_Vector([value_51, value_60], 2))
                                    local_t2p_l60_9f8a8b22eb_61 = _roots.bind(_Cell(value_61))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_63 = _roots.keep(local_t2p_l60_9f8a8b22eb_61)
                                value_64 = value_63
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = value_66
                        local_t2p_l61_2f58a2b6a6_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = local_t2p_l61_2f58a2b6a6_67
                    value_70 = value_69.tag
                    value_71 = value_70 == 0
                    value_72 = value_71
                    if not value_71:
                        value_73 = local_t2p_l61_2f58a2b6a6_67
                        value_74 = value_73.tag
                        value_75 = value_74 == 1
                        value_72 = value_75
                    if value_72:
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_77)
                        value_76 = value_77
                    else:
                        value_78 = local_t2p_l61_2f58a2b6a6_67
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("value")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        value_76 = value_81
                    value_82 = _roots.keep(value_76)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l56_3eec12e389_23.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_87 = _Cell("Object")
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(True)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_87, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l62_b3013a9588_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l62_b3013a9588_89
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = "create"
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l63_db453540ac_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l62_b3013a9588_89
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l63_db453540ac_96
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l64_adcd6ff785_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = local_t2p_l64_adcd6ff785_102
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = local_t2p_l62_b3013a9588_89
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = local_t2p_l63_db453540ac_96
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell("getTraceable")
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell("getTraceable")
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_111, value_112, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            with _roots.heap.scope_context:
                                try:
                                    value_118 = local_t2p_l50_a93244f920_1.get()
                                    value_119 = _Cell(value_118)
                                    value_120 = local_t2p_l50_a93244f920_1.get()
                                    value_121 = _Cell(value_120)
                                    value_122 = _Vector([value_119, value_121], 2)
                                    local_t2p_l65_f9c133897b_122 = _roots.bind(_Cell(value_122))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_124 = _roots.keep(local_t2p_l65_f9c133897b_122)
                                value_125 = value_124
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell("getTraceable")
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(True)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_115, value_117, value_126, value_127, value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _roots.keep(_Vector([value_130], 1))
                            local_t2p_l66_5e235f308e_131 = _roots.bind(_Cell(value_131))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_133 = _roots.keep(local_t2p_l66_5e235f308e_131)
                        value_134 = value_133
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = value_136
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_138)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_140 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(True)
                                _stmt_stack[-1].append(value_141)
                                value_142 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_140, value_141)
                                _stmt_stack[-1].append(value_142)
                                local_t2p_l67_c324e1f797_142 = value_142
                                _roots.scopes[-1].append(local_t2p_l67_c324e1f797_142)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_144 = local_t2p_l67_c324e1f797_142
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = "ownKeys"
                                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_145, value_148)
                                _stmt_stack[-1].append(value_149)
                                local_t2p_l68_7c1e8a52bd_149 = value_149
                                _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_149)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_151 = local_t2p_l67_c324e1f797_142
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = local_t2p_l68_7c1e8a52bd_149
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_152, value_154)
                                _stmt_stack[-1].append(value_155)
                                local_t2p_l69_b7c6e616fa_155 = value_155
                                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_155)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_157 = local_t2p_l69_b7c6e616fa_155
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = local_t2p_l67_c324e1f797_142
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = local_t2p_l68_7c1e8a52bd_149
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            with _roots.heap.scope_context:
                                try:
                                    value_163 = local_t2p_l54_0591951947_15.get()
                                    value_164 = _Cell(value_163)
                                    value_165 = _Vector([value_164], 1)
                                    local_t2p_l70_df915044d4_165 = _roots.bind(_Cell(value_165))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_167 = _roots.keep(local_t2p_l70_df915044d4_165)
                                value_168 = value_167
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_158, value_160, value_162, value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = value_170
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_172)
                        _stmt_stack[-1].append(value_173)
                        local_t2p_l71_410ee583b3_173 = _roots.bind(_Cell(value_173))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l71_410ee583b3_173.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(0.0)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_176, value_177)
                        local_t2p_l72_8a8b358134_178 = value_178
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_180 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_182 = local_t2p_l72_8a8b358134_178
                                            value_183 = value_182 >= 0.0
                                            value_184 = value_183
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_184:
                                            break
                                        try:
                                            def value_185():
                                                nonlocal local_t2p_l72_8a8b358134_178
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_186 = local_t2p_l71_410ee583b3_173.get()
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = local_t2p_l72_8a8b358134_178
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_187, value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        local_t2p_l73_0c46b7f83c_190 = value_190
                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_190)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_192 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = _Cell(True)
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_192, value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                local_t2p_l74_dfd2936577_194 = value_194
                                                                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_194)
                                                            with _roots.heap.statement_context:
                                                                value_196 = local_t2p_l74_dfd2936577_194
                                                                value_197 = _Cell(value_196)
                                                                _stmt_stack[-1].append(value_197)
                                                                value_198 = "defineProperty"
                                                                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = _Cell(value_199)
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_197, value_200)
                                                                _stmt_stack[-1].append(value_201)
                                                                local_t2p_l75_8904cfc5f1_201 = value_201
                                                                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_201)
                                                            with _roots.heap.statement_context:
                                                                value_203 = local_t2p_l74_dfd2936577_194
                                                                value_204 = _Cell(value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_205 = local_t2p_l75_8904cfc5f1_201
                                                                value_206 = _Cell(value_205)
                                                                _stmt_stack[-1].append(value_206)
                                                                value_207 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_204, value_206)
                                                                _stmt_stack[-1].append(value_207)
                                                                local_t2p_l76_7abea40ec6_207 = value_207
                                                                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_207)
                                                            value_209 = local_t2p_l76_7abea40ec6_207
                                                            value_210 = _Cell(value_209)
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = local_t2p_l74_dfd2936577_194
                                                            value_212 = _Cell(value_211)
                                                            _stmt_stack[-1].append(value_212)
                                                            value_213 = local_t2p_l75_8904cfc5f1_201
                                                            value_214 = _Cell(value_213)
                                                            _stmt_stack[-1].append(value_214)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_215 = local_t2p_l56_3eec12e389_23.get()
                                                                    _stmt_stack[-1].append(value_215)
                                                                    value_216 = _Cell(value_215)
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = _Cell(value_217)
                                                                    _stmt_stack[-1].append(value_218)
                                                                    value_219 = local_t2p_l73_0c46b7f83c_190
                                                                    value_220 = _Cell(value_219)
                                                                    _stmt_stack[-1].append(value_220)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_221 = _Cell("Reflect")
                                                                            _stmt_stack[-1].append(value_221)
                                                                            value_222 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_222)
                                                                            value_223 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_221, value_222)
                                                                            _stmt_stack[-1].append(value_223)
                                                                            local_t2p_l77_93acd82ba8_223 = value_223
                                                                            _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_223)
                                                                        with _roots.heap.statement_context:
                                                                            value_225 = local_t2p_l77_93acd82ba8_223
                                                                            value_226 = _Cell(value_225)
                                                                            _stmt_stack[-1].append(value_226)
                                                                            value_227 = "getOwnPropertyDescriptor"
                                                                            value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                                                                            _stmt_stack[-1].append(value_228)
                                                                            value_229 = _Cell(value_228)
                                                                            _stmt_stack[-1].append(value_229)
                                                                            value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_226, value_229)
                                                                            _stmt_stack[-1].append(value_230)
                                                                            local_t2p_l78_74f2c69a00_230 = value_230
                                                                            _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_230)
                                                                        with _roots.heap.statement_context:
                                                                            value_232 = local_t2p_l77_93acd82ba8_223
                                                                            value_233 = _Cell(value_232)
                                                                            _stmt_stack[-1].append(value_233)
                                                                            value_234 = local_t2p_l78_74f2c69a00_230
                                                                            value_235 = _Cell(value_234)
                                                                            _stmt_stack[-1].append(value_235)
                                                                            value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_233, value_235)
                                                                            _stmt_stack[-1].append(value_236)
                                                                            local_t2p_l79_e582939d8a_236 = value_236
                                                                            _roots.scopes[-1].append(local_t2p_l79_e582939d8a_236)
                                                                        value_238 = local_t2p_l79_e582939d8a_236
                                                                        value_239 = _Cell(value_238)
                                                                        _stmt_stack[-1].append(value_239)
                                                                        value_240 = local_t2p_l77_93acd82ba8_223
                                                                        value_241 = _Cell(value_240)
                                                                        _stmt_stack[-1].append(value_241)
                                                                        value_242 = local_t2p_l78_74f2c69a00_230
                                                                        value_243 = _Cell(value_242)
                                                                        _stmt_stack[-1].append(value_243)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_244 = local_t2p_l54_0591951947_15.get()
                                                                                value_245 = _Cell(value_244)
                                                                                value_246 = local_t2p_l73_0c46b7f83c_190
                                                                                value_247 = _Cell(value_246)
                                                                                value_248 = _Vector([value_245, value_247], 2)
                                                                                local_t2p_l80_57d75c6e32_248 = _roots.bind(_Cell(value_248))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_250 = _roots.keep(local_t2p_l80_57d75c6e32_248)
                                                                            value_251 = value_250
                                                                        value_252 = _Cell(value_251)
                                                                        _stmt_stack[-1].append(value_252)
                                                                        value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_239, value_241, value_243, value_252)
                                                                        _stmt_stack[-1].append(value_253)
                                                                        value_254 = value_253
                                                                    value_255 = _Cell(value_254)
                                                                    _stmt_stack[-1].append(value_255)
                                                                    value_256 = _roots.keep(_Vector([value_218, value_220, value_255], 3))
                                                                    local_t2p_l81_ac80d6242e_256 = _roots.bind(_Cell(value_256))
                                                                value_258 = _roots.keep(local_t2p_l81_ac80d6242e_256)
                                                                value_259 = value_258
                                                            value_260 = _Cell(value_259)
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_210, value_212, value_214, value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = value_261
                                            value_185()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_263():
                                                nonlocal local_t2p_l72_8a8b358134_178
                                                _stmt_stack.append([])
                                                try:
                                                    value_264 = local_t2p_l71_410ee583b3_173.get()
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = _Cell(value_264)
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = local_t2p_l72_8a8b358134_178
                                                    value_267 = value_266 + 1.0
                                                    value_268 = _Cell(value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_265, value_268)
                                                    local_t2p_l72_8a8b358134_178 = value_269
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_263()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_181:
                                if value_181.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l82_620cd159b2_269 = _roots.bind(_Cell(value_181.value))
                                        with _roots.heap.statement_context:
                                            value_271 = None
                                            try:
                                                try:
                                                    def value_273():
                                                        nonlocal local_t2p_l72_8a8b358134_178
                                                        with _roots.heap.statement_context:
                                                            value_274 = local_t2p_l71_410ee583b3_173.get()
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = _Cell(value_274)
                                                            _stmt_stack[-1].append(value_275)
                                                            value_276 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_275)
                                                    value_273()
                                                except _Thrown as value_272:
                                                    if value_272.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l83_8862fa430a_276 = _roots.bind(_Cell(value_272.value))
                                                    else:
                                                        raise
                                            except BaseException as value_272:
                                                value_271 = value_272
                                            if not isinstance(value_271, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_271):
                                                        pass
                                                except BaseException as value_272:
                                                    value_271 = value_272
                                            if value_271 is not None:
                                                raise value_271
                                        _stmt_stack.append([])
                                        try:
                                            value_278 = local_t2p_l82_620cd159b2_269.get()
                                            _stmt_stack[-1].append(value_278)
                                            raise _Thrown("_exception_e18b50ad06c684", value_278, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_181:
                            value_180 = value_181
                        if not isinstance(value_180, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_180):
                                    _stmt_stack.append([])
                                    try:
                                        value_279 = local_t2p_l71_410ee583b3_173.get()
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _Cell(value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_280)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_181:
                                value_180 = value_181
                        if value_180 is not None:
                            raise value_180
            _stmt_stack.append([])
            try:
                value_282 = local_t2p_l55_88de113ff7_19
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_285)
                value_287 = not (value_286)
                value_288 = value_287
                value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_288,))
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_290)
                if value_291:
                    _stmt_stack.append([])
                    try:
                        value_292 = local_t2p_l56_3eec12e389_23.get()
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_293)
                        _stmt_stack[-1].append(value_294)
                        raise _Return(value_294)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_295 = _Cell("Object")
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(True)
                        _stmt_stack[-1].append(value_296)
                        value_297 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_295, value_296)
                        _stmt_stack[-1].append(value_297)
                        local_t2p_l84_b80febd6a6_297 = value_297
                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_297)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_299 = local_t2p_l84_b80febd6a6_297
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = "assign"
                        value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_301,))
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_300, value_303)
                        _stmt_stack[-1].append(value_304)
                        local_t2p_l85_d19e62c43f_304 = value_304
                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_304)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_306 = local_t2p_l84_b80febd6a6_297
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = local_t2p_l85_d19e62c43f_304
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_307, value_309)
                        _stmt_stack[-1].append(value_310)
                        local_t2p_l86_e42fdd540d_310 = value_310
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_310)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_312 = local_t2p_l86_e42fdd540d_310
                    value_313 = _Cell(value_312)
                    _stmt_stack[-1].append(value_313)
                    value_314 = local_t2p_l84_b80febd6a6_297
                    value_315 = _Cell(value_314)
                    _stmt_stack[-1].append(value_315)
                    value_316 = local_t2p_l85_d19e62c43f_304
                    value_317 = _Cell(value_316)
                    _stmt_stack[-1].append(value_317)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_318 = _Cell("Object")
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = _Cell(True)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_318, value_319)
                                    _stmt_stack[-1].append(value_320)
                                    local_t2p_l87_b8501ed3b0_320 = value_320
                                    _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_320)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_322 = local_t2p_l87_b8501ed3b0_320
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = "create"
                                    value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell(value_325)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_323, value_326)
                                    _stmt_stack[-1].append(value_327)
                                    local_t2p_l88_53a4f681e3_327 = value_327
                                    _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_327)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_329 = local_t2p_l87_b8501ed3b0_320
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = local_t2p_l88_53a4f681e3_327
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_330, value_332)
                                    _stmt_stack[-1].append(value_333)
                                    local_t2p_l89_8ab40717a2_333 = value_333
                                    _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_333)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_335 = local_t2p_l89_8ab40717a2_333
                                value_336 = _Cell(value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = local_t2p_l87_b8501ed3b0_320
                                value_338 = _Cell(value_337)
                                _stmt_stack[-1].append(value_338)
                                value_339 = local_t2p_l88_53a4f681e3_327
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_341 = local_t2p_l56_3eec12e389_23.get()
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = _Cell(value_341)
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = _Cell(value_343)
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _roots.keep(_Vector([value_344], 1))
                                        local_t2p_l90_7eadb0def4_345 = _roots.bind(_Cell(value_345))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_347 = _roots.keep(local_t2p_l90_7eadb0def4_345)
                                    value_348 = value_347
                                value_349 = _Cell(value_348)
                                _stmt_stack[-1].append(value_349)
                                value_350 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_336, value_338, value_340, value_349)
                                _stmt_stack[-1].append(value_350)
                                value_351 = value_350
                            value_352 = _Cell(value_351)
                            _stmt_stack[-1].append(value_352)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_353 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_353)
                                    local_t2p_l91_73f9084c56_353 = value_353
                                    _roots.scopes[-1].append(local_t2p_l91_73f9084c56_353)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_355 = local_t2p_l91_73f9084c56_353
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = _Cell(value_357)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_360)
                                    value_361 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_358, value_359, value_360)
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = _Cell(value_361)
                                    _stmt_stack[-1].append(value_362)
                                    value_363 = _Cell("shadow")
                                    _stmt_stack[-1].append(value_363)
                                    value_364 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_362, value_363)
                                    _stmt_stack[-1].append(value_364)
                                    value_365 = _Cell(value_364)
                                    _stmt_stack[-1].append(value_365)
                                    value_366 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_365)
                                    _stmt_stack[-1].append(value_366)
                                    value_367 = _Cell(value_366)
                                    _stmt_stack[-1].append(value_367)
                                    value_368 = local_t2p_l55_88de113ff7_19
                                    value_369 = _Cell(value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = _Cell(value_370)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_356, value_367, value_371)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_373 = local_t2p_l91_73f9084c56_353
                                value_374 = value_373
                            value_375 = _Cell(value_374)
                            _stmt_stack[-1].append(value_375)
                            value_376 = _roots.keep(_Vector([value_352, value_375], 2))
                            local_t2p_l92_887e886a3b_376 = _roots.bind(_Cell(value_376))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_378 = _roots.keep(local_t2p_l92_887e886a3b_376)
                        value_379 = value_378
                    value_380 = _Cell(value_379)
                    _stmt_stack[-1].append(value_380)
                    value_381 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_313, value_315, value_317, value_380)
                    _stmt_stack[-1].append(value_381)
                    value_382 = value_381
                raise _Return(value_382)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_383)
                raise _Return(value_383)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d = False
def fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d = True
    with state._heap.frame(state, (local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l93_bae8f70828_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l94_457d2acd90_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l95_83189293b8_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1 = False
def fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2, local_t2p_l99_92f082e013_3):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1, unit_232313f05355, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1 = True
    with state._heap.frame(state, (local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2, local_t2p_l99_92f082e013_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("shadow")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l100_b145b592de_7 = value_7
                _roots.scopes[-1].append(local_t2p_l100_b145b592de_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_9 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l98_fb80d8a83a_2.get()
                                    value_18 = _Cell(value_17)
                                    value_19 = _Vector([value_18], 1)
                                    local_t2p_l101_11840e347f_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_21 = _roots.keep(local_t2p_l101_11840e347f_19)
                                value_22 = value_21
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(True)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_23, value_24, value_25)
                            _stmt_stack[-1].append(value_26)
                            local_t2p_l102_cfdbf1cea5_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_26)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l102_cfdbf1cea5_26
                            local_t2p_l98_fb80d8a83a_2.value = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = local_t2p_l102_cfdbf1cea5_26
                        value_30 = value_29
                    value_31 = _roots.keep(value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l100_b145b592de_7
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("Object")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l103_c6600a5705_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l103_c6600a5705_36
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = "create"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l104_7e36effbcb_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l103_c6600a5705_36
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l104_7e36effbcb_43
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l105_94afa48e74_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l105_94afa48e74_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l103_c6600a5705_36
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l104_7e36effbcb_43
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l97_710aa6b62f_1.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell("symbols")
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell("symbols")
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_60, value_61, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell("isolate")
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_58, value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _roots.keep(_Vector([value_69], 1))
                            local_t2p_l106_ce297db04e_70 = _roots.bind(_Cell(value_70))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l106_ce297db04e_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_79 = local_t2p_l100_b145b592de_7
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l107_4e12ac27c8_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = local_t2p_l98_fb80d8a83a_2.get()
                        local_t2p_l108_d9cd7b3475_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_83)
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
                                    value_85 = local_t2p_l99_92f082e013_3.get()
                                    local_t2p_l109_9cb708f1bd_85 = value_85
                                    _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_85)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_87 = local_t2p_l109_9cb708f1bd_85
                                value_88 = value_87.tag
                                value_89 = value_88 == 0
                                value_90 = value_89
                                if not value_89:
                                    value_91 = local_t2p_l109_9cb708f1bd_85
                                    value_92 = value_91.tag
                                    value_93 = value_92 == 1
                                    value_90 = value_93
                                if value_90:
                                    value_95 = _Cell("Symbol")
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(True)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_95, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_101 = local_t2p_l98_fb80d8a83a_2.get()
                                            value_102 = _Cell(value_101)
                                            value_103 = _Vector([value_102], 1)
                                            local_t2p_l110_ea352cdc7a_103 = _roots.bind(_Cell(value_103))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_105 = _roots.keep(local_t2p_l110_ea352cdc7a_103)
                                        value_106 = value_105
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("Symbol")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(True)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_98, value_100, value_107, value_108, value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_94 = value_110
                                else:
                                    value_111 = local_t2p_l109_9cb708f1bd_85
                                    value_94 = value_111
                                value_112 = _roots.keep(value_94)
                            local_t2p_l111_90fcc95819_112 = value_112
                            _roots.scopes[-1].append(local_t2p_l111_90fcc95819_112)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_114 = local_t2p_l107_4e12ac27c8_81
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l108_d9cd7b3475_83
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l111_90fcc95819_112
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(True)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_115, value_117, value_119, value_120)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_122 = local_t2p_l111_90fcc95819_112
                        value_123 = value_122
                    value_124 = _roots.keep(value_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_125 = local_t2p_l97_710aa6b62f_1.get()
                        local_t2p_l112_d2555c70f0_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_125)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l112_d2555c70f0_125
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = "extend"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_128, value_131)
                        _stmt_stack[-1].append(value_132)
                        local_t2p_l113_2af19f2002_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l113_2af19f2002_132)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_134 = local_t2p_l112_d2555c70f0_125
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l113_2af19f2002_132
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_135, value_137)
                        _stmt_stack[-1].append(value_138)
                        local_t2p_l114_c1b047f1d0_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_138)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_140 = local_t2p_l114_c1b047f1d0_138
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = local_t2p_l112_d2555c70f0_125
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = local_t2p_l113_2af19f2002_132
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_146)
                                    local_t2p_l115_7d3eede67d_146 = value_146
                                    _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_146)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l115_7d3eede67d_146
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_151, value_152, value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell("isolate")
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_155, value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = local_t2p_l100_b145b592de_7
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_149, value_160, value_164)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_166 = local_t2p_l115_7d3eede67d_146
                                value_167 = value_166
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _roots.keep(_Vector([value_168], 1))
                            local_t2p_l116_1b5eaeac14_169 = _roots.bind(_Cell(value_169))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_171 = _roots.keep(local_t2p_l116_1b5eaeac14_169)
                        value_172 = value_171
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_141, value_143, value_145, value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = value_174
                _roots.operands[0].append(value_175)
                return value_175
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_176)
                return value_176
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60 = False
def fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60 = True
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l118_0f6ac37989_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l119_ee62bc8e3f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l119_ee62bc8e3f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6 = False
def fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6, unit_232313f05355, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6 = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("intercept")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l124_90f030d837_7 = value_7
                _roots.scopes[-1].append(local_t2p_l124_90f030d837_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_9 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l122_6062ad4e09_2.get()
                                    value_18 = _Cell(value_17)
                                    value_19 = _Vector([value_18], 1)
                                    local_t2p_l125_dfc203f750_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_21 = _roots.keep(local_t2p_l125_dfc203f750_19)
                                value_22 = value_21
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(True)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_23, value_24, value_25)
                            _stmt_stack[-1].append(value_26)
                            local_t2p_l126_a538c967b7_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l126_a538c967b7_26)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l126_a538c967b7_26
                            local_t2p_l122_6062ad4e09_2.value = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = local_t2p_l126_a538c967b7_26
                        value_30 = value_29
                    value_31 = _roots.keep(value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l124_90f030d837_7
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("Object")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l127_ca7e0756c7_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l127_ca7e0756c7_36
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = "create"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l128_3a025aedb1_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l127_ca7e0756c7_36
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l128_3a025aedb1_43
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l129_56603719a4_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l129_56603719a4_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l129_56603719a4_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l127_ca7e0756c7_36
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l128_3a025aedb1_43
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l121_e79894b9e9_1.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell("symbols")
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell("symbols")
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_60, value_61, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell("intercept")
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_58, value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _roots.keep(_Vector([value_69], 1))
                            local_t2p_l130_57da4bd172_70 = _roots.bind(_Cell(value_70))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l130_57da4bd172_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_79 = local_t2p_l124_90f030d837_7
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l131_8161343142_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l131_8161343142_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = local_t2p_l122_6062ad4e09_2.get()
                        local_t2p_l132_5f21fb8a24_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_83)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_85 = local_t2p_l123_b768544202_3.get()
                            local_t2p_l133_93c8fd8dd5_85 = value_85
                            _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_85)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_87 = local_t2p_l131_8161343142_81
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l132_5f21fb8a24_83
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l133_93c8fd8dd5_85
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(True)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_88, value_90, value_92, value_93)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = local_t2p_l133_93c8fd8dd5_85
                        value_96 = value_95
                    value_97 = _roots.keep(value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_98 = local_t2p_l121_e79894b9e9_1.get()
                        local_t2p_l134_a802cd0be7_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_98)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l134_a802cd0be7_98
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = "extend"
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_101, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l135_096085a258_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l135_096085a258_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l134_a802cd0be7_98
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l135_096085a258_105
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_108, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l136_ae846fa7aa_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_113 = local_t2p_l136_ae846fa7aa_111
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = local_t2p_l134_a802cd0be7_98
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = local_t2p_l135_096085a258_105
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_119 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_119)
                                    local_t2p_l137_81d478ef98_119 = value_119
                                    _roots.scopes[-1].append(local_t2p_l137_81d478ef98_119)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_121 = local_t2p_l137_81d478ef98_119
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell("symbols")
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_124, value_125, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell("intercept")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = local_t2p_l124_90f030d837_7
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_122, value_133, value_137)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_139 = local_t2p_l137_81d478ef98_119
                                value_140 = value_139
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _roots.keep(_Vector([value_141], 1))
                            local_t2p_l138_ca7e7b6362_142 = _roots.bind(_Cell(value_142))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_144 = _roots.keep(local_t2p_l138_ca7e7b6362_142)
                        value_145 = value_144
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_114, value_116, value_118, value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = value_147
                _roots.operands[0].append(value_148)
                return value_148
            except (_Return, _Thrown) as _stmt_error:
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
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_149)
                return value_149
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c = False
def fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c = True
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l140_e536a2cffc_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l141_870182163f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l141_870182163f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e = False
def fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l146_e0c98ecf34_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l146_e0c98ecf34_5)
                    value_8 = value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_9)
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

def fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3, local_t2p_l151_9fc4f6207a_4):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344"
    with state._heap.frame(state, (local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3, local_t2p_l151_9fc4f6207a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l147_f90dc91665_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l151_9fc4f6207a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l148_6d4368a803_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l149_a3697c3e83_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44 = False
def fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44, unit_14789ed3641d, unit_276400ce220d, unit_2e5ff991553d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_adc6ddd27694, unit_b692c8740207, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44:
        from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44 = True
    with state._heap.frame(state, (local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("self")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l155_a896252f35_6 = value_6
                _roots.scopes[-1].append(local_t2p_l155_a896252f35_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l156_cfe87aebb9_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("symbols")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("symbols")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_11, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("isolate")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l157_50fb04dc1b_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = _Cell("Object")
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(True)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_19, value_20)
                                    _stmt_stack[-1].append(value_21)
                                    local_t2p_l158_d72a5b5a82_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_21)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l158_d72a5b5a82_21
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = "create"
                                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                                    _stmt_stack[-1].append(value_28)
                                    local_t2p_l159_6525af1b89_28 = value_28
                                    _roots.scopes[-1].append(local_t2p_l159_6525af1b89_28)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l158_d72a5b5a82_21
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l159_6525af1b89_28
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    local_t2p_l160_dba3228c45_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l160_dba3228c45_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_36 = local_t2p_l160_dba3228c45_34
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l158_d72a5b5a82_21
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l159_6525af1b89_28
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                with _roots.heap.scope_context:
                                    try:
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        value_43 = _Cell(value_42)
                                        value_44 = _Vector([value_43], 1)
                                        local_t2p_l161_56399994a4_44 = _roots.bind(_Cell(value_44))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_46 = _roots.keep(local_t2p_l161_56399994a4_44)
                                    value_47 = value_46
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = value_49
                            local_t2p_l162_8080691cd2_50 = value_50
                            _roots.scopes[-1].append(local_t2p_l162_8080691cd2_50)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l156_cfe87aebb9_8
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l157_50fb04dc1b_17
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l162_8080691cd2_50
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(True)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_53, value_55, value_57, value_58)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = local_t2p_l162_8080691cd2_50
                        value_61 = value_60
                    value_62 = _roots.keep(value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_63 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l163_2b47db7f96_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_63)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("symbols")
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("symbols")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_66, value_67, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("intercept")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l164_eedf7b2887_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_74 = _Cell("Object")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(True)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_74, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l165_e9f40e69ab_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l165_e9f40e69ab_76
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = "create"
                                    value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_79, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    local_t2p_l166_17780fbaaa_83 = value_83
                                    _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l165_e9f40e69ab_76
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l166_17780fbaaa_83
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_86, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l167_539316a31d_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l167_539316a31d_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_91 = local_t2p_l167_539316a31d_89
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = local_t2p_l165_e9f40e69ab_76
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l166_17780fbaaa_83
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                with _roots.heap.scope_context:
                                    try:
                                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        value_98 = _Cell(value_97)
                                        value_99 = _Vector([value_98], 1)
                                        local_t2p_l168_b0cb593167_99 = _roots.bind(_Cell(value_99))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_101 = _roots.keep(local_t2p_l168_b0cb593167_99)
                                    value_102 = value_101
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_92, value_94, value_96, value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = value_104
                            local_t2p_l169_cfb1510321_105 = value_105
                            _roots.scopes[-1].append(local_t2p_l169_cfb1510321_105)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_107 = local_t2p_l163_2b47db7f96_63
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l164_eedf7b2887_72
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l169_cfb1510321_105
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_108, value_110, value_112, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = local_t2p_l169_cfb1510321_105
                        value_116 = value_115
                    value_117 = _roots.keep(value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l155_a896252f35_6
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("Proxy")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(True)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_120, value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l153_32630c5be0_1.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("ReflectService")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("ReflectService")
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_127, value_128, value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell("handler")
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_131, value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _roots.keep(_Vector([value_125, value_134], 2))
                        local_t2p_l170_ee05324780_135 = _roots.bind(_Cell(value_135))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_137 = _roots.keep(local_t2p_l170_ee05324780_135)
                    value_138 = value_137
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_123, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_141)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_143 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l171_a234491217_143 = value_143
                        _roots.scopes[-1].append(local_t2p_l171_a234491217_143)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_145 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell("symbols")
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("symbols")
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_146, value_147, value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("root")
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_150, value_151)
                        _stmt_stack[-1].append(value_152)
                        local_t2p_l172_329f1406cf_152 = value_152
                        _roots.scopes[-1].append(local_t2p_l172_329f1406cf_152)
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_154 = local_t2p_l155_a896252f35_6
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                            _stmt_stack[-1].append(value_156)
                            local_t2p_l173_06567c6827_156 = value_156
                            _roots.scopes[-1].append(local_t2p_l173_06567c6827_156)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_158 = local_t2p_l171_a234491217_143
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = local_t2p_l172_329f1406cf_152
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = local_t2p_l173_06567c6827_156
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(True)
                            _stmt_stack[-1].append(value_164)
                            value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_159, value_161, value_163, value_164)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_166 = local_t2p_l173_06567c6827_156
                        value_167 = value_166
                    value_168 = _roots.keep(value_167)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_169 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l174_40543aba3e_169 = value_169
                        _roots.scopes[-1].append(local_t2p_l174_40543aba3e_169)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_171 = "baseUrl"
                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                        local_t2p_l175_9a4619eb6b_172 = value_172
                        _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_172)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_174 = _Cell("undefined")
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(True)
                            _stmt_stack[-1].append(value_175)
                            value_176 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_174, value_175)
                            _stmt_stack[-1].append(value_176)
                            local_t2p_l176_e12fe5541c_176 = value_176
                            _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_176)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_178 = local_t2p_l174_40543aba3e_169
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = local_t2p_l175_9a4619eb6b_172
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = local_t2p_l176_e12fe5541c_176
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(True)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_179, value_181, value_183, value_184)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_186 = local_t2p_l176_e12fe5541c_176
                        value_187 = value_186
                    value_188 = _roots.keep(value_187)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_189 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l177_6943ff4e80_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_189)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_191 = "fiber"
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                        local_t2p_l178_3fae759af4_192 = value_192
                        _roots.scopes[-1].append(local_t2p_l178_3fae759af4_192)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_194 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell("Fiber")
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell("Fiber")
                            _stmt_stack[-1].append(value_197)
                            value_198 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_195, value_196, value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_200 = local_t2p_l155_a896252f35_6
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_204 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_204)
                                            local_t2p_l179_3f91bb9e57_204 = value_204
                                            _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_204)
                                        value_206 = local_t2p_l179_3f91bb9e57_204
                                        value_207 = value_206
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_209 = _Cell("Object")
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = _Cell(True)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_209, value_210)
                                            _stmt_stack[-1].append(value_211)
                                            local_t2p_l180_1b5db7117d_211 = value_211
                                            _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_211)
                                        with _roots.heap.statement_context:
                                            value_213 = local_t2p_l180_1b5db7117d_211
                                            value_214 = _Cell(value_213)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = "create"
                                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_214, value_217)
                                            _stmt_stack[-1].append(value_218)
                                            local_t2p_l181_d33c509333_218 = value_218
                                            _roots.scopes[-1].append(local_t2p_l181_d33c509333_218)
                                        with _roots.heap.statement_context:
                                            value_220 = local_t2p_l180_1b5db7117d_211
                                            value_221 = _Cell(value_220)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = local_t2p_l181_d33c509333_218
                                            value_223 = _Cell(value_222)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_221, value_223)
                                            _stmt_stack[-1].append(value_224)
                                            local_t2p_l182_cadb927072_224 = value_224
                                            _roots.scopes[-1].append(local_t2p_l182_cadb927072_224)
                                        value_226 = local_t2p_l182_cadb927072_224
                                        value_227 = _Cell(value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = local_t2p_l180_1b5db7117d_211
                                        value_229 = _Cell(value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = local_t2p_l181_d33c509333_218
                                        value_231 = _Cell(value_230)
                                        _stmt_stack[-1].append(value_231)
                                        def value_232():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    value_234 = _Cell(value_233)
                                                    value_235 = _Vector([value_234], 1)
                                                    local_t2p_l183_c8ce4b4dfb_235 = _roots.bind(_Cell(value_235))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_237 = _roots.keep(local_t2p_l183_c8ce4b4dfb_235)
                                                value_238 = value_237
                                            return value_238
                                        value_239 = _roots.keep(value_232())
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_227, value_229, value_231, value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = value_241
                                    value_243 = _Cell(value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell("")
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell("")
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell(False)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(True)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = local_t2p_l152_3241db987f_0.get()
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    def value_253(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_254 = capture0.get()
                                            value_255 = _Cell(value_254)
                                            return value_253(value_255)
                                        return _Function(fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344), (state, capture0,))
                                    value_256 = _roots.keep(value_253(value_252))
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_246, value_247, value_248, value_249, value_250, value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = _Cell(value_258)
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = _roots.keep(_Vector([value_203, value_208, value_243, value_245, value_259], 5))
                                    local_t2p_l184_b59a86a168_260 = _roots.bind(_Cell(value_260))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_262 = _roots.keep(local_t2p_l184_b59a86a168_260)
                                value_263 = value_262
                            value_264 = _Cell(value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_199, value_264)
                            _stmt_stack[-1].append(value_265)
                            local_t2p_l185_cf50a3ed13_265 = value_265
                            _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_265)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_267 = local_t2p_l177_6943ff4e80_189
                            value_268 = _Cell(value_267)
                            _stmt_stack[-1].append(value_268)
                            value_269 = local_t2p_l178_3fae759af4_192
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = local_t2p_l185_cf50a3ed13_265
                            value_272 = _Cell(value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(True)
                            _stmt_stack[-1].append(value_273)
                            value_274 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_268, value_270, value_272, value_273)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_275 = local_t2p_l185_cf50a3ed13_265
                        value_276 = value_275
                    value_277 = _roots.keep(value_276)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_278 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l186_9ff616a9ae_278 = value_278
                        _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_278)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_280 = "reflect"
                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                        local_t2p_l187_a8ac76b31e_281 = value_281
                        _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_281)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_283 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062.get()
                            _stmt_stack[-1].append(value_283)
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell("ReflectService")
                            _stmt_stack[-1].append(value_285)
                            value_286 = _Cell("ReflectService")
                            _stmt_stack[-1].append(value_286)
                            value_287 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_284, value_285, value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_289 = local_t2p_l155_a896252f35_6
                                    value_290 = _Cell(value_289)
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = _Cell(value_291)
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = _roots.keep(_Vector([value_292], 1))
                                    local_t2p_l188_42f5e9db0d_293 = _roots.bind(_Cell(value_293))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_295 = _roots.keep(local_t2p_l188_42f5e9db0d_293)
                                value_296 = value_295
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_288, value_297)
                            _stmt_stack[-1].append(value_298)
                            local_t2p_l189_8a5c294126_298 = value_298
                            _roots.scopes[-1].append(local_t2p_l189_8a5c294126_298)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_300 = local_t2p_l186_9ff616a9ae_278
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = local_t2p_l187_a8ac76b31e_281
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = local_t2p_l189_8a5c294126_298
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            value_306 = _Cell(True)
                            _stmt_stack[-1].append(value_306)
                            value_307 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_301, value_303, value_305, value_306)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_308 = local_t2p_l189_8a5c294126_298
                        value_309 = value_308
                    value_310 = _roots.keep(value_309)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_311 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l190_f685e4f0ec_311 = value_311
                        _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_311)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_313 = "registry"
                        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                        local_t2p_l191_cb775d94fb_314 = value_314
                        _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_314)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_316 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
                            _stmt_stack[-1].append(value_316)
                            value_317 = _Cell(value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = _Cell("RegistryService")
                            _stmt_stack[-1].append(value_318)
                            value_319 = _Cell("RegistryService")
                            _stmt_stack[-1].append(value_319)
                            value_320 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_317, value_318, value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = _Cell(value_320)
                            _stmt_stack[-1].append(value_321)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_322 = local_t2p_l155_a896252f35_6
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _Cell(value_324)
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _roots.keep(_Vector([value_325], 1))
                                    local_t2p_l192_b4c235048b_326 = _roots.bind(_Cell(value_326))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_328 = _roots.keep(local_t2p_l192_b4c235048b_326)
                                value_329 = value_328
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_321, value_330)
                            _stmt_stack[-1].append(value_331)
                            local_t2p_l193_447a231ebb_331 = value_331
                            _roots.scopes[-1].append(local_t2p_l193_447a231ebb_331)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_333 = local_t2p_l190_f685e4f0ec_311
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = local_t2p_l191_cb775d94fb_314
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = local_t2p_l193_447a231ebb_331
                            value_338 = _Cell(value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(True)
                            _stmt_stack[-1].append(value_339)
                            value_340 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_334, value_336, value_338, value_339)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_341 = local_t2p_l193_447a231ebb_331
                        value_342 = value_341
                    value_343 = _roots.keep(value_342)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_344 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l194_cfeac37c04_344 = value_344
                        _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_344)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_346 = "events"
                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_346,))
                        local_t2p_l195_c327a541d6_347 = value_347
                        _roots.scopes[-1].append(local_t2p_l195_c327a541d6_347)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_349 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
                            _stmt_stack[-1].append(value_349)
                            value_350 = _Cell(value_349)
                            _stmt_stack[-1].append(value_350)
                            value_351 = _Cell("EventsService")
                            _stmt_stack[-1].append(value_351)
                            value_352 = _Cell("EventsService")
                            _stmt_stack[-1].append(value_352)
                            value_353 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_350, value_351, value_352)
                            _stmt_stack[-1].append(value_353)
                            value_354 = _Cell(value_353)
                            _stmt_stack[-1].append(value_354)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_355 = local_t2p_l155_a896252f35_6
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356)
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = _Cell(value_357)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = _roots.keep(_Vector([value_358], 1))
                                    local_t2p_l196_c7afb23433_359 = _roots.bind(_Cell(value_359))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_361 = _roots.keep(local_t2p_l196_c7afb23433_359)
                                value_362 = value_361
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_354, value_363)
                            _stmt_stack[-1].append(value_364)
                            local_t2p_l197_205f8a75d2_364 = value_364
                            _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_364)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_366 = local_t2p_l194_cfeac37c04_344
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = local_t2p_l195_c327a541d6_347
                            value_369 = _Cell(value_368)
                            _stmt_stack[-1].append(value_369)
                            value_370 = local_t2p_l197_205f8a75d2_364
                            value_371 = _Cell(value_370)
                            _stmt_stack[-1].append(value_371)
                            value_372 = _Cell(True)
                            _stmt_stack[-1].append(value_372)
                            value_373 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_367, value_369, value_371, value_372)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_374 = local_t2p_l197_205f8a75d2_364
                        value_375 = value_374
                    value_376 = _roots.keep(value_375)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_377 = local_t2p_l153_32630c5be0_1.get()
                        local_t2p_l198_da5bf2b888_377 = value_377
                        _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_377)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_379 = "logger"
                        value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_379,))
                        local_t2p_l199_7c77063e68_380 = value_380
                        _roots.scopes[-1].append(local_t2p_l199_7c77063e68_380)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_382 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                            _stmt_stack[-1].append(value_382)
                            value_383 = _Cell(value_382)
                            _stmt_stack[-1].append(value_383)
                            value_384 = _Cell("LoggerService")
                            _stmt_stack[-1].append(value_384)
                            value_385 = _Cell("LoggerService")
                            _stmt_stack[-1].append(value_385)
                            value_386 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_383, value_384, value_385)
                            _stmt_stack[-1].append(value_386)
                            value_387 = _Cell(value_386)
                            _stmt_stack[-1].append(value_387)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_388 = local_t2p_l155_a896252f35_6
                                    value_389 = _Cell(value_388)
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_389)
                                    _stmt_stack[-1].append(value_390)
                                    value_391 = _Cell(value_390)
                                    _stmt_stack[-1].append(value_391)
                                    value_392 = _roots.keep(_Vector([value_391], 1))
                                    local_t2p_l200_41909c15b8_392 = _roots.bind(_Cell(value_392))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_394 = _roots.keep(local_t2p_l200_41909c15b8_392)
                                value_395 = value_394
                            value_396 = _Cell(value_395)
                            _stmt_stack[-1].append(value_396)
                            value_397 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_387, value_396)
                            _stmt_stack[-1].append(value_397)
                            local_t2p_l201_6cec617665_397 = value_397
                            _roots.scopes[-1].append(local_t2p_l201_6cec617665_397)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_399 = local_t2p_l198_da5bf2b888_377
                            value_400 = _Cell(value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = local_t2p_l199_7c77063e68_380
                            value_402 = _Cell(value_401)
                            _stmt_stack[-1].append(value_402)
                            value_403 = local_t2p_l201_6cec617665_397
                            value_404 = _Cell(value_403)
                            _stmt_stack[-1].append(value_404)
                            value_405 = _Cell(True)
                            _stmt_stack[-1].append(value_405)
                            value_406 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_400, value_402, value_404, value_405)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_407 = local_t2p_l201_6cec617665_397
                        value_408 = value_407
                    value_409 = _roots.keep(value_408)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_410 = local_t2p_l153_32630c5be0_1.get()
                        _stmt_stack[-1].append(value_410)
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = _Cell("reflect")
                        _stmt_stack[-1].append(value_412)
                        value_413 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_411, value_412)
                        _stmt_stack[-1].append(value_413)
                        local_t2p_l202_29620d5fd4_413 = value_413
                        _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_413)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_415 = local_t2p_l202_29620d5fd4_413
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = "namespace"
                        value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                        _stmt_stack[-1].append(value_418)
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_416, value_419)
                        _stmt_stack[-1].append(value_420)
                        local_t2p_l203_4e0e49947a_420 = value_420
                        _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_420)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_422 = local_t2p_l202_29620d5fd4_413
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = local_t2p_l203_4e0e49947a_420
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_423, value_425)
                        _stmt_stack[-1].append(value_426)
                        local_t2p_l204_5d2babe075_426 = value_426
                        _roots.scopes[-1].append(local_t2p_l204_5d2babe075_426)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_428 = local_t2p_l204_5d2babe075_426
                    value_429 = _Cell(value_428)
                    _stmt_stack[-1].append(value_429)
                    value_430 = local_t2p_l202_29620d5fd4_413
                    value_431 = _Cell(value_430)
                    _stmt_stack[-1].append(value_431)
                    value_432 = local_t2p_l203_4e0e49947a_420
                    value_433 = _Cell(value_432)
                    _stmt_stack[-1].append(value_433)
                    with _roots.heap.scope_context:
                        try:
                            value_434 = "std"
                            value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                            value_436 = _Cell(value_435)
                            value_437 = _Vector([value_436], 1)
                            local_t2p_l205_1523613f66_437 = _roots.bind(_Cell(value_437))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_439 = _roots.keep(local_t2p_l205_1523613f66_437)
                        value_440 = value_439
                    value_441 = _Cell(value_440)
                    _stmt_stack[-1].append(value_441)
                    value_442 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_429, value_431, value_433, value_441)
                    _stmt_stack[-1].append(value_442)
                    value_443 = value_442
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_444 = local_t2p_l153_32630c5be0_1.get()
                        _stmt_stack[-1].append(value_444)
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        value_446 = _Cell("fiber")
                        _stmt_stack[-1].append(value_446)
                        value_447 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_445, value_446)
                        _stmt_stack[-1].append(value_447)
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = _Cell("_disposables")
                        _stmt_stack[-1].append(value_449)
                        value_450 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_448, value_449)
                        _stmt_stack[-1].append(value_450)
                        local_t2p_l206_5d7f623191_450 = value_450
                        _roots.scopes[-1].append(local_t2p_l206_5d7f623191_450)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_452 = local_t2p_l206_5d7f623191_450
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        value_454 = "clear"
                        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_453, value_456)
                        _stmt_stack[-1].append(value_457)
                        local_t2p_l207_f203ca8f52_457 = value_457
                        _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_457)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_459 = local_t2p_l206_5d7f623191_450
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = local_t2p_l207_f203ca8f52_457
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_460, value_462)
                        _stmt_stack[-1].append(value_463)
                        local_t2p_l208_22c452a454_463 = value_463
                        _roots.scopes[-1].append(local_t2p_l208_22c452a454_463)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_465 = local_t2p_l208_22c452a454_463
                    value_466 = _Cell(value_465)
                    _stmt_stack[-1].append(value_466)
                    value_467 = local_t2p_l206_5d7f623191_450
                    value_468 = _Cell(value_467)
                    _stmt_stack[-1].append(value_468)
                    value_469 = local_t2p_l207_f203ca8f52_457
                    value_470 = _Cell(value_469)
                    _stmt_stack[-1].append(value_470)
                    with _roots.heap.scope_context:
                        try:
                            value_471 = _Vector([], 0)
                            local_t2p_l209_724b6680cc_471 = _roots.bind(_Cell(value_471))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_473 = _roots.keep(local_t2p_l209_724b6680cc_471)
                        value_474 = value_473
                    value_475 = _Cell(value_474)
                    _stmt_stack[-1].append(value_475)
                    value_476 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_466, value_468, value_470, value_475)
                    _stmt_stack[-1].append(value_476)
                    value_477 = value_476
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_478 = local_t2p_l155_a896252f35_6
                value_479 = _Cell(value_478)
                _stmt_stack[-1].append(value_479)
                value_480 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_479)
                _stmt_stack[-1].append(value_480)
                _roots.operands[0].append(value_480)
                return value_480
            except (_Return, _Thrown) as _stmt_error:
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
                value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_481)
                return value_481
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce(state, local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, local_t2p_l213_82c75efeee_3):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce"
    with state._heap.frame(state, (local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, local_t2p_l213_82c75efeee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l210_0f00f135c2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l211_804722c2e7_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l213_82c75efeee_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44(state, value_6, value_8, value_10)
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

def fn_vendor_cordis_src_context_ts_t2p_module__1d9ee31fed(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__1d9ee31fed"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_context_ts_Context_224_4026dc848b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_context_ts__initializa_140c9d9589 = False
def fn_vendor_cordis_src_context_ts__initializa_140c9d9589(state) -> None:
    "Generated function: fn_vendor_cordis_src_context_ts__initializa_140c9d9589"
    global _linked_fn_vendor_cordis_src_context_ts__initializa_140c9d9589, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts__initializa_140c9d9589:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts__initializa_140c9d9589 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9), (state, ))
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
                value_10 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9), (state, ))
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
                value_19 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/context.ts")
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

_linked_fn_vendor_cordis_src_context_ts_Context_224_74d84df973 = False
def fn_vendor_cordis_src_context_ts_Context_224_74d84df973(state):
    "Generated function: fn_vendor_cordis_src_context_ts_Context_224_74d84df973"
    global _linked_fn_vendor_cordis_src_context_ts_Context_224_74d84df973, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_Context_224_74d84df973:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_Context_224_74d84df973 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Context")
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

_linked_fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943 = False
def fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943 = True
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

def fn_vendor_cordis_src_context_ts__initializa_3c56ef4e4d(state) -> None:
    "Generated function: fn_vendor_cordis_src_context_ts__initializa_3c56ef4e4d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_cordis_src_context_ts__initializa_140c9d9589(state)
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
