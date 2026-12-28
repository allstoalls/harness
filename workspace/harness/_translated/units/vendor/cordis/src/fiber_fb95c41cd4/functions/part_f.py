# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b, unit_065c0f55de4e, unit_11ed6c08da3e, unit_232313f05355, unit_2f3b6f3333d2, unit_3d0c4d3b503e, unit_46d50e75275d, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_5af20307eeeb, unit_5bbac5f8a3a6, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0a667bbea49, unit_ab73eb7c742f, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_adc6ddd27694, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_fiber_ts_kValidationEr_f38983d647.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l69_b7c6e616fa_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l69_b7c6e616fa_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "for"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l70_df915044d4_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l69_b7c6e616fa_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l70_df915044d4_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l71_410ee583b3_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l71_410ee583b3_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l69_b7c6e616fa_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l70_df915044d4_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = "ValidationError"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                            value_28 = _Cell(value_27)
                            value_29 = _Vector([value_28], 1)
                            local_t2p_l72_8a8b358134_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l72_8a8b358134_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_21, value_23, value_25, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_40 = _Cell("ValidationError")
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l73_0c46b7f83c_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = _Cell("TypeError")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(True)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l74_dfd2936577_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l74_dfd2936577_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = _Cell("ValidationError")
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l73_0c46b7f83c_42
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l74_dfd2936577_46
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        def value_53(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_54 = capture0.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture1.get()
                                value_57 = _storage._copy_1aae260824799b(value_56, True)
                                value_58 = _Cell(value_57)
                                return value_53(value_55, value_58)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8), (state, capture0, capture1,))
                        value_59 = _roots.keep(value_53(value_50, value_52))
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l74_dfd2936577_46
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_48, value_60, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l75_8904cfc5f1_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l75_8904cfc5f1_63
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("prototype")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l76_7abea40ec6_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l75_8904cfc5f1_63
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("is")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("is")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(1.0)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l73_0c46b7f83c_42
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l74_dfd2936577_46
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        def value_79(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_80 = capture0.get()
                                value_81 = _Cell(value_80)
                                value_82 = capture1.get()
                                value_83 = _storage._copy_1aae260824799b(value_82, True)
                                value_84 = _Cell(value_83)
                                return value_79(value_81, value_84)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732), (state, capture0, capture1,))
                        value_85 = _roots.keep(value_79(value_76, value_78))
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_73, value_74, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_71, value_72, value_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l75_8904cfc5f1_63
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("normalizePath")
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("normalizePath")
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(0.0)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l73_0c46b7f83c_42
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l74_dfd2936577_46
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                value_102 = capture1.get()
                                value_103 = _storage._copy_1aae260824799b(value_102, True)
                                value_104 = _Cell(value_103)
                                return value_99(value_101, value_104)
                            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654), (state, capture0, capture1,))
                        value_105 = _roots.keep(value_99(value_96, value_98))
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_93, value_94, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_91, value_92, value_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l75_8904cfc5f1_63
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("formatPath")
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell("formatPath")
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(1.0)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l73_0c46b7f83c_42
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = local_t2p_l74_dfd2936577_46
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        def value_119(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_120 = capture0.get()
                                value_121 = _Cell(value_120)
                                value_122 = capture1.get()
                                value_123 = _storage._copy_1aae260824799b(value_122, True)
                                value_124 = _Cell(value_123)
                                return value_119(value_121, value_124)
                            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403), (state, capture0, capture1,))
                        value_125 = _roots.keep(value_119(value_116, value_118))
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_113, value_114, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_111, value_112, value_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l73_0c46b7f83c_42
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l75_8904cfc5f1_63
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_133)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_135 = local_t2p_l75_8904cfc5f1_63
                    value_136 = value_135
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_137)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_top_2321__b022e44a5a(state)
                local_t2p_l77_93acd82ba8_139 = value_139
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = state.global_vendor_cordis_src_fiber_ts_effectInertia_8a6310a0d7.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("WeakMap")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(True)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_143, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                with _roots.heap.scope_context:
                    try:
                        value_147 = _Vector([], 0)
                        local_t2p_l78_74f2c69a00_147 = _roots.bind(_Cell(value_147))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_149 = _roots.keep(local_t2p_l78_74f2c69a00_147)
                    value_150 = value_149
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_146, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_142, value_153)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_155 = state.global_vendor_cordis_src_fiber_ts_CordisError_5_16243523ec.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_157 = _Cell("CordisError")
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(False)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_157, value_158)
                        _stmt_stack[-1].append(value_159)
                        local_t2p_l79_e582939d8a_159 = value_159
                        _roots.scopes[-1].append(local_t2p_l79_e582939d8a_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = _Cell("Error")
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(True)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_161, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l80_57d75c6e32_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_165 = _Cell("CordisError")
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l79_e582939d8a_159
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = local_t2p_l80_57d75c6e32_163
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        def value_170(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_construct_e571f902e4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_171 = capture0.get()
                                value_172 = _Cell(value_171)
                                value_173 = capture1.get()
                                value_174 = _storage._copy_1aae260824799b(value_173, True)
                                value_175 = _Cell(value_174)
                                return value_170(value_172, value_175)
                            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_construct_e571f902e4, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_construct_e571f902e4), (state, capture0, capture1,))
                        value_176 = _roots.keep(value_170(value_167, value_169))
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l80_57d75c6e32_163
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_165, value_177, value_179)
                        _stmt_stack[-1].append(value_180)
                        local_t2p_l81_ac80d6242e_180 = value_180
                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_180)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l81_ac80d6242e_180
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("prototype")
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_183, value_184)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l82_620cd159b2_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_185)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_187 = local_t2p_l79_e582939d8a_159
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = local_t2p_l81_ac80d6242e_180
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_188, value_190)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_192 = local_t2p_l81_ac80d6242e_180
                    value_193 = value_192
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_194)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_196 = state.global_vendor_cordis_src_fiber_ts_CordisError_5_16243523ec.get()
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("CordisError")
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_197, value_198)
                        _stmt_stack[-1].append(value_199)
                        local_t2p_l83_8862fa430a_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_199)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l83_8862fa430a_199
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell("Code")
                        _stmt_stack[-1].append(value_203)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_204 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_204)
                                local_t2p_l84_b80febd6a6_204 = value_204
                                _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_204)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_206 = local_t2p_l84_b80febd6a6_204
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell("INACTIVE_EFFECT")
                                _stmt_stack[-1].append(value_208)
                                value_209 = "cannot create effect on inactive context"
                                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_209,))
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_207, value_208, value_211)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = local_t2p_l84_b80febd6a6_204
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSet_43334____7ecbd33876(state, value_202, value_203, value_215)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_217 = None
                local_t2p_l85_d19e62c43f_217 = value_217
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_219 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6446_4f9dc630eb.get()
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = "__INACTIVE__"
                value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_221,))
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_220, value_223)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_225 = state.global_vendor_cordis_src_fiber_ts_Fiber_6691____841ba73203.get()
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_227 = _Cell("Fiber")
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(False)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_227, value_228)
                        _stmt_stack[-1].append(value_229)
                        local_t2p_l86_e42fdd540d_229 = value_229
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_229)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l87_b8501ed3b0_231 = value_231
                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_231)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_233 = _Cell("Fiber")
                        _stmt_stack[-1].append(value_233)
                        value_234 = local_t2p_l86_e42fdd540d_229
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        def value_236(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_237 = capture0.get()
                                value_238 = _Cell(value_237)
                                return value_236(value_238)
                            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527), (state, capture0,))
                        value_239 = _roots.keep(value_236(value_235))
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = local_t2p_l87_b8501ed3b0_231
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_233, value_240, value_242)
                        _stmt_stack[-1].append(value_243)
                        local_t2p_l88_53a4f681e3_243 = value_243
                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_243)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_245 = local_t2p_l88_53a4f681e3_243
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell("prototype")
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_246, value_247)
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l89_8ab40717a2_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_250 = local_t2p_l89_8ab40717a2_248
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell("name")
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell("")
                        _stmt_stack[-1].append(value_253)
                        value_254 = local_t2p_l86_e42fdd540d_229
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        def value_256(capture0):
                            def invoke(argument1, argument2):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_1260_2fcfd047d8(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_257 = capture0.get()
                                value_258 = _Cell(value_257)
                                return value_256(value_258)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_1260_2fcfd047d8, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_1260_2fcfd047d8), (state, capture0,))
                        value_259 = _roots.keep(value_256(value_255))
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_67177____80b1222c1c(state, value_253, value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(False)
                        _stmt_stack[-1].append(value_265)
                        value_266 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineAccessor_36332____715de1a10c(state, value_251, value_252, value_262, value_264, value_265)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_267 = local_t2p_l89_8ab40717a2_248
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell("assertActive")
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell("assertActive")
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(0.0)
                        _stmt_stack[-1].append(value_271)
                        value_272 = local_t2p_l86_e42fdd540d_229
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        def value_274(capture0):
                            def invoke(argument1, argument2):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_1302_2d3e95ee37(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_275 = capture0.get()
                                value_276 = _Cell(value_275)
                                return value_274(value_276)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_1302_2d3e95ee37, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_1302_2d3e95ee37), (state, capture0,))
                        value_277 = _roots.keep(value_274(value_273))
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_270, value_271, value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_268, value_269, value_280)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_282 = local_t2p_l89_8ab40717a2_248
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell("_execute")
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell("_execute")
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(1.0)
                        _stmt_stack[-1].append(value_286)
                        value_287 = local_t2p_l86_e42fdd540d_229
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        def value_289(capture0):
                            def invoke(argument1, argument2):
                                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_290 = capture0.get()
                                value_291 = _Cell(value_290)
                                return value_289(value_291)
                            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f), (state, capture0,))
                        value_292 = _roots.keep(value_289(value_288))
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_285, value_286, value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_283, value_284, value_295)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_297 = local_t2p_l89_8ab40717a2_248
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell("effect")
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell("effect")
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(1.0)
                        _stmt_stack[-1].append(value_301)
                        value_302 = local_t2p_l86_e42fdd540d_229
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        def value_304(capture0):
                            def invoke(argument1, argument2):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1559_618dadee83(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_305 = capture0.get()
                                value_306 = _Cell(value_305)
                                return value_304(value_306)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1559_618dadee83, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1559_618dadee83), (state, capture0,))
                        value_307 = _roots.keep(value_304(value_303))
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_300, value_301, value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_298, value_299, value_310)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_312 = local_t2p_l89_8ab40717a2_248
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell("getEffects")
                        _stmt_stack[-1].append(value_314)
                        value_315 = _Cell("getEffects")
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell(0.0)
                        _stmt_stack[-1].append(value_316)
                        value_317 = local_t2p_l86_e42fdd540d_229
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        def value_319(capture0):
                            def invoke(argument1, argument2):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2027_83e4fcb92b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_320 = capture0.get()
                                value_321 = _Cell(value_320)
                                return value_319(value_321)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2027_83e4fcb92b, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2027_83e4fcb92b), (state, capture0,))
                        value_322 = _roots.keep(value_319(value_318))
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_315, value_316, value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_313, value_314, value_325)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_327 = local_t2p_l89_8ab40717a2_248
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell("_getState")
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell("_getState")
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(0.0)
                        _stmt_stack[-1].append(value_331)
                        value_332 = local_t2p_l86_e42fdd540d_229
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        def value_334(capture0):
                            def invoke(argument1, argument2):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2042_7cd78f96ed(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_335 = capture0.get()
                                value_336 = _Cell(value_335)
                                return value_334(value_336)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2042_7cd78f96ed, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2042_7cd78f96ed), (state, capture0,))
                        value_337 = _roots.keep(value_334(value_333))
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_330, value_331, value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_328, value_329, value_340)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_342 = local_t2p_l89_8ab40717a2_248
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell("_updateState")
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell("_updateState")
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell(1.0)
                        _stmt_stack[-1].append(value_346)
                        value_347 = local_t2p_l86_e42fdd540d_229
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        def value_349(capture0):
                            def invoke(argument1, argument2):
                                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_350 = capture0.get()
                                value_351 = _Cell(value_350)
                                return value_349(value_351)
                            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69), (state, capture0,))
                        value_352 = _roots.keep(value_349(value_348))
                        value_353 = _Cell(value_352)
                        _stmt_stack[-1].append(value_353)
                        value_354 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_345, value_346, value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_343, value_344, value_355)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_357 = local_t2p_l89_8ab40717a2_248
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell("_checkImpl")
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell("_checkImpl")
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell(1.0)
                        _stmt_stack[-1].append(value_361)
                        value_362 = local_t2p_l86_e42fdd540d_229
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        def value_364(capture0):
                            def invoke(argument1, argument2):
                                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_365 = capture0.get()
                                value_366 = _Cell(value_365)
                                return value_364(value_366)
                            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7), (state, capture0,))
                        value_367 = _roots.keep(value_364(value_363))
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_360, value_361, value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_358, value_359, value_370)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_372 = local_t2p_l89_8ab40717a2_248
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell("_refresh")
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell("_refresh")
                        _stmt_stack[-1].append(value_375)
                        value_376 = _Cell(0.0)
                        _stmt_stack[-1].append(value_376)
                        value_377 = local_t2p_l86_e42fdd540d_229
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        def value_379(capture0):
                            def invoke(argument1, argument2):
                                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_380 = capture0.get()
                                value_381 = _Cell(value_380)
                                return value_379(value_381)
                            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b), (state, capture0,))
                        value_382 = _roots.keep(value_379(value_378))
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_375, value_376, value_383)
                        _stmt_stack[-1].append(value_384)
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_373, value_374, value_385)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_387 = local_t2p_l89_8ab40717a2_248
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell("_setEpoch")
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell("_setEpoch")
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell(1.0)
                        _stmt_stack[-1].append(value_391)
                        value_392 = local_t2p_l86_e42fdd540d_229
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        def value_394(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_395 = capture0.get()
                                value_396 = _Cell(value_395)
                                return value_394(value_396)
                            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073), (state, capture0,))
                        value_397 = _roots.keep(value_394(value_393))
                        value_398 = _Cell(value_397)
                        _stmt_stack[-1].append(value_398)
                        value_399 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_390, value_391, value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_388, value_389, value_400)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_402 = local_t2p_l89_8ab40717a2_248
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        value_404 = _Cell("rawConfig")
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell("")
                        _stmt_stack[-1].append(value_405)
                        value_406 = local_t2p_l86_e42fdd540d_229
                        value_407 = _Cell(value_406)
                        _stmt_stack[-1].append(value_407)
                        def value_408(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_409 = capture0.get()
                                value_410 = _Cell(value_409)
                                return value_408(value_410)
                            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819), (state, capture0,))
                        value_411 = _roots.keep(value_408(value_407))
                        value_412 = _Cell(value_411)
                        _stmt_stack[-1].append(value_412)
                        value_413 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_67177____80b1222c1c(state, value_405, value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = _Cell(value_413)
                        _stmt_stack[-1].append(value_414)
                        value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_415)
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell(False)
                        _stmt_stack[-1].append(value_417)
                        value_418 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineAccessor_36332____715de1a10c(state, value_403, value_404, value_414, value_416, value_417)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_419 = local_t2p_l89_8ab40717a2_248
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell("rawConfig")
                        _stmt_stack[-1].append(value_421)
                        value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell("")
                        _stmt_stack[-1].append(value_424)
                        value_425 = local_t2p_l86_e42fdd540d_229
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        def value_427(capture0):
                            def invoke(argument1, argument2):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_428 = capture0.get()
                                value_429 = _Cell(value_428)
                                return value_427(value_429)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210), (state, capture0,))
                        value_430 = _roots.keep(value_427(value_426))
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        value_432 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_67177____80b1222c1c(state, value_424, value_431)
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = _Cell(False)
                        _stmt_stack[-1].append(value_434)
                        value_435 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineAccessor_36332____715de1a10c(state, value_420, value_421, value_423, value_433, value_434)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_436 = local_t2p_l89_8ab40717a2_248
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell("effectiveConfig")
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell("")
                        _stmt_stack[-1].append(value_439)
                        value_440 = local_t2p_l86_e42fdd540d_229
                        value_441 = _Cell(value_440)
                        _stmt_stack[-1].append(value_441)
                        def value_442(capture0):
                            def invoke(argument1, argument2):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2320_1dc565ab8e(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_443 = capture0.get()
                                value_444 = _Cell(value_443)
                                return value_442(value_444)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2320_1dc565ab8e, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2320_1dc565ab8e), (state, capture0,))
                        value_445 = _roots.keep(value_442(value_441))
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_67177____80b1222c1c(state, value_439, value_446)
                        _stmt_stack[-1].append(value_447)
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell(False)
                        _stmt_stack[-1].append(value_451)
                        value_452 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineAccessor_36332____715de1a10c(state, value_437, value_438, value_448, value_450, value_451)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_453 = local_t2p_l89_8ab40717a2_248
                        value_454 = _Cell(value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = _Cell("resolveConfig")
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell("resolveConfig")
                        _stmt_stack[-1].append(value_456)
                        value_457 = _Cell(1.0)
                        _stmt_stack[-1].append(value_457)
                        value_458 = local_t2p_l86_e42fdd540d_229
                        value_459 = _Cell(value_458)
                        _stmt_stack[-1].append(value_459)
                        def value_460(capture0):
                            def invoke(argument1, argument2):
                                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_461 = capture0.get()
                                value_462 = _Cell(value_461)
                                return value_460(value_462)
                            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932), (state, capture0,))
                        value_463 = _roots.keep(value_460(value_459))
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_456, value_457, value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = _Cell(value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_454, value_455, value_466)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_468 = local_t2p_l89_8ab40717a2_248
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = _Cell("_reload")
                        _stmt_stack[-1].append(value_470)
                        value_471 = _Cell("_reload")
                        _stmt_stack[-1].append(value_471)
                        value_472 = _Cell(0.0)
                        _stmt_stack[-1].append(value_472)
                        value_473 = local_t2p_l86_e42fdd540d_229
                        value_474 = _Cell(value_473)
                        _stmt_stack[-1].append(value_474)
                        def value_475(capture0):
                            def invoke(argument1, argument2):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_54021fb152(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_476 = capture0.get()
                                value_477 = _Cell(value_476)
                                return value_475(value_477)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_54021fb152, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_54021fb152), (state, capture0,))
                        value_478 = _roots.keep(value_475(value_474))
                        value_479 = _Cell(value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_471, value_472, value_479)
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_469, value_470, value_481)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_483 = local_t2p_l89_8ab40717a2_248
                        value_484 = _Cell(value_483)
                        _stmt_stack[-1].append(value_484)
                        value_485 = _Cell("_unload")
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell("_unload")
                        _stmt_stack[-1].append(value_486)
                        value_487 = _Cell(0.0)
                        _stmt_stack[-1].append(value_487)
                        value_488 = local_t2p_l86_e42fdd540d_229
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        def value_490(capture0):
                            def invoke(argument1, argument2):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_abe88b1e0e(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_491 = capture0.get()
                                value_492 = _Cell(value_491)
                                return value_490(value_492)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_abe88b1e0e, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_abe88b1e0e), (state, capture0,))
                        value_493 = _roots.keep(value_490(value_489))
                        value_494 = _Cell(value_493)
                        _stmt_stack[-1].append(value_494)
                        value_495 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_486, value_487, value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_484, value_485, value_496)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_498 = local_t2p_l89_8ab40717a2_248
                        value_499 = _Cell(value_498)
                        _stmt_stack[-1].append(value_499)
                        value_500 = _Cell("await")
                        _stmt_stack[-1].append(value_500)
                        value_501 = _Cell("await")
                        _stmt_stack[-1].append(value_501)
                        value_502 = _Cell(0.0)
                        _stmt_stack[-1].append(value_502)
                        value_503 = local_t2p_l86_e42fdd540d_229
                        value_504 = _Cell(value_503)
                        _stmt_stack[-1].append(value_504)
                        def value_505(capture0):
                            def invoke(argument1, argument2):
                                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_506 = capture0.get()
                                value_507 = _Cell(value_506)
                                return value_505(value_507)
                            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf), (state, capture0,))
                        value_508 = _roots.keep(value_505(value_504))
                        value_509 = _Cell(value_508)
                        _stmt_stack[-1].append(value_509)
                        value_510 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_501, value_502, value_509)
                        _stmt_stack[-1].append(value_510)
                        value_511 = _Cell(value_510)
                        _stmt_stack[-1].append(value_511)
                        value_512 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_499, value_500, value_511)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_513 = local_t2p_l89_8ab40717a2_248
                        value_514 = _Cell(value_513)
                        _stmt_stack[-1].append(value_514)
                        value_515 = _Cell("restart")
                        _stmt_stack[-1].append(value_515)
                        value_516 = _Cell("restart")
                        _stmt_stack[-1].append(value_516)
                        value_517 = _Cell(0.0)
                        _stmt_stack[-1].append(value_517)
                        value_518 = local_t2p_l86_e42fdd540d_229
                        value_519 = _Cell(value_518)
                        _stmt_stack[-1].append(value_519)
                        def value_520(capture0):
                            def invoke(argument1, argument2):
                                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_521 = capture0.get()
                                value_522 = _Cell(value_521)
                                return value_520(value_522)
                            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e), (state, capture0,))
                        value_523 = _roots.keep(value_520(value_519))
                        value_524 = _Cell(value_523)
                        _stmt_stack[-1].append(value_524)
                        value_525 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_516, value_517, value_524)
                        _stmt_stack[-1].append(value_525)
                        value_526 = _Cell(value_525)
                        _stmt_stack[-1].append(value_526)
                        value_527 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_514, value_515, value_526)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_528 = local_t2p_l89_8ab40717a2_248
                        value_529 = _Cell(value_528)
                        _stmt_stack[-1].append(value_529)
                        value_530 = _Cell("update")
                        _stmt_stack[-1].append(value_530)
                        value_531 = _Cell("update")
                        _stmt_stack[-1].append(value_531)
                        value_532 = _Cell(1.0)
                        _stmt_stack[-1].append(value_532)
                        value_533 = local_t2p_l86_e42fdd540d_229
                        value_534 = _Cell(value_533)
                        _stmt_stack[-1].append(value_534)
                        def value_535(capture0):
                            def invoke(argument1, argument2):
                                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2731_e488c43cce(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_536 = capture0.get()
                                value_537 = _Cell(value_536)
                                return value_535(value_537)
                            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2731_e488c43cce, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2731_e488c43cce), (state, capture0,))
                        value_538 = _roots.keep(value_535(value_534))
                        value_539 = _Cell(value_538)
                        _stmt_stack[-1].append(value_539)
                        value_540 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_531, value_532, value_539)
                        _stmt_stack[-1].append(value_540)
                        value_541 = _Cell(value_540)
                        _stmt_stack[-1].append(value_541)
                        value_542 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_529, value_530, value_541)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_543 = local_t2p_l86_e42fdd540d_229
                        value_544 = _Cell(value_543)
                        _stmt_stack[-1].append(value_544)
                        value_545 = local_t2p_l88_53a4f681e3_243
                        value_546 = _Cell(value_545)
                        _stmt_stack[-1].append(value_546)
                        value_547 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_544, value_546)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_548 = local_t2p_l88_53a4f681e3_243
                    value_549 = value_548
                value_550 = _Cell(value_549)
                _stmt_stack[-1].append(value_550)
                value_551 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_550)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_5935_319f175b4c = False
def fn_vendor_cordis_src_fiber_ts_t2p_ctor_5935_319f175b4c(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3, local_t2p_l199_7c77063e68_4, local_t2p_l200_41909c15b8_5) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_ctor_5935_319f175b4c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_5935_319f175b4c, unit_73e301235121, unit_ac73ed8aef22, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_5935_319f175b4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_5935_319f175b4c = True
    with state._heap.frame(state, (local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3, local_t2p_l199_7c77063e68_4, local_t2p_l200_41909c15b8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l197_205f8a75d2_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l196_c7afb23433_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_11 = local_t2p_l199_7c77063e68_4.get()
                                local_t2p_l201_6cec617665_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l201_6cec617665_11)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = local_t2p_l201_6cec617665_11
                            value_14 = value_13.tag
                            value_15 = value_14 == 0
                            value_16 = value_15
                            if not value_15:
                                value_17 = local_t2p_l201_6cec617665_11
                                value_18 = value_17.tag
                                value_19 = value_18 == 1
                                value_16 = value_19
                            if value_16:
                                value_21 = local_t2p_l195_c327a541d6_0.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell("CordisError")
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell("Code")
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l198_da5bf2b888_3.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_347442____34933a6d4f(state, value_28, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_20 = value_31
                            else:
                                value_32 = local_t2p_l201_6cec617665_11
                                value_20 = value_32
                            value_33 = _roots.keep(value_20)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _roots.keep(_Vector([value_34], 1))
                        local_t2p_l202_29620d5fd4_35 = _roots.bind(_Cell(value_35))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l202_29620d5fd4_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l200_41909c15b8_5.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsSuperConstructAt_95796__048584a056(state, value_8, value_10, value_39, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l196_c7afb23433_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("code")
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l198_da5bf2b888_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSet_43334____7ecbd33876(state, value_44, value_45, value_47)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1786_601b644697 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1786_601b644697(state, local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, local_t2p_l659_baca5b472a_4, local_t2p_l660_4f8a1c8e3f_5, local_t2p_l661_e945fede9b_6, local_t2p_l662_a458eb8ed8_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1786_601b644697"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1786_601b644697, unit_5bbac5f8a3a6
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1786_601b644697:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1786_601b644697 = True
    with state._heap.frame(state, (local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, local_t2p_l659_baca5b472a_4, local_t2p_l660_4f8a1c8e3f_5, local_t2p_l661_e945fede9b_6, local_t2p_l662_a458eb8ed8_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l655_353af15445_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l656_cd98ff9fb5_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l657_7d4f4a1a81_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l658_63d3135f75_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l662_a458eb8ed8_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l659_baca5b472a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l660_4f8a1c8e3f_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_fn_17860__43823a890d(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18088__bacf1e68a9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18088__bacf1e68a9(state, local_t2p_l718_7619bdef54_0, local_t2p_l719_923b901014_1, local_t2p_l720_5eb1284116_2, local_t2p_l721_7cc20d5e03_3, local_t2p_l722_eadf510c11_4, local_t2p_l723_b1605f31d7_5, local_t2p_l724_f6c3da6884_6, local_t2p_l725_4c74794d5e_7, local_t2p_l726_e7c44aaf9c_8, local_t2p_l727_e2574c6b2b_9, local_t2p_l728_caa1846780_10, local_t2p_l729_b24802e782_11, local_t2p_l730_a369769739_12):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18088__bacf1e68a9"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18088__bacf1e68a9, unit_5af20307eeeb, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18088__bacf1e68a9:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18088__bacf1e68a9 = True
    with state._heap.frame(state, (local_t2p_l718_7619bdef54_0, local_t2p_l719_923b901014_1, local_t2p_l720_5eb1284116_2, local_t2p_l721_7cc20d5e03_3, local_t2p_l722_eadf510c11_4, local_t2p_l723_b1605f31d7_5, local_t2p_l724_f6c3da6884_6, local_t2p_l725_4c74794d5e_7, local_t2p_l726_e7c44aaf9c_8, local_t2p_l727_e2574c6b2b_9, local_t2p_l728_caa1846780_10, local_t2p_l729_b24802e782_11, local_t2p_l730_a369769739_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l720_5eb1284116_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("epoch")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_20)
                value_22 = not (value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_25)
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l723_b1605f31d7_5.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_30)
                        if value_31:
                            value_33 = local_t2p_l724_f6c3da6884_6.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_32 = value_35
                        else:
                            value_36 = _Cell("undefined")
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_32 = value_38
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
                        value_39 = local_t2p_l720_5eb1284116_2.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l731_e461b371ea_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l731_e461b371ea_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = "epoch"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_43,))
                        local_t2p_l732_e28acc78b3_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l732_e28acc78b3_44)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_46 = False
                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_46,))
                            local_t2p_l733_6213e045f8_47 = value_47
                            _roots.scopes[-1].append(local_t2p_l733_6213e045f8_47)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l731_e461b371ea_41
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l732_e28acc78b3_44
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l733_6213e045f8_47
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(True)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_50, value_52, value_54, value_55)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = local_t2p_l733_6213e045f8_47
                        value_58 = value_57
                    value_59 = _roots.keep(value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l727_e2574c6b2b_9.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_66 = _Cell("")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(0.0)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("")
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(False)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(True)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l718_7619bdef54_0.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l719_923b901014_1.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l721_7cc20d5e03_3.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l722_eadf510c11_4.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l725_4c74794d5e_7.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l726_e7c44aaf9c_8.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        def value_83(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6, argument7, argument8, argument9):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1845_fe029aa7a0(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                            def clone():
                                value_84 = capture0.get()
                                value_85 = _Cell(value_84)
                                value_86 = capture1.get()
                                value_87 = _Cell(value_86)
                                value_88 = capture2.get()
                                value_89 = _Cell(value_88)
                                value_90 = capture3.get()
                                value_91 = _Cell(value_90)
                                value_92 = capture4.get()
                                value_93 = _Cell(value_92)
                                value_94 = capture5.get()
                                value_95 = _Cell(value_94)
                                return value_83(value_85, value_87, value_89, value_91, value_93, value_95)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1845_fe029aa7a0, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1845_fe029aa7a0), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_96 = _roots.keep(value_83(value_72, value_74, value_76, value_78, value_80, value_82))
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_66, value_67, value_68, value_69, value_70, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _roots.keep(_Vector([value_99], 1))
                        local_t2p_l734_5594816b35_100 = _roots.bind(_Cell(value_100))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l734_5594816b35_100)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("finalizeDisposal")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(True)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_63, value_65, value_104, value_105, value_106)
                _stmt_stack[-1].append(value_107)
                _roots.operands[0].append(value_107)
                return value_107
            except (_Return, _Thrown) as _stmt_error:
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
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_108)
                return value_108
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20346__2c6f313372 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_20346__2c6f313372(state, local_t2p_l981_fdcc19d9fb_0, local_t2p_l982_9f3ce3e41f_1, local_t2p_l983_a39571ced0_2, local_t2p_l984_4cbc439eff_3, local_t2p_l985_b7ab385b8e_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_20346__2c6f313372"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20346__2c6f313372, unit_5b13a77dc822, unit_5f1acd6a945c, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20346__2c6f313372:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20346__2c6f313372 = True
    with state._heap.frame(state, (local_t2p_l981_fdcc19d9fb_0, local_t2p_l982_9f3ce3e41f_1, local_t2p_l983_a39571ced0_2, local_t2p_l984_4cbc439eff_3, local_t2p_l985_b7ab385b8e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l985_b7ab385b8e_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("symbols")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("symbols")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("effect")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_347442____34933a6d4f(state, value_7, value_16)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_0bd1d6e359 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_21_0bd1d6e359(state, local_t2p_l1075_ffeb29e619_0, local_t2p_l1076_f52cbb6b74_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_21_0bd1d6e359"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_0bd1d6e359, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_0bd1d6e359:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_0bd1d6e359 = True
    with state._heap.frame(state, (local_t2p_l1075_ffeb29e619_0, local_t2p_l1076_f52cbb6b74_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("epoch")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l1077_62f6da52b6_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1077_62f6da52b6_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1076_f52cbb6b74_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("_revision")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsToNumberChecked_131928__57387e3d5c(state, value_13)
                        local_t2p_l1078_67d9741ce8_14 = value_14
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = local_t2p_l1078_67d9741ce8_14
                    value_17 = value_16 == 0.0
                    if value_17:
                        value_18 = "0"
                    else:
                        value_19 = local_t2p_l1078_67d9741ce8_14
                        value_20 = _roots.keep(_t2p_float_text(value_19, 64, "Decimal"))
                        value_18 = value_20
                    value_21 = _roots.keep(value_18)
                value_22 = value_21 + ""
                value_23 = "" + value_22
                value_24 = value_23
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_28 = _Cell("Object")
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(True)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l1079_9cc8432b89_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l1079_9cc8432b89_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l1079_9cc8432b89_30
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = "keys"
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_34,))
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_33, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l1080_1e6d6bb388_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l1080_1e6d6bb388_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l1079_9cc8432b89_30
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l1080_1e6d6bb388_37
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_40, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l1081_3a73078b19_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l1081_3a73078b19_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = local_t2p_l1081_3a73078b19_43
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l1079_9cc8432b89_30
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l1080_1e6d6bb388_37
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l1076_f52cbb6b74_1.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("inject")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _roots.keep(_Vector([value_55], 1))
                                    local_t2p_l1082_f5e6d694dc_56 = _roots.bind(_Cell(value_56))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_58 = _roots.keep(local_t2p_l1082_f5e6d694dc_56)
                                value_59 = value_58
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_46, value_48, value_50, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = value_61
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l1083_5432959034_64 = _roots.bind(_Cell(value_64))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l1083_5432959034_64.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(0.0)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_67, value_68)
                        local_t2p_l1084_e30b5e190e_69 = value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_71 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_73 = local_t2p_l1084_e30b5e190e_69
                                            value_74 = value_73 >= 0.0
                                            value_75 = value_74
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_75:
                                            break
                                        try:
                                            def value_76():
                                                nonlocal local_t2p_l1084_e30b5e190e_69
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_77 = local_t2p_l1083_5432959034_64.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _Cell(value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = local_t2p_l1084_e30b5e190e_69
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_78, value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_73e301235121.fn_t2p_rt_core_ts_jsToStringChecked_132111__743ac80b4c(state, value_82)
                                                        local_t2p_l1085_1218bcd9c5_83 = value_83
                                                    with _roots.heap.statement_context:
                                                        value_85 = _Cell("impl")
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell(False)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_85, value_86)
                                                        _stmt_stack[-1].append(value_87)
                                                        local_t2p_l1086_57a3be4a1d_87 = value_87
                                                        _roots.scopes[-1].append(local_t2p_l1086_57a3be4a1d_87)
                                                    with _roots.heap.statement_context:
                                                        value_89 = local_t2p_l1086_57a3be4a1d_87
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = local_t2p_l1076_f52cbb6b74_1.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell(value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = _Cell("_store")
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_92, value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l1085_1218bcd9c5_83
                                                        value_97 = value_96
                                                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_347442____34933a6d4f(state, value_95, value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_101)
                                                    with _roots.heap.statement_context:
                                                        value_103 = local_t2p_l1086_57a3be4a1d_87
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_106)
                                                        value_108 = not (value_107)
                                                        value_109 = value_108
                                                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_109,))
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_111)
                                                        if value_112:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_113 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6446_4f9dc630eb.get()
                                                                            _stmt_stack[-1].append(value_113)
                                                                            value_114 = _Cell(value_113)
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = _Cell("INACTIVE")
                                                                            _stmt_stack[-1].append(value_115)
                                                                            value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_114, value_115)
                                                                            _stmt_stack[-1].append(value_116)
                                                                            local_t2p_l1087_3316335c97_116 = value_116
                                                                            _roots.scopes[-1].append(local_t2p_l1087_3316335c97_116)
                                                                        with _roots.heap.statement_context:
                                                                            value_118 = local_t2p_l1077_62f6da52b6_5.get()
                                                                            _stmt_stack[-1].append(value_118)
                                                                            value_119 = _Cell(value_118)
                                                                            _stmt_stack[-1].append(value_119)
                                                                            value_120 = local_t2p_l1087_3316335c97_116
                                                                            value_121 = _Cell(value_120)
                                                                            _stmt_stack[-1].append(value_121)
                                                                            value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_119, value_121)
                                                                        value_123 = local_t2p_l1087_3316335c97_116
                                                                        value_124 = value_123
                                                                    value_125 = _roots.keep(value_124)
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_126 = local_t2p_l1077_62f6da52b6_5.get()
                                                                    _stmt_stack[-1].append(value_126)
                                                                    value_127 = _Cell(value_126)
                                                                    _stmt_stack[-1].append(value_127)
                                                                    value_128 = _Cell("epoch")
                                                                    _stmt_stack[-1].append(value_128)
                                                                    value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_127, value_128)
                                                                    _stmt_stack[-1].append(value_129)
                                                                    local_t2p_l1088_6ec90a5108_129 = value_129
                                                                    _roots.scopes[-1].append(local_t2p_l1088_6ec90a5108_129)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_131 = local_t2p_l1088_6ec90a5108_129
                                                                        value_132 = _Cell(value_131)
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = ":"
                                                                        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_133,))
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = _Cell(value_134)
                                                                        _stmt_stack[-1].append(value_135)
                                                                        value_136 = local_t2p_l1086_57a3be4a1d_87
                                                                        value_137 = _Cell(value_136)
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = _Cell("uid")
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_139, value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = _Cell(value_141)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsAdd_357416____4d7d918902(state, value_135, value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = _Cell(value_143)
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsAdd_357416____4d7d918902(state, value_132, value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                        local_t2p_l1089_a8052eb324_145 = value_145
                                                                        _roots.scopes[-1].append(local_t2p_l1089_a8052eb324_145)
                                                                    with _roots.heap.statement_context:
                                                                        value_147 = local_t2p_l1077_62f6da52b6_5.get()
                                                                        _stmt_stack[-1].append(value_147)
                                                                        value_148 = _Cell(value_147)
                                                                        _stmt_stack[-1].append(value_148)
                                                                        value_149 = local_t2p_l1089_a8052eb324_145
                                                                        value_150 = _Cell(value_149)
                                                                        _stmt_stack[-1].append(value_150)
                                                                        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_148, value_150)
                                                                    value_152 = local_t2p_l1089_a8052eb324_145
                                                                    value_153 = value_152
                                                                value_154 = _roots.keep(value_153)
                                                            value_155 = _roots.keep(value_154)
                                            value_76()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_156():
                                                nonlocal local_t2p_l1084_e30b5e190e_69
                                                _stmt_stack.append([])
                                                try:
                                                    value_157 = local_t2p_l1083_5432959034_64.get()
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = _Cell(value_157)
                                                    _stmt_stack[-1].append(value_158)
                                                    value_159 = local_t2p_l1084_e30b5e190e_69
                                                    value_160 = value_159 + 1.0
                                                    value_161 = _Cell(value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_158, value_161)
                                                    local_t2p_l1084_e30b5e190e_69 = value_162
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_156()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_72:
                                if value_72.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1090_04032e6ced_162 = _roots.bind(_Cell(value_72.value))
                                        with _roots.heap.statement_context:
                                            value_164 = None
                                            try:
                                                try:
                                                    def value_166():
                                                        nonlocal local_t2p_l1084_e30b5e190e_69
                                                        with _roots.heap.statement_context:
                                                            value_167 = local_t2p_l1083_5432959034_64.get()
                                                            _stmt_stack[-1].append(value_167)
                                                            value_168 = _Cell(value_167)
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_168)
                                                    value_166()
                                                except _Thrown as value_165:
                                                    if value_165.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1091_b2f5ec971b_169 = _roots.bind(_Cell(value_165.value))
                                                    else:
                                                        raise
                                            except BaseException as value_165:
                                                value_164 = value_165
                                            if not isinstance(value_164, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_164):
                                                        pass
                                                except BaseException as value_165:
                                                    value_164 = value_165
                                            if value_164 is not None:
                                                raise value_164
                                        _stmt_stack.append([])
                                        try:
                                            value_171 = local_t2p_l1090_04032e6ced_162.get()
                                            _stmt_stack[-1].append(value_171)
                                            raise _Thrown("_exception_1aae260824799b", value_171, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_72:
                            value_71 = value_72
                        if not isinstance(value_71, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_71):
                                    _stmt_stack.append([])
                                    try:
                                        value_172 = local_t2p_l1083_5432959034_64.get()
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_173)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_72:
                                value_71 = value_72
                        if value_71 is not None:
                            raise value_71
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_175 = local_t2p_l1076_f52cbb6b74_1.get()
                        local_t2p_l1092_b1d9b8ff39_175 = value_175
                        _roots.scopes[-1].append(local_t2p_l1092_b1d9b8ff39_175)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_177 = local_t2p_l1092_b1d9b8ff39_175
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = "_setEpoch"
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_179,))
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_178, value_181)
                        _stmt_stack[-1].append(value_182)
                        local_t2p_l1093_c475a4fb51_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l1093_c475a4fb51_182)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_184 = local_t2p_l1092_b1d9b8ff39_175
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l1093_c475a4fb51_182
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_185, value_187)
                        _stmt_stack[-1].append(value_188)
                        local_t2p_l1094_94c0690383_188 = value_188
                        _roots.scopes[-1].append(local_t2p_l1094_94c0690383_188)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_190 = local_t2p_l1094_94c0690383_188
                    value_191 = _Cell(value_190)
                    _stmt_stack[-1].append(value_191)
                    value_192 = local_t2p_l1092_b1d9b8ff39_175
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = local_t2p_l1093_c475a4fb51_182
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_196 = local_t2p_l1077_62f6da52b6_5.get()
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _roots.keep(_Vector([value_199], 1))
                            local_t2p_l1095_baf5403672_200 = _roots.bind(_Cell(value_200))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_202 = _roots.keep(local_t2p_l1095_baf5403672_200)
                        value_203 = value_202
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_191, value_193, value_195, value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = value_205
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_207)
                raise _Return(value_207)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073(state, local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1, local_t2p_l1142_1894439895_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073, unit_7d0fb497d195, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2199_c656e12073 = True
    with state._heap.frame(state, (local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1, local_t2p_l1142_1894439895_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1140_d1dba124eb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1141_7fa8b14fcb_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1142_1894439895_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_method_21_f8c0778870(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819(state, local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2262_1b04c1b819 = True
    with state._heap.frame(state, (local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1145_410750a4d8_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1146_cfff42b6f7_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_method_22_c596b3c2c2(state, value_5, value_7)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_ab73eb7c742f, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a3adb2ea83 = True
    with state._heap.frame(state, (local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1238_cfe46f1cdd_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("ctx")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("logger")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1239_e2d518f83b_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1239_e2d518f83b_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1239_e2d518f83b_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "error"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1240_56958605a0_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1240_56958605a0_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1239_e2d518f83b_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1240_56958605a0_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1241_07ee27cf61_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1241_07ee27cf61_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l1241_07ee27cf61_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1239_e2d518f83b_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1240_56958605a0_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l1238_cfe46f1cdd_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("reason_24338")
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_33, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_36], 1))
                            local_t2p_l1242_d079ed5c2a_37 = _roots.bind(_Cell(value_37))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l1242_d079ed5c2a_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_27, value_29, value_31, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l1238_cfe46f1cdd_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l1237_51684aa8a9_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_239_db9d30cc67(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        return value_48(value_50)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_239_db9d30cc67, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_239_db9d30cc67), (state, capture0,))
                value_51 = _roots.keep(value_48(value_47))
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_52)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_b7559de605 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_b7559de605(state, local_t2p_l1546_4e29da307b_0, local_t2p_l1547_fc82b9e6d7_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_b7559de605"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_b7559de605, unit_4d00454b338b, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_b7559de605:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_b7559de605 = True
    with state._heap.frame(state, (local_t2p_l1546_4e29da307b_0, local_t2p_l1547_fc82b9e6d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1547_fc82b9e6d7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("Promise")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(1.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l1546_4e29da307b_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1547_fc82b9e6d7_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2521_0b0097a2eb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture1.get()
                                value_24 = _storage._copy_1aae260824799b(value_23, True)
                                value_25 = _Cell(value_24)
                                return value_20(value_22, value_25)
                            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2521_0b0097a2eb, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2521_0b0097a2eb), (state, capture0, capture1,))
                        value_26 = _roots.keep(value_20(value_15, value_19))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_9, value_10, value_11, value_12, value_13, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_29], 1))
                        local_t2p_l1548_6a253081ef_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l1548_6a253081ef_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_8, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l1547_fc82b9e6d7_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1546_4e29da307b_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                def value_42(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_248_5ea74b818a(state, capture0, _Cell(argument1))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _Cell(value_43)
                        return value_42(value_44)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_248_5ea74b818a, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_248_5ea74b818a), (state, capture0,))
                value_45 = _roots.keep(value_42(value_41))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0(state, local_t2p_l1619_815cffc3c1_0, local_t2p_l1620_77574b5ffb_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0 = True
    with state._heap.frame(state, (local_t2p_l1619_815cffc3c1_0, local_t2p_l1620_77574b5ffb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1620_77574b5ffb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("fiber_26761")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1620_77574b5ffb_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1620_77574b5ffb_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1619_815cffc3c1_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9128___43ddff8341 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_9128___43ddff8341(state, local_t2p_l1758_fe53652931_0, local_t2p_l1759_d77ab98d2b_1, local_t2p_l1760_a56754c5c5_2, local_t2p_l1761_226bbb179e_3, local_t2p_l1762_7b5c061821_4, local_t2p_l1763_196a0fa073_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_9128___43ddff8341"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9128___43ddff8341, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9128___43ddff8341:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9128___43ddff8341 = True
    with state._heap.frame(state, (local_t2p_l1758_fe53652931_0, local_t2p_l1759_d77ab98d2b_1, local_t2p_l1760_a56754c5c5_2, local_t2p_l1761_226bbb179e_3, local_t2p_l1762_7b5c061821_4, local_t2p_l1763_196a0fa073_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("config")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1764_761977bbe0_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1764_761977bbe0_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1764_761977bbe0_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l1763_196a0fa073_5.get()
                        local_t2p_l1765_66a86edfd2_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1765_66a86edfd2_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1765_66a86edfd2_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "resolveConfig"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1766_b803a03842_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1766_b803a03842_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1765_66a86edfd2_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1766_b803a03842_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l1767_da81caf929_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l1767_da81caf929_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l1767_da81caf929_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1765_66a86edfd2_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1766_b803a03842_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l1763_196a0fa073_5.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("config")
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_38], 1))
                            local_t2p_l1768_42c9df9c34_39 = _roots.bind(_Cell(value_39))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l1768_42c9df9c34_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_29, value_31, value_33, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_48 = local_t2p_l1763_196a0fa073_5.get()
                        local_t2p_l1769_49d1eccc2f_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l1769_49d1eccc2f_48)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_50 = "_effectiveConfig"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_50,))
                        local_t2p_l1770_1bbe12fe52_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l1770_1bbe12fe52_51)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l1764_761977bbe0_9
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                            _stmt_stack[-1].append(value_55)
                            local_t2p_l1771_dbf24c329b_55 = value_55
                            _roots.scopes[-1].append(local_t2p_l1771_dbf24c329b_55)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l1769_49d1eccc2f_48
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l1770_1bbe12fe52_51
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l1771_dbf24c329b_55
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_58, value_60, value_62, value_63)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = local_t2p_l1771_dbf24c329b_55
                        value_66 = value_65
                    value_67 = _roots.keep(value_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("isConstructor")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("isConstructor")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_69, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l1759_d77ab98d2b_1.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("callback")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _roots.keep(_Vector([value_80], 1))
                        local_t2p_l1772_72bdba7adb_81 = _roots.bind(_Cell(value_81))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = _roots.keep(local_t2p_l1772_72bdba7adb_81)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("isConstructor")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_73, value_75, value_85, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_89)
                if value_90:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_91 = _Cell("instance")
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(False)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_91, value_92)
                            _stmt_stack[-1].append(value_93)
                            local_t2p_l1773_d2f56b3abe_93 = _roots.bind(_Cell(value_93))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l1773_d2f56b3abe_93.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l1759_d77ab98d2b_1.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell("callback")
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_98, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l1763_196a0fa073_5.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_103, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l1764_761977bbe0_9
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _roots.keep(_Vector([value_106, value_110], 2))
                                    local_t2p_l1774_3bfeff7585_111 = _roots.bind(_Cell(value_111))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_113 = _roots.keep(local_t2p_l1774_3bfeff7585_111)
                                value_114 = value_113
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_101, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_117)
                        except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_119():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_120 = local_t2p_l1773_d2f56b3abe_93.get()
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        local_t2p_l1775_97ccce7152_122 = value_122
                                                        _roots.scopes[-1].append(local_t2p_l1775_97ccce7152_122)
                                                    value_124 = local_t2p_l1775_97ccce7152_122
                                                    value_125 = value_124.tag
                                                    value_126 = value_125 == 0
                                                    value_127 = value_126
                                                    if not value_126:
                                                        value_128 = local_t2p_l1775_97ccce7152_122
                                                        value_129 = value_128.tag
                                                        value_130 = value_129 == 1
                                                        value_127 = value_130
                                                    if value_127:
                                                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_132)
                                                        value_131 = value_132
                                                    else:
                                                        value_133 = local_t2p_l1775_97ccce7152_122
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell(value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_136, value_137, value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = _Cell("initHooks")
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_140, value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_347442____34933a6d4f(state, value_134, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_131 = value_144
                                                    value_145 = _roots.keep(value_131)
                                                return value_145
                                            value_146 = _roots.keep(value_119())
                                            local_t2p_l1776_f2ca7f733e_146 = value_146
                                            _roots.scopes[-1].append(local_t2p_l1776_f2ca7f733e_146)
                                        value_148 = local_t2p_l1776_f2ca7f733e_146
                                        value_149 = value_148.tag
                                        value_150 = value_149 == 0
                                        value_151 = value_150
                                        if not value_150:
                                            value_152 = local_t2p_l1776_f2ca7f733e_146
                                            value_153 = value_152.tag
                                            value_154 = value_153 == 1
                                            value_151 = value_154
                                        if value_151:
                                            def value_156():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_157 = _Vector([], 0)
                                                        local_t2p_l1777_47f7a2cd25_157 = _roots.bind(_Cell(value_157))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_159 = _roots.keep(local_t2p_l1777_47f7a2cd25_157)
                                                    value_160 = value_159
                                                return value_160
                                            value_161 = _roots.keep(value_156())
                                            value_162 = _Cell(value_161)
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_155 = value_163
                                        else:
                                            value_164 = local_t2p_l1776_f2ca7f733e_146
                                            value_155 = value_164
                                        value_165 = _roots.keep(value_155)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_166)
                                    _stmt_stack[-1].append(value_167)
                                    local_t2p_l1778_85a84d4ab1_167 = _roots.bind(_Cell(value_167))
                                _stmt_stack.append([])
                                try:
                                    value_169 = local_t2p_l1778_85a84d4ab1_167.get()
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_170, value_171)
                                    local_t2p_l1779_f7c40e9cf6_172 = value_172
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_174 = None
                                    try:
                                        try:
                                            def value_176():
                                                nonlocal local_t2p_l1779_f7c40e9cf6_172
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_177 = local_t2p_l1779_f7c40e9cf6_172
                                                            value_178 = value_177 >= 0.0
                                                            value_179 = value_178
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_179:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_180 = local_t2p_l1778_85a84d4ab1_167.get()
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = _Cell(value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    value_182 = local_t2p_l1779_f7c40e9cf6_172
                                                                    value_183 = _Cell(value_182)
                                                                    _stmt_stack[-1].append(value_183)
                                                                    value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_181, value_183)
                                                                    _stmt_stack[-1].append(value_184)
                                                                    local_t2p_l1780_ea4bdc3f08_184 = value_184
                                                                    _roots.scopes[-1].append(local_t2p_l1780_ea4bdc3f08_184)
                                                                with _roots.heap.statement_context:
                                                                    value_186 = local_t2p_l1780_ea4bdc3f08_184
                                                                    value_187 = _Cell(value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = _Cell(value_188)
                                                                    _stmt_stack[-1].append(value_189)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_190 = _Vector([], 0)
                                                                            local_t2p_l1781_1b4cc8ff69_190 = _roots.bind(_Cell(value_190))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_192 = _roots.keep(local_t2p_l1781_1b4cc8ff69_190)
                                                                        value_193 = value_192
                                                                    value_194 = _Cell(value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = _Cell("hook")
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_187, value_189, value_194, value_195, value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_198 = local_t2p_l1778_85a84d4ab1_167.get()
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = _Cell(value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = local_t2p_l1779_f7c40e9cf6_172
                                                                value_201 = value_200 + 1.0
                                                                value_202 = _Cell(value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                                value_203 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_199, value_202)
                                                                local_t2p_l1779_f7c40e9cf6_172 = value_203
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_176()
                                        except _Thrown as value_175:
                                            if value_175.type_key == "_exception_1aae260824799b":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1782_c3dc9bbc4e_203 = _roots.bind(_Cell(value_175.value))
                                                    with _roots.heap.statement_context:
                                                        value_205 = None
                                                        try:
                                                            try:
                                                                def value_207():
                                                                    nonlocal local_t2p_l1779_f7c40e9cf6_172
                                                                    with _roots.heap.statement_context:
                                                                        value_208 = local_t2p_l1778_85a84d4ab1_167.get()
                                                                        _stmt_stack[-1].append(value_208)
                                                                        value_209 = _Cell(value_208)
                                                                        _stmt_stack[-1].append(value_209)
                                                                        value_210 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_209)
                                                                value_207()
                                                            except _Thrown as value_206:
                                                                if value_206.type_key == "_exception_1aae260824799b":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1783_c846255eaf_210 = _roots.bind(_Cell(value_206.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_206:
                                                            value_205 = value_206
                                                        if not isinstance(value_205, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_205):
                                                                    pass
                                                            except BaseException as value_206:
                                                                value_205 = value_206
                                                        if value_205 is not None:
                                                            raise value_205
                                                    with _roots.heap.statement_context:
                                                        value_212 = local_t2p_l1782_c3dc9bbc4e_203.get()
                                                        _stmt_stack[-1].append(value_212)
                                                        raise _Thrown("_exception_1aae260824799b", value_212, True)
                                            else:
                                                raise
                                    except BaseException as value_175:
                                        value_174 = value_175
                                    if not isinstance(value_174, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_174):
                                                def value_213():
                                                    nonlocal local_t2p_l1779_f7c40e9cf6_172
                                                    with _roots.heap.statement_context:
                                                        value_214 = local_t2p_l1778_85a84d4ab1_167.get()
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_215)
                                                value_213()
                                        except BaseException as value_175:
                                            value_174 = value_175
                                    if value_174 is not None:
                                        raise value_174
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_217 = local_t2p_l1773_d2f56b3abe_93.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                                    _stmt_stack[-1].append(value_219)
                                    local_t2p_l1784_efa9f9f464_219 = value_219
                                    _roots.scopes[-1].append(local_t2p_l1784_efa9f9f464_219)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_221 = local_t2p_l1784_efa9f9f464_219
                                value_222 = value_221.tag
                                value_223 = value_222 == 0
                                value_224 = value_223
                                if not value_223:
                                    value_225 = local_t2p_l1784_efa9f9f464_219
                                    value_226 = value_225.tag
                                    value_227 = value_226 == 1
                                    value_224 = value_227
                                if value_224:
                                    value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_229)
                                    value_228 = value_229
                                else:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_230 = local_t2p_l1784_efa9f9f464_219
                                            local_t2p_l1785_f7aec42a27_230 = value_230
                                            _roots.scopes[-1].append(local_t2p_l1785_f7aec42a27_230)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_232 = local_t2p_l1785_f7aec42a27_230
                                            value_233 = _Cell(value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = _Cell(value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_235, value_236, value_237)
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = _Cell("init")
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_239, value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = _Cell(value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_233, value_242)
                                            _stmt_stack[-1].append(value_243)
                                            local_t2p_l1786_18075c2c29_243 = value_243
                                            _roots.scopes[-1].append(local_t2p_l1786_18075c2c29_243)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_245 = local_t2p_l1785_f7aec42a27_230
                                            value_246 = _Cell(value_245)
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = local_t2p_l1786_18075c2c29_243
                                            value_248 = _Cell(value_247)
                                            _stmt_stack[-1].append(value_248)
                                            value_249 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_246, value_248)
                                            _stmt_stack[-1].append(value_249)
                                            local_t2p_l1787_4c4167fdca_249 = value_249
                                            _roots.scopes[-1].append(local_t2p_l1787_4c4167fdca_249)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_251 = local_t2p_l1787_4c4167fdca_249
                                        value_252 = value_251.tag
                                        value_253 = value_252 == 0
                                        value_254 = value_253
                                        if not value_253:
                                            value_255 = local_t2p_l1787_4c4167fdca_249
                                            value_256 = value_255.tag
                                            value_257 = value_256 == 1
                                            value_254 = value_257
                                        if value_254:
                                            value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                            _stmt_stack[-1].append(value_259)
                                            value_258 = value_259
                                        else:
                                            value_260 = local_t2p_l1787_4c4167fdca_249
                                            value_261 = _Cell(value_260)
                                            _stmt_stack[-1].append(value_261)
                                            value_262 = local_t2p_l1785_f7aec42a27_230
                                            value_263 = _Cell(value_262)
                                            _stmt_stack[-1].append(value_263)
                                            value_264 = local_t2p_l1786_18075c2c29_243
                                            value_265 = _Cell(value_264)
                                            _stmt_stack[-1].append(value_265)
                                            def value_266():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_267 = _Vector([], 0)
                                                        local_t2p_l1788_4e6c2848ab_267 = _roots.bind(_Cell(value_267))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_269 = _roots.keep(local_t2p_l1788_4e6c2848ab_267)
                                                    value_270 = value_269
                                                return value_270
                                            value_271 = _roots.keep(value_266())
                                            value_272 = _Cell(value_271)
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_261, value_263, value_265, value_272)
                                            _stmt_stack[-1].append(value_273)
                                            value_258 = value_273
                                        value_274 = _roots.keep(value_258)
                                    value_228 = value_274
                                value_275 = _roots.keep(value_228)
                            raise _Return(value_275)
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_276 = local_t2p_l1759_d77ab98d2b_1.get()
                                local_t2p_l1789_cf36b144ac_276 = value_276
                                _roots.scopes[-1].append(local_t2p_l1789_cf36b144ac_276)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_278 = local_t2p_l1789_cf36b144ac_276
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = "callback"
                                value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_280,))
                                _stmt_stack[-1].append(value_281)
                                value_282 = _Cell(value_281)
                                _stmt_stack[-1].append(value_282)
                                value_283 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_279, value_282)
                                _stmt_stack[-1].append(value_283)
                                local_t2p_l1790_450274f35e_283 = value_283
                                _roots.scopes[-1].append(local_t2p_l1790_450274f35e_283)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_285 = local_t2p_l1789_cf36b144ac_276
                                value_286 = _Cell(value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = local_t2p_l1790_450274f35e_283
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_286, value_288)
                                _stmt_stack[-1].append(value_289)
                                local_t2p_l1791_50f7ecbecc_289 = value_289
                                _roots.scopes[-1].append(local_t2p_l1791_50f7ecbecc_289)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_291 = local_t2p_l1791_50f7ecbecc_289
                            value_292 = _Cell(value_291)
                            _stmt_stack[-1].append(value_292)
                            value_293 = local_t2p_l1789_cf36b144ac_276
                            value_294 = _Cell(value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = local_t2p_l1790_450274f35e_283
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_297 = local_t2p_l1763_196a0fa073_5.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_298, value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = local_t2p_l1764_761977bbe0_9
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _roots.keep(_Vector([value_301, value_305], 2))
                                    local_t2p_l1792_aca0c38372_306 = _roots.bind(_Cell(value_306))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_308 = _roots.keep(local_t2p_l1792_aca0c38372_306)
                                value_309 = value_308
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_292, value_294, value_296, value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = value_311
                        raise _Return(value_312)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_313)
                raise _Return(value_313)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553(state, local_t2p_l1837_6226aaa3da_0, local_t2p_l1838_93c4bf17fb_1, local_t2p_l1839_d5e07013e0_2, local_t2p_l1840_519ddbc968_3, local_t2p_l1841_37671b7c6f_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553, unit_514c3ba0a3be, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553 = True
    with state._heap.frame(state, (local_t2p_l1837_6226aaa3da_0, local_t2p_l1838_93c4bf17fb_1, local_t2p_l1839_d5e07013e0_2, local_t2p_l1840_519ddbc968_3, local_t2p_l1841_37671b7c6f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1841_37671b7c6f_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1837_6226aaa3da_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1838_93c4bf17fb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1839_d5e07013e0_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1840_519ddbc968_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_980_a10654b45f(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_1aae260824799b(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_1aae260824799b(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture3.get()
                        value_26 = _Cell(value_25)
                        return value_16(value_19, value_22, value_24, value_26)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_980_a10654b45f, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_980_a10654b45f), (state, capture0, capture1, capture2, capture3,))
                value_27 = _roots.keep(value_16(value_9, value_11, value_13, value_15))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_b4192cd19a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_b4192cd19a(state, local_t2p_l1889_15e4a43fb1_0, local_t2p_l1890_ed09ee3299_1, local_t2p_l1891_a5f4bf42ff_2, local_t2p_l1892_7e834fefd5_3, local_t2p_l1893_8b144a1ce0_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_b4192cd19a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_b4192cd19a, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_b4192cd19a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_b4192cd19a = True
    with state._heap.frame(state, (local_t2p_l1889_15e4a43fb1_0, local_t2p_l1890_ed09ee3299_1, local_t2p_l1891_a5f4bf42ff_2, local_t2p_l1892_7e834fefd5_3, local_t2p_l1893_8b144a1ce0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1893_8b144a1ce0_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1894_2c10ac8920_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1894_2c10ac8920_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1894_2c10ac8920_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "_setEpoch"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1895_7046e2934f_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1895_7046e2934f_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1894_2c10ac8920_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1895_7046e2934f_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1896_d8e19aa529_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1896_d8e19aa529_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1896_d8e19aa529_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1894_2c10ac8920_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1895_7046e2934f_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6446_4f9dc630eb.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("INACTIVE")
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_30, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _roots.keep(_Vector([value_33], 1))
                            local_t2p_l1897_b3d2fb176d_34 = _roots.bind(_Cell(value_34))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l1897_b3d2fb176d_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_24, value_26, value_28, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1893_8b144a1ce0_4.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l1889_15e4a43fb1_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l1890_ed09ee3299_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1891_a5f4bf42ff_2.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1892_7e834fefd5_3.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _storage._copy_1aae260824799b(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture1.get()
                        value_56 = _storage._copy_1aae260824799b(value_55, True)
                        value_57 = _Cell(value_56)
                        value_58 = capture2.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture3.get()
                        value_61 = _Cell(value_60)
                        return value_51(value_54, value_57, value_59, value_61)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359), (state, capture0, capture1, capture2, capture3,))
                value_62 = _roots.keep(value_51(value_44, value_46, value_48, value_50))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_63)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded(state, local_t2p_l1989_b097d7e915_0, local_t2p_l1990_3d7817d003_1, local_t2p_l1991_c8a5228dd7_2, local_t2p_l1992_067d0656f1_3, local_t2p_l1993_5c4acc44af_4, local_t2p_l1994_71b75ba5a0_5, local_t2p_l1995_68253e7ea1_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded, unit_5af20307eeeb
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded = True
    with state._heap.frame(state, (local_t2p_l1989_b097d7e915_0, local_t2p_l1990_3d7817d003_1, local_t2p_l1991_c8a5228dd7_2, local_t2p_l1992_067d0656f1_3, local_t2p_l1993_5c4acc44af_4, local_t2p_l1994_71b75ba5a0_5, local_t2p_l1995_68253e7ea1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1989_b097d7e915_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1990_3d7817d003_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1991_c8a5228dd7_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1995_68253e7ea1_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1992_067d0656f1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1993_5c4acc44af_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_fn_9732___b02bde110a(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12481__04c313dbd7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_12481__04c313dbd7(state, local_t2p_l2021_6c11494aa6_0, local_t2p_l2022_abd7266ad3_1, local_t2p_l2023_216a383f8e_2, local_t2p_l2024_1b5c157ef9_3, local_t2p_l2025_8c86e5e9eb_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_12481__04c313dbd7"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12481__04c313dbd7, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12481__04c313dbd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_12481__04c313dbd7 = True
    with state._heap.frame(state, (local_t2p_l2021_6c11494aa6_0, local_t2p_l2022_abd7266ad3_1, local_t2p_l2023_216a383f8e_2, local_t2p_l2024_1b5c157ef9_3, local_t2p_l2025_8c86e5e9eb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2022_abd7266ad3_1.get()
                        local_t2p_l2026_c3ce8ca4e1_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2026_c3ce8ca4e1_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2026_c3ce8ca4e1_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "restart"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2027_7b6740b37e_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2027_7b6740b37e_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2026_c3ce8ca4e1_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2027_7b6740b37e_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2028_c3e23506d4_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2028_c3e23506d4_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2028_c3e23506d4_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2026_c3ce8ca4e1_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2027_7b6740b37e_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l2029_00806345f5_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l2029_00806345f5_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005 = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005, unit_11ed6c08da3e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cordis_src_fiber_ts:2770")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("resolveConfig")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_vendor_cordis_src_fiber_ts_INACTIVE_6446_a7795923e2 = False
def fn_vendor_cordis_src_fiber_ts_INACTIVE_6446_a7795923e2(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_INACTIVE_6446_a7795923e2"
    global _linked_fn_vendor_cordis_src_fiber_ts_INACTIVE_6446_a7795923e2, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_INACTIVE_6446_a7795923e2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_INACTIVE_6446_a7795923e2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("INACTIVE")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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
