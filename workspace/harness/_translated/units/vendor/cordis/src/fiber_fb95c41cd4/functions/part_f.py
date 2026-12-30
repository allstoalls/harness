# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b, unit_065c0f55de4e, unit_11ed6c08da3e, unit_232313f05355, unit_3d0c4d3b503e, unit_46d50e75275d, unit_4d00454b338b, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_5af20307eeeb, unit_5bbac5f8a3a6, unit_60fbd6d9aa40, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a0a667bbea49, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac73ed8aef22, unit_adc6ddd27694, unit_c5fed1039dd5, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_eb829ee37b31, unit_f12dc68dab1e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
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
                        local_t2p_l86_e42fdd540d_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l86_e42fdd540d_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "for"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l87_b8501ed3b0_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l86_e42fdd540d_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l87_b8501ed3b0_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l88_53a4f681e3_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l88_53a4f681e3_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l86_e42fdd540d_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l87_b8501ed3b0_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = "ValidationError"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                            value_28 = _Cell(value_27)
                            value_29 = _Vector([value_28], 1)
                            local_t2p_l89_8ab40717a2_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l89_8ab40717a2_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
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
                        local_t2p_l90_7eadb0def4_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l91_73f9084c56_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l91_73f9084c56_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                        value_49 = local_t2p_l90_7eadb0def4_42
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l91_73f9084c56_46
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        def value_53(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_54 = capture0.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture1.get()
                                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                                value_58 = _Cell(value_57)
                                return value_53(value_55, value_58)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8), (state, capture0, capture1,))
                        value_59 = _roots.keep(value_53(value_50, value_52))
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l91_73f9084c56_46
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, value_48, value_60, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l92_887e886a3b_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l92_887e886a3b_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l92_887e886a3b_63
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("prototype")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l93_bae8f70828_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l92_887e886a3b_63
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("is")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("is")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(1.0)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l90_7eadb0def4_42
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l91_73f9084c56_46
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        def value_79(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_80 = capture0.get()
                                value_81 = _Cell(value_80)
                                value_82 = capture1.get()
                                value_83 = _storage._copy_e18b50ad06c684(value_82, True)
                                value_84 = _Cell(value_83)
                                return value_79(value_81, value_84)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732), (state, capture0, capture1,))
                        value_85 = _roots.keep(value_79(value_76, value_78))
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_73, value_74, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_71, value_72, value_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l92_887e886a3b_63
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("normalizePath")
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("normalizePath")
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(0.0)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l90_7eadb0def4_42
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l91_73f9084c56_46
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                value_102 = capture1.get()
                                value_103 = _storage._copy_e18b50ad06c684(value_102, True)
                                value_104 = _Cell(value_103)
                                return value_99(value_101, value_104)
                            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654), (state, capture0, capture1,))
                        value_105 = _roots.keep(value_99(value_96, value_98))
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_93, value_94, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_91, value_92, value_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l92_887e886a3b_63
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("formatPath")
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell("formatPath")
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(1.0)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l90_7eadb0def4_42
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = local_t2p_l91_73f9084c56_46
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        def value_119(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_120 = capture0.get()
                                value_121 = _Cell(value_120)
                                value_122 = capture1.get()
                                value_123 = _storage._copy_e18b50ad06c684(value_122, True)
                                value_124 = _Cell(value_123)
                                return value_119(value_121, value_124)
                            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403), (state, capture0, capture1,))
                        value_125 = _roots.keep(value_119(value_116, value_118))
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_113, value_114, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_111, value_112, value_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l90_7eadb0def4_42
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l92_887e886a3b_63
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
                    value_135 = local_t2p_l92_887e886a3b_63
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
                local_t2p_l94_457d2acd90_139 = value_139
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = state.global_vendor_cordis_src_fiber_ts_effectInertia_15fe4518b4.get()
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
                        local_t2p_l95_83189293b8_147 = _roots.bind(_Cell(value_147))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_149 = _roots.keep(local_t2p_l95_83189293b8_147)
                    value_150 = value_149
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_146, value_151)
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
                value_155 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_157 = _Cell("FiberError")
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(False)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_157, value_158)
                        _stmt_stack[-1].append(value_159)
                        local_t2p_l96_15cb31a92e_159 = value_159
                        _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l97_710aa6b62f_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_165 = _Cell("FiberError")
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l96_15cb31a92e_159
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = local_t2p_l97_710aa6b62f_163
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        def value_170(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_171 = capture0.get()
                                value_172 = _Cell(value_171)
                                value_173 = capture1.get()
                                value_174 = _storage._copy_e18b50ad06c684(value_173, True)
                                value_175 = _Cell(value_174)
                                return value_170(value_172, value_175)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534), (state, capture0, capture1,))
                        value_176 = _roots.keep(value_170(value_167, value_169))
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l97_710aa6b62f_163
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, value_165, value_177, value_179)
                        _stmt_stack[-1].append(value_180)
                        local_t2p_l98_fb80d8a83a_180 = value_180
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_180)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l98_fb80d8a83a_180
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("prototype")
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_183, value_184)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l99_92f082e013_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_185)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_187 = local_t2p_l96_15cb31a92e_159
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = local_t2p_l98_fb80d8a83a_180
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_192 = local_t2p_l98_fb80d8a83a_180
                                local_t2p_l100_b145b592de_192 = value_192
                                _roots.scopes[-1].append(local_t2p_l100_b145b592de_192)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_194 = local_t2p_l98_fb80d8a83a_180
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell("is")
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell("vendor_cordis_src_fiber_ts:5964")
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell("defineError")
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(2.0)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell("")
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(True)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(True)
                                _stmt_stack[-1].append(value_202)
                                def value_203():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_203()
                                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d), (state, ))
                                value_204 = _roots.keep(value_203())
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_197, value_198, value_199, value_200, value_201, value_202, value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_208)
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_210 = local_t2p_l100_b145b592de_192
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _Cell("prototype")
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_211, value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = _Cell(value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = "FiberError"
                                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _Cell(value_216)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = _roots.keep(_Vector([value_214, value_217], 2))
                                        local_t2p_l101_11840e347f_218 = _roots.bind(_Cell(value_218))
                                    value_220 = _roots.keep(local_t2p_l101_11840e347f_218)
                                    value_221 = value_220
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = _Cell("defineError")
                                _stmt_stack[-1].append(value_223)
                                value_224 = _Cell(True)
                                _stmt_stack[-1].append(value_224)
                                value_225 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_207, value_209, value_222, value_223, value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_195, value_196, value_226)
                            except (_Return, _Thrown) as _stmt_error:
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
                    value_228 = local_t2p_l98_fb80d8a83a_180
                    value_229 = value_228
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_230)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_232 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell("FiberError")
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_233, value_234)
                        _stmt_stack[-1].append(value_235)
                        local_t2p_l102_cfdbf1cea5_235 = value_235
                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_235)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_237 = local_t2p_l102_cfdbf1cea5_235
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell("messages")
                        _stmt_stack[-1].append(value_239)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_240 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_240)
                                local_t2p_l103_c6600a5705_240 = value_240
                                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_240)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_242 = local_t2p_l103_c6600a5705_240
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell("NOT_LIVE")
                                _stmt_stack[-1].append(value_244)
                                value_245 = "fiber is not live"
                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_243, value_244, value_247)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_249 = local_t2p_l103_c6600a5705_240
                                value_250 = _Cell(value_249)
                                _stmt_stack[-1].append(value_250)
                                value_251 = _Cell("DISPOSED")
                                _stmt_stack[-1].append(value_251)
                                value_252 = "fiber has been disposed"
                                value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_250, value_251, value_254)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_256 = local_t2p_l103_c6600a5705_240
                            value_257 = value_256
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_238, value_239, value_258)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_260 = None
                local_t2p_l104_7e36effbcb_260 = value_260
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_262 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb.get()
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = "__INACTIVE__"
                value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_263, value_266)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_268 = state.global_vendor_cordis_src_fiber_ts_Fiber_7216____ba61acbb0e.get()
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_270 = _Cell("Fiber")
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(False)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_270, value_271)
                        _stmt_stack[-1].append(value_272)
                        local_t2p_l105_94afa48e74_272 = value_272
                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_272)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l106_ce297db04e_274 = value_274
                        _roots.scopes[-1].append(local_t2p_l106_ce297db04e_274)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_276 = _Cell("Fiber")
                        _stmt_stack[-1].append(value_276)
                        value_277 = local_t2p_l105_94afa48e74_272
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        def value_279(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_280 = capture0.get()
                                value_281 = _Cell(value_280)
                                return value_279(value_281)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8), (state, capture0,))
                        value_282 = _roots.keep(value_279(value_278))
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = local_t2p_l106_ce297db04e_274
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_276, value_283, value_285)
                        _stmt_stack[-1].append(value_286)
                        local_t2p_l107_4e12ac27c8_286 = value_286
                        _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_286)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_288 = local_t2p_l107_4e12ac27c8_286
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("prototype")
                        _stmt_stack[-1].append(value_290)
                        value_291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_289, value_290)
                        _stmt_stack[-1].append(value_291)
                        local_t2p_l108_d9cd7b3475_291 = value_291
                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_291)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_293 = local_t2p_l108_d9cd7b3475_291
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell("name")
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell("")
                        _stmt_stack[-1].append(value_296)
                        value_297 = local_t2p_l105_94afa48e74_272
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        def value_299(capture0):
                            def invoke(argument1, argument2):
                                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_300 = capture0.get()
                                value_301 = _Cell(value_300)
                                return value_299(value_301)
                            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0), (state, capture0,))
                        value_302 = _roots.keep(value_299(value_298))
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_296, value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(False)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_294, value_295, value_305, value_307, value_308)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_310 = local_t2p_l108_d9cd7b3475_291
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell("isLive")
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell("")
                        _stmt_stack[-1].append(value_313)
                        value_314 = local_t2p_l105_94afa48e74_272
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        def value_316(capture0):
                            def invoke(argument1, argument2):
                                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_317 = capture0.get()
                                value_318 = _Cell(value_317)
                                return value_316(value_318)
                            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea), (state, capture0,))
                        value_319 = _roots.keep(value_316(value_315))
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_313, value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell(False)
                        _stmt_stack[-1].append(value_325)
                        value_326 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_311, value_312, value_322, value_324, value_325)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_327 = local_t2p_l108_d9cd7b3475_291
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell("isReady")
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell("")
                        _stmt_stack[-1].append(value_330)
                        value_331 = local_t2p_l105_94afa48e74_272
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        def value_333(capture0):
                            def invoke(argument1, argument2):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_334 = capture0.get()
                                value_335 = _Cell(value_334)
                                return value_333(value_335)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00), (state, capture0,))
                        value_336 = _roots.keep(value_333(value_332))
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_330, value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell(value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(False)
                        _stmt_stack[-1].append(value_342)
                        value_343 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_328, value_329, value_339, value_341, value_342)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_344 = local_t2p_l108_d9cd7b3475_291
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("isDisposed")
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell("")
                        _stmt_stack[-1].append(value_347)
                        value_348 = local_t2p_l105_94afa48e74_272
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        def value_350(capture0):
                            def invoke(argument1, argument2):
                                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_351 = capture0.get()
                                value_352 = _Cell(value_351)
                                return value_350(value_352)
                            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246), (state, capture0,))
                        value_353 = _roots.keep(value_350(value_349))
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_347, value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell(False)
                        _stmt_stack[-1].append(value_359)
                        value_360 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_345, value_346, value_356, value_358, value_359)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_361 = local_t2p_l108_d9cd7b3475_291
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell("uid")
                        _stmt_stack[-1].append(value_363)
                        value_364 = _Cell("")
                        _stmt_stack[-1].append(value_364)
                        value_365 = local_t2p_l105_94afa48e74_272
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        def value_367(capture0):
                            def invoke(argument1, argument2):
                                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_368 = capture0.get()
                                value_369 = _Cell(value_368)
                                return value_367(value_369)
                            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c), (state, capture0,))
                        value_370 = _roots.keep(value_367(value_366))
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_364, value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = _Cell(False)
                        _stmt_stack[-1].append(value_376)
                        value_377 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_362, value_363, value_373, value_375, value_376)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_378 = local_t2p_l108_d9cd7b3475_291
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell("assertLive")
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell("assertLive")
                        _stmt_stack[-1].append(value_381)
                        value_382 = _Cell(0.0)
                        _stmt_stack[-1].append(value_382)
                        value_383 = local_t2p_l105_94afa48e74_272
                        value_384 = _Cell(value_383)
                        _stmt_stack[-1].append(value_384)
                        def value_385(capture0):
                            def invoke(argument1, argument2):
                                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_386 = capture0.get()
                                value_387 = _Cell(value_386)
                                return value_385(value_387)
                            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74), (state, capture0,))
                        value_388 = _roots.keep(value_385(value_384))
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_381, value_382, value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_379, value_380, value_391)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_393 = local_t2p_l108_d9cd7b3475_291
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = _Cell("assertActive")
                        _stmt_stack[-1].append(value_395)
                        value_396 = _Cell("assertActive")
                        _stmt_stack[-1].append(value_396)
                        value_397 = _Cell(0.0)
                        _stmt_stack[-1].append(value_397)
                        value_398 = local_t2p_l105_94afa48e74_272
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        def value_400(capture0):
                            def invoke(argument1, argument2):
                                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_401 = capture0.get()
                                value_402 = _Cell(value_401)
                                return value_400(value_402)
                            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965), (state, capture0,))
                        value_403 = _roots.keep(value_400(value_399))
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_396, value_397, value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell(value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_394, value_395, value_406)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_408 = local_t2p_l108_d9cd7b3475_291
                        value_409 = _Cell(value_408)
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell("signal")
                        _stmt_stack[-1].append(value_410)
                        value_411 = _Cell("")
                        _stmt_stack[-1].append(value_411)
                        value_412 = local_t2p_l105_94afa48e74_272
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        def value_414(capture0):
                            def invoke(argument1, argument2):
                                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_415 = capture0.get()
                                value_416 = _Cell(value_415)
                                return value_414(value_416)
                            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85), (state, capture0,))
                        value_417 = _roots.keep(value_414(value_413))
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_411, value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_421)
                        value_422 = _Cell(value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(False)
                        _stmt_stack[-1].append(value_423)
                        value_424 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_409, value_410, value_420, value_422, value_423)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_425 = local_t2p_l108_d9cd7b3475_291
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell("task")
                        _stmt_stack[-1].append(value_427)
                        value_428 = _Cell("task")
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(1.0)
                        _stmt_stack[-1].append(value_429)
                        value_430 = local_t2p_l105_94afa48e74_272
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        def value_432(capture0):
                            def invoke(argument1, argument2):
                                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_433 = capture0.get()
                                value_434 = _Cell(value_433)
                                return value_432(value_434)
                            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c), (state, capture0,))
                        value_435 = _roots.keep(value_432(value_431))
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_428, value_429, value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell(value_437)
                        _stmt_stack[-1].append(value_438)
                        value_439 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_426, value_427, value_438)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_440 = local_t2p_l108_d9cd7b3475_291
                        value_441 = _Cell(value_440)
                        _stmt_stack[-1].append(value_441)
                        value_442 = _Cell("_execute")
                        _stmt_stack[-1].append(value_442)
                        value_443 = _Cell("_execute")
                        _stmt_stack[-1].append(value_443)
                        value_444 = _Cell(1.0)
                        _stmt_stack[-1].append(value_444)
                        value_445 = local_t2p_l105_94afa48e74_272
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        def value_447(capture0):
                            def invoke(argument1, argument2):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_448 = capture0.get()
                                value_449 = _Cell(value_448)
                                return value_447(value_449)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef), (state, capture0,))
                        value_450 = _roots.keep(value_447(value_446))
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_443, value_444, value_451)
                        _stmt_stack[-1].append(value_452)
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        value_454 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_441, value_442, value_453)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_455 = local_t2p_l108_d9cd7b3475_291
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = _Cell("effect")
                        _stmt_stack[-1].append(value_457)
                        value_458 = _Cell("effect")
                        _stmt_stack[-1].append(value_458)
                        value_459 = _Cell(1.0)
                        _stmt_stack[-1].append(value_459)
                        value_460 = local_t2p_l105_94afa48e74_272
                        value_461 = _Cell(value_460)
                        _stmt_stack[-1].append(value_461)
                        def value_462(capture0):
                            def invoke(argument1, argument2):
                                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_463 = capture0.get()
                                value_464 = _Cell(value_463)
                                return value_462(value_464)
                            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797), (state, capture0,))
                        value_465 = _roots.keep(value_462(value_461))
                        value_466 = _Cell(value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_458, value_459, value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = _Cell(value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_456, value_457, value_468)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_470 = local_t2p_l108_d9cd7b3475_291
                        value_471 = _Cell(value_470)
                        _stmt_stack[-1].append(value_471)
                        value_472 = _Cell("getEffects")
                        _stmt_stack[-1].append(value_472)
                        value_473 = _Cell("getEffects")
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell(0.0)
                        _stmt_stack[-1].append(value_474)
                        value_475 = local_t2p_l105_94afa48e74_272
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        def value_477(capture0):
                            def invoke(argument1, argument2):
                                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_478 = capture0.get()
                                value_479 = _Cell(value_478)
                                return value_477(value_479)
                            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece), (state, capture0,))
                        value_480 = _roots.keep(value_477(value_476))
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_473, value_474, value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell(value_482)
                        _stmt_stack[-1].append(value_483)
                        value_484 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_471, value_472, value_483)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_485 = local_t2p_l108_d9cd7b3475_291
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        value_487 = _Cell("_getState")
                        _stmt_stack[-1].append(value_487)
                        value_488 = _Cell("_getState")
                        _stmt_stack[-1].append(value_488)
                        value_489 = _Cell(0.0)
                        _stmt_stack[-1].append(value_489)
                        value_490 = local_t2p_l105_94afa48e74_272
                        value_491 = _Cell(value_490)
                        _stmt_stack[-1].append(value_491)
                        def value_492(capture0):
                            def invoke(argument1, argument2):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_493 = capture0.get()
                                value_494 = _Cell(value_493)
                                return value_492(value_494)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb), (state, capture0,))
                        value_495 = _roots.keep(value_492(value_491))
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_488, value_489, value_496)
                        _stmt_stack[-1].append(value_497)
                        value_498 = _Cell(value_497)
                        _stmt_stack[-1].append(value_498)
                        value_499 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_486, value_487, value_498)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_500 = local_t2p_l108_d9cd7b3475_291
                        value_501 = _Cell(value_500)
                        _stmt_stack[-1].append(value_501)
                        value_502 = _Cell("_updateState")
                        _stmt_stack[-1].append(value_502)
                        value_503 = _Cell("_updateState")
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell(1.0)
                        _stmt_stack[-1].append(value_504)
                        value_505 = local_t2p_l105_94afa48e74_272
                        value_506 = _Cell(value_505)
                        _stmt_stack[-1].append(value_506)
                        def value_507(capture0):
                            def invoke(argument1, argument2):
                                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_508 = capture0.get()
                                value_509 = _Cell(value_508)
                                return value_507(value_509)
                            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac), (state, capture0,))
                        value_510 = _roots.keep(value_507(value_506))
                        value_511 = _Cell(value_510)
                        _stmt_stack[-1].append(value_511)
                        value_512 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_503, value_504, value_511)
                        _stmt_stack[-1].append(value_512)
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_501, value_502, value_513)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_515 = local_t2p_l108_d9cd7b3475_291
                        value_516 = _Cell(value_515)
                        _stmt_stack[-1].append(value_516)
                        value_517 = _Cell("_checkImpl")
                        _stmt_stack[-1].append(value_517)
                        value_518 = _Cell("_checkImpl")
                        _stmt_stack[-1].append(value_518)
                        value_519 = _Cell(1.0)
                        _stmt_stack[-1].append(value_519)
                        value_520 = local_t2p_l105_94afa48e74_272
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        def value_522(capture0):
                            def invoke(argument1, argument2):
                                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_523 = capture0.get()
                                value_524 = _Cell(value_523)
                                return value_522(value_524)
                            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b), (state, capture0,))
                        value_525 = _roots.keep(value_522(value_521))
                        value_526 = _Cell(value_525)
                        _stmt_stack[-1].append(value_526)
                        value_527 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_518, value_519, value_526)
                        _stmt_stack[-1].append(value_527)
                        value_528 = _Cell(value_527)
                        _stmt_stack[-1].append(value_528)
                        value_529 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_516, value_517, value_528)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_530 = local_t2p_l108_d9cd7b3475_291
                        value_531 = _Cell(value_530)
                        _stmt_stack[-1].append(value_531)
                        value_532 = _Cell("_refresh")
                        _stmt_stack[-1].append(value_532)
                        value_533 = _Cell("_refresh")
                        _stmt_stack[-1].append(value_533)
                        value_534 = _Cell(0.0)
                        _stmt_stack[-1].append(value_534)
                        value_535 = local_t2p_l105_94afa48e74_272
                        value_536 = _Cell(value_535)
                        _stmt_stack[-1].append(value_536)
                        def value_537(capture0):
                            def invoke(argument1, argument2):
                                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_538 = capture0.get()
                                value_539 = _Cell(value_538)
                                return value_537(value_539)
                            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd), (state, capture0,))
                        value_540 = _roots.keep(value_537(value_536))
                        value_541 = _Cell(value_540)
                        _stmt_stack[-1].append(value_541)
                        value_542 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_533, value_534, value_541)
                        _stmt_stack[-1].append(value_542)
                        value_543 = _Cell(value_542)
                        _stmt_stack[-1].append(value_543)
                        value_544 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_531, value_532, value_543)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_545 = local_t2p_l108_d9cd7b3475_291
                        value_546 = _Cell(value_545)
                        _stmt_stack[-1].append(value_546)
                        value_547 = _Cell("_setEpoch")
                        _stmt_stack[-1].append(value_547)
                        value_548 = _Cell("_setEpoch")
                        _stmt_stack[-1].append(value_548)
                        value_549 = _Cell(1.0)
                        _stmt_stack[-1].append(value_549)
                        value_550 = local_t2p_l105_94afa48e74_272
                        value_551 = _Cell(value_550)
                        _stmt_stack[-1].append(value_551)
                        def value_552(capture0):
                            def invoke(argument1, argument2):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_553 = capture0.get()
                                value_554 = _Cell(value_553)
                                return value_552(value_554)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0), (state, capture0,))
                        value_555 = _roots.keep(value_552(value_551))
                        value_556 = _Cell(value_555)
                        _stmt_stack[-1].append(value_556)
                        value_557 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_548, value_549, value_556)
                        _stmt_stack[-1].append(value_557)
                        value_558 = _Cell(value_557)
                        _stmt_stack[-1].append(value_558)
                        value_559 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_546, value_547, value_558)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_560 = local_t2p_l108_d9cd7b3475_291
                        value_561 = _Cell(value_560)
                        _stmt_stack[-1].append(value_561)
                        value_562 = _Cell("rawConfig")
                        _stmt_stack[-1].append(value_562)
                        value_563 = _Cell("")
                        _stmt_stack[-1].append(value_563)
                        value_564 = local_t2p_l105_94afa48e74_272
                        value_565 = _Cell(value_564)
                        _stmt_stack[-1].append(value_565)
                        def value_566(capture0):
                            def invoke(argument1, argument2):
                                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_567 = capture0.get()
                                value_568 = _Cell(value_567)
                                return value_566(value_568)
                            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0), (state, capture0,))
                        value_569 = _roots.keep(value_566(value_565))
                        value_570 = _Cell(value_569)
                        _stmt_stack[-1].append(value_570)
                        value_571 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_563, value_570)
                        _stmt_stack[-1].append(value_571)
                        value_572 = _Cell(value_571)
                        _stmt_stack[-1].append(value_572)
                        value_573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_573)
                        value_574 = _Cell(value_573)
                        _stmt_stack[-1].append(value_574)
                        value_575 = _Cell(False)
                        _stmt_stack[-1].append(value_575)
                        value_576 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_561, value_562, value_572, value_574, value_575)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_577 = local_t2p_l108_d9cd7b3475_291
                        value_578 = _Cell(value_577)
                        _stmt_stack[-1].append(value_578)
                        value_579 = _Cell("rawConfig")
                        _stmt_stack[-1].append(value_579)
                        value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_580)
                        value_581 = _Cell(value_580)
                        _stmt_stack[-1].append(value_581)
                        value_582 = _Cell("")
                        _stmt_stack[-1].append(value_582)
                        value_583 = local_t2p_l105_94afa48e74_272
                        value_584 = _Cell(value_583)
                        _stmt_stack[-1].append(value_584)
                        def value_585(capture0):
                            def invoke(argument1, argument2):
                                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_586 = capture0.get()
                                value_587 = _Cell(value_586)
                                return value_585(value_587)
                            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be), (state, capture0,))
                        value_588 = _roots.keep(value_585(value_584))
                        value_589 = _Cell(value_588)
                        _stmt_stack[-1].append(value_589)
                        value_590 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_582, value_589)
                        _stmt_stack[-1].append(value_590)
                        value_591 = _Cell(value_590)
                        _stmt_stack[-1].append(value_591)
                        value_592 = _Cell(False)
                        _stmt_stack[-1].append(value_592)
                        value_593 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_578, value_579, value_581, value_591, value_592)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_594 = local_t2p_l108_d9cd7b3475_291
                        value_595 = _Cell(value_594)
                        _stmt_stack[-1].append(value_595)
                        value_596 = _Cell("effectiveConfig")
                        _stmt_stack[-1].append(value_596)
                        value_597 = _Cell("")
                        _stmt_stack[-1].append(value_597)
                        value_598 = local_t2p_l105_94afa48e74_272
                        value_599 = _Cell(value_598)
                        _stmt_stack[-1].append(value_599)
                        def value_600(capture0):
                            def invoke(argument1, argument2):
                                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_601 = capture0.get()
                                value_602 = _Cell(value_601)
                                return value_600(value_602)
                            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b), (state, capture0,))
                        value_603 = _roots.keep(value_600(value_599))
                        value_604 = _Cell(value_603)
                        _stmt_stack[-1].append(value_604)
                        value_605 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_597, value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = _Cell(value_605)
                        _stmt_stack[-1].append(value_606)
                        value_607 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_607)
                        value_608 = _Cell(value_607)
                        _stmt_stack[-1].append(value_608)
                        value_609 = _Cell(False)
                        _stmt_stack[-1].append(value_609)
                        value_610 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_595, value_596, value_606, value_608, value_609)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_611 = local_t2p_l108_d9cd7b3475_291
                        value_612 = _Cell(value_611)
                        _stmt_stack[-1].append(value_612)
                        value_613 = _Cell("resolveConfig")
                        _stmt_stack[-1].append(value_613)
                        value_614 = _Cell("resolveConfig")
                        _stmt_stack[-1].append(value_614)
                        value_615 = _Cell(1.0)
                        _stmt_stack[-1].append(value_615)
                        value_616 = local_t2p_l105_94afa48e74_272
                        value_617 = _Cell(value_616)
                        _stmt_stack[-1].append(value_617)
                        def value_618(capture0):
                            def invoke(argument1, argument2):
                                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_619 = capture0.get()
                                value_620 = _Cell(value_619)
                                return value_618(value_620)
                            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c), (state, capture0,))
                        value_621 = _roots.keep(value_618(value_617))
                        value_622 = _Cell(value_621)
                        _stmt_stack[-1].append(value_622)
                        value_623 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_614, value_615, value_622)
                        _stmt_stack[-1].append(value_623)
                        value_624 = _Cell(value_623)
                        _stmt_stack[-1].append(value_624)
                        value_625 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_612, value_613, value_624)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_626 = local_t2p_l108_d9cd7b3475_291
                        value_627 = _Cell(value_626)
                        _stmt_stack[-1].append(value_627)
                        value_628 = _Cell("_reload")
                        _stmt_stack[-1].append(value_628)
                        value_629 = _Cell("_reload")
                        _stmt_stack[-1].append(value_629)
                        value_630 = _Cell(0.0)
                        _stmt_stack[-1].append(value_630)
                        value_631 = local_t2p_l105_94afa48e74_272
                        value_632 = _Cell(value_631)
                        _stmt_stack[-1].append(value_632)
                        def value_633(capture0):
                            def invoke(argument1, argument2):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_634 = capture0.get()
                                value_635 = _Cell(value_634)
                                return value_633(value_635)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14), (state, capture0,))
                        value_636 = _roots.keep(value_633(value_632))
                        value_637 = _Cell(value_636)
                        _stmt_stack[-1].append(value_637)
                        value_638 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_629, value_630, value_637)
                        _stmt_stack[-1].append(value_638)
                        value_639 = _Cell(value_638)
                        _stmt_stack[-1].append(value_639)
                        value_640 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_627, value_628, value_639)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_641 = local_t2p_l108_d9cd7b3475_291
                        value_642 = _Cell(value_641)
                        _stmt_stack[-1].append(value_642)
                        value_643 = _Cell("_unload")
                        _stmt_stack[-1].append(value_643)
                        value_644 = _Cell("_unload")
                        _stmt_stack[-1].append(value_644)
                        value_645 = _Cell(0.0)
                        _stmt_stack[-1].append(value_645)
                        value_646 = local_t2p_l105_94afa48e74_272
                        value_647 = _Cell(value_646)
                        _stmt_stack[-1].append(value_647)
                        def value_648(capture0):
                            def invoke(argument1, argument2):
                                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_649 = capture0.get()
                                value_650 = _Cell(value_649)
                                return value_648(value_650)
                            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397), (state, capture0,))
                        value_651 = _roots.keep(value_648(value_647))
                        value_652 = _Cell(value_651)
                        _stmt_stack[-1].append(value_652)
                        value_653 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_644, value_645, value_652)
                        _stmt_stack[-1].append(value_653)
                        value_654 = _Cell(value_653)
                        _stmt_stack[-1].append(value_654)
                        value_655 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_642, value_643, value_654)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_656 = local_t2p_l108_d9cd7b3475_291
                        value_657 = _Cell(value_656)
                        _stmt_stack[-1].append(value_657)
                        value_658 = _Cell("await")
                        _stmt_stack[-1].append(value_658)
                        value_659 = _Cell("await")
                        _stmt_stack[-1].append(value_659)
                        value_660 = _Cell(0.0)
                        _stmt_stack[-1].append(value_660)
                        value_661 = local_t2p_l105_94afa48e74_272
                        value_662 = _Cell(value_661)
                        _stmt_stack[-1].append(value_662)
                        def value_663(capture0):
                            def invoke(argument1, argument2):
                                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_664 = capture0.get()
                                value_665 = _Cell(value_664)
                                return value_663(value_665)
                            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67), (state, capture0,))
                        value_666 = _roots.keep(value_663(value_662))
                        value_667 = _Cell(value_666)
                        _stmt_stack[-1].append(value_667)
                        value_668 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_659, value_660, value_667)
                        _stmt_stack[-1].append(value_668)
                        value_669 = _Cell(value_668)
                        _stmt_stack[-1].append(value_669)
                        value_670 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_657, value_658, value_669)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_671 = local_t2p_l108_d9cd7b3475_291
                        value_672 = _Cell(value_671)
                        _stmt_stack[-1].append(value_672)
                        value_673 = _Cell("restart")
                        _stmt_stack[-1].append(value_673)
                        value_674 = _Cell("restart")
                        _stmt_stack[-1].append(value_674)
                        value_675 = _Cell(0.0)
                        _stmt_stack[-1].append(value_675)
                        value_676 = local_t2p_l105_94afa48e74_272
                        value_677 = _Cell(value_676)
                        _stmt_stack[-1].append(value_677)
                        def value_678(capture0):
                            def invoke(argument1, argument2):
                                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_679 = capture0.get()
                                value_680 = _Cell(value_679)
                                return value_678(value_680)
                            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602), (state, capture0,))
                        value_681 = _roots.keep(value_678(value_677))
                        value_682 = _Cell(value_681)
                        _stmt_stack[-1].append(value_682)
                        value_683 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_674, value_675, value_682)
                        _stmt_stack[-1].append(value_683)
                        value_684 = _Cell(value_683)
                        _stmt_stack[-1].append(value_684)
                        value_685 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_672, value_673, value_684)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_686 = local_t2p_l108_d9cd7b3475_291
                        value_687 = _Cell(value_686)
                        _stmt_stack[-1].append(value_687)
                        value_688 = _Cell("update")
                        _stmt_stack[-1].append(value_688)
                        value_689 = _Cell("update")
                        _stmt_stack[-1].append(value_689)
                        value_690 = _Cell(1.0)
                        _stmt_stack[-1].append(value_690)
                        value_691 = local_t2p_l105_94afa48e74_272
                        value_692 = _Cell(value_691)
                        _stmt_stack[-1].append(value_692)
                        def value_693(capture0):
                            def invoke(argument1, argument2):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_694 = capture0.get()
                                value_695 = _Cell(value_694)
                                return value_693(value_695)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace), (state, capture0,))
                        value_696 = _roots.keep(value_693(value_692))
                        value_697 = _Cell(value_696)
                        _stmt_stack[-1].append(value_697)
                        value_698 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_689, value_690, value_697)
                        _stmt_stack[-1].append(value_698)
                        value_699 = _Cell(value_698)
                        _stmt_stack[-1].append(value_699)
                        value_700 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_687, value_688, value_699)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_701 = local_t2p_l105_94afa48e74_272
                        value_702 = _Cell(value_701)
                        _stmt_stack[-1].append(value_702)
                        value_703 = local_t2p_l107_4e12ac27c8_286
                        value_704 = _Cell(value_703)
                        _stmt_stack[-1].append(value_704)
                        value_705 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_702, value_704)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_706 = local_t2p_l107_4e12ac27c8_286
                    value_707 = value_706
                value_708 = _Cell(value_707)
                _stmt_stack[-1].append(value_708)
                value_709 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_269, value_708)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95(state, local_t2p_l200_41909c15b8_0, local_t2p_l201_6cec617665_1, local_t2p_l202_29620d5fd4_2, local_t2p_l203_4e0e49947a_3, local_t2p_l204_5d2babe075_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95 = True
    with state._heap.frame(state, (local_t2p_l200_41909c15b8_0, local_t2p_l201_6cec617665_1, local_t2p_l202_29620d5fd4_2, local_t2p_l203_4e0e49947a_3, local_t2p_l204_5d2babe075_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l200_41909c15b8_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("logger")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l205_1523613f66_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l205_1523613f66_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l205_1523613f66_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "error"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l206_5d7f623191_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l206_5d7f623191_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l205_1523613f66_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l206_5d7f623191_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l207_f203ca8f52_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l207_f203ca8f52_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l205_1523613f66_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l206_5d7f623191_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l204_5d2babe075_4.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l208_22c452a454_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l208_22c452a454_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_36)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345(state, local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1, local_t2p_l216_8c17a7d239_2, local_t2p_l217_b4ca42f6f8_3, local_t2p_l218_d0778f7314_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345 = True
    with state._heap.frame(state, (local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1, local_t2p_l216_8c17a7d239_2, local_t2p_l217_b4ca42f6f8_3, local_t2p_l218_d0778f7314_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l218_d0778f7314_4.get()
                        local_t2p_l219_02df5149c4_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l219_02df5149c4_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l219_02df5149c4_6
                    value_9 = value_8.tag
                    value_10 = value_9 == 0
                    value_11 = value_10
                    if not value_10:
                        value_12 = local_t2p_l219_02df5149c4_6
                        value_13 = value_12.tag
                        value_14 = value_13 == 1
                        value_11 = value_14
                    if value_11:
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_16)
                        value_15 = value_16
                    else:
                        value_17 = local_t2p_l219_02df5149c4_6
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l214_0cab2ba1c0_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_18, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_15 = value_23
                    value_24 = _roots.keep(value_15)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                value_27 = not (value_26)
                value_28 = value_27
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                value_32 = not (value_31)
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                _stmt_stack[-1].append(value_34)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a = True
    with state._heap.frame(state, (local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("fiber")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l290_3751000242_5 = value_5
                _roots.scopes[-1].append(local_t2p_l290_3751000242_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = _Cell("execution")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l291_5809a249c8_9 = value_9
                _roots.scopes[-1].append(local_t2p_l291_5809a249c8_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l290_3751000242_5
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l289_4cb4af9464_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("ctx")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("fiber")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l290_3751000242_5
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("isLive")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                value_30 = not (value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_35 = _Cell("AbortSignal")
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(True)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l292_88a9b18506_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l292_88a9b18506_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l292_88a9b18506_37
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = "abort"
                                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_40, value_43)
                                _stmt_stack[-1].append(value_44)
                                local_t2p_l293_f687b2b006_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l293_f687b2b006_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l292_88a9b18506_37
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l293_f687b2b006_44
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_47, value_49)
                                _stmt_stack[-1].append(value_50)
                                local_t2p_l294_45012bf809_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l294_45012bf809_50)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = local_t2p_l294_45012bf809_50
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l292_88a9b18506_37
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l293_f687b2b006_44
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            with _roots.heap.scope_context:
                                try:
                                    value_58 = _Vector([], 0)
                                    local_t2p_l295_2000fa4f39_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_60 = _roots.keep(local_t2p_l295_2000fa4f39_58)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_53, value_55, value_57, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = value_63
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
                value_65 = local_t2p_l291_5809a249c8_9
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l290_3751000242_5
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l296_e9b6d1fa5b_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_69)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_71 = "_execution"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        local_t2p_l297_2848b409cc_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l297_2848b409cc_72)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_74 = local_t2p_l296_e9b6d1fa5b_69
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l297_2848b409cc_72
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_75, value_77)
                            _stmt_stack[-1].append(value_78)
                            local_t2p_l298_485020c907_78 = value_78
                            _roots.scopes[-1].append(local_t2p_l298_485020c907_78)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_80 = local_t2p_l298_485020c907_78
                        value_81 = value_80.tag
                        value_82 = value_81 == 0
                        value_83 = value_82
                        if not value_82:
                            value_84 = local_t2p_l298_485020c907_78
                            value_85 = value_84.tag
                            value_86 = value_85 == 1
                            value_83 = value_86
                        if value_83:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_88)
                                            local_t2p_l299_75376850f1_88 = value_88
                                            _roots.scopes[-1].append(local_t2p_l299_75376850f1_88)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_90 = local_t2p_l299_75376850f1_88
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell("tasks")
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("Set")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = _Cell(True)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_93, value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            def value_97():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_98 = _Vector([], 0)
                                                        local_t2p_l300_5837fcac6d_98 = _roots.bind(_Cell(value_98))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_100 = _roots.keep(local_t2p_l300_5837fcac6d_98)
                                                    value_101 = value_100
                                                return value_101
                                            value_102 = _roots.keep(value_97())
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_96, value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_91, value_92, value_105)
                                        value_107 = local_t2p_l299_75376850f1_88
                                        value_108 = value_107
                                    local_t2p_l301_ffbfeb1fe0_108 = value_108
                                    _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_108)
                                _stmt_stack.append([])
                                try:
                                    value_110 = local_t2p_l296_e9b6d1fa5b_69
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = local_t2p_l297_2848b409cc_72
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l301_ffbfeb1fe0_108
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(True)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_111, value_113, value_115, value_116)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_118 = local_t2p_l301_ffbfeb1fe0_108
                                value_119 = value_118
                            value_87 = value_119
                        else:
                            value_120 = local_t2p_l298_485020c907_78
                            value_87 = value_120
                        value_121 = _roots.keep(value_87)
                    value_122 = _roots.keep(value_121)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_123)
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l291_5809a249c8_9
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                        _stmt_stack[-1].append(value_127)
                        local_t2p_l302_10e8864d93_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l302_10e8864d93_127)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_129 = "controller"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                        local_t2p_l303_3e82642130_130 = value_130
                        _roots.scopes[-1].append(local_t2p_l303_3e82642130_130)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_132 = local_t2p_l302_10e8864d93_127
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = local_t2p_l303_3e82642130_130
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_133, value_135)
                            _stmt_stack[-1].append(value_136)
                            local_t2p_l304_f7bf752b09_136 = value_136
                            _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_136)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_138 = local_t2p_l304_f7bf752b09_136
                        value_139 = value_138.tag
                        value_140 = value_139 == 0
                        value_141 = value_140
                        if not value_140:
                            value_142 = local_t2p_l304_f7bf752b09_136
                            value_143 = value_142.tag
                            value_144 = value_143 == 1
                            value_141 = value_144
                        if value_141:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_146 = _Cell("AbortController")
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(True)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_146, value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_150 = _Vector([], 0)
                                            local_t2p_l305_b60955803d_150 = _roots.bind(_Cell(value_150))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_152 = _roots.keep(local_t2p_l305_b60955803d_150)
                                        value_153 = value_152
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_149, value_154)
                                    _stmt_stack[-1].append(value_155)
                                    local_t2p_l306_e215249c92_155 = value_155
                                    _roots.scopes[-1].append(local_t2p_l306_e215249c92_155)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_157 = local_t2p_l302_10e8864d93_127
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = local_t2p_l303_3e82642130_130
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = local_t2p_l306_e215249c92_155
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(True)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_158, value_160, value_162, value_163)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_165 = local_t2p_l306_e215249c92_155
                                value_166 = value_165
                            value_145 = value_166
                        else:
                            value_167 = local_t2p_l304_f7bf752b09_136
                            value_145 = value_167
                        value_168 = _roots.keep(value_145)
                    value_169 = _roots.keep(value_168)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell("signal")
                _stmt_stack[-1].append(value_171)
                value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_170, value_171)
                _stmt_stack[-1].append(value_172)
                _roots.operands[0].append(value_172)
                return value_172
            except (_Return, _Thrown) as _stmt_error:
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
                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_173)
                return value_173
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d(state, local_t2p_l945_8ae1cd3c16_0, local_t2p_l946_98d75d0a2a_1, local_t2p_l947_dfaeb78d22_2, local_t2p_l948_6a49b6293e_3, local_t2p_l949_8b2ab5495f_4, local_t2p_l950_7de07bd2bf_5, local_t2p_l951_11288e5c97_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d = True
    with state._heap.frame(state, (local_t2p_l945_8ae1cd3c16_0, local_t2p_l946_98d75d0a2a_1, local_t2p_l947_dfaeb78d22_2, local_t2p_l948_6a49b6293e_3, local_t2p_l949_8b2ab5495f_4, local_t2p_l950_7de07bd2bf_5, local_t2p_l951_11288e5c97_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l947_dfaeb78d22_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_21)
                        return value_21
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l947_dfaeb78d22_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l952_472874aa9d_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l952_472874aa9d_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = "epoch"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        local_t2p_l953_200146000a_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l953_200146000a_27)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_29 = False
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                            local_t2p_l954_f29885f9c6_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l954_f29885f9c6_30)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l952_472874aa9d_24
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l953_200146000a_27
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l954_f29885f9c6_30
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(True)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_33, value_35, value_37, value_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = local_t2p_l954_f29885f9c6_30
                        value_41 = value_40
                    value_42 = _roots.keep(value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l948_6a49b6293e_3.get()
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
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l946_98d75d0a2a_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _roots.keep(_Vector([value_52], 1))
                        local_t2p_l955_ed4038ec66_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l955_ed4038ec66_53)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("finalizeDisposal")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_46, value_48, value_57, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                _roots.operands[0].append(value_60)
                return value_60
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_61)
                return value_61
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df(state, local_t2p_l1557_d39b357e03_0, local_t2p_l1558_54aa10e485_1, local_t2p_l1559_4bd30f882e_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df = True
    with state._heap.frame(state, (local_t2p_l1557_d39b357e03_0, local_t2p_l1558_54aa10e485_1, local_t2p_l1559_4bd30f882e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1559_4bd30f882e_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("reason_27713")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1559_4bd30f882e_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1559_4bd30f882e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1557_d39b357e03_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1558_54aa10e485_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688(state, local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688 = True
    with state._heap.frame(state, (local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1568_1f96886123_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2(state, local_t2p_l1576_0335a5efcf_0, local_t2p_l1577_59efa7a20f_1, local_t2p_l1578_7ac6d9586f_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2, unit_5bbac5f8a3a6, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2 = True
    with state._heap.frame(state, (local_t2p_l1576_0335a5efcf_0, local_t2p_l1577_59efa7a20f_1, local_t2p_l1578_7ac6d9586f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1578_7ac6d9586f_2.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("info_27540")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l1579_8206e46504_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1579_8206e46504_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = "error"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        local_t2p_l1580_1909955480_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1580_1909955480_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = _Cell("Error")
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(True)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_12, value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = _Vector([], 0)
                                    local_t2p_l1581_2d87df055c_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_18 = _roots.keep(local_t2p_l1581_2d87df055c_16)
                                value_19 = value_18
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_15, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l1582_c8f5bd2fef_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l1582_c8f5bd2fef_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l1579_8206e46504_7
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l1580_1909955480_10
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l1582_c8f5bd2fef_21
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(True)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_24, value_26, value_28, value_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = local_t2p_l1582_c8f5bd2fef_21
                        value_32 = value_31
                    value_33 = _roots.keep(value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l1578_7ac6d9586f_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1576_0335a5efcf_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l1577_59efa7a20f_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1):
                    def invoke(argument2):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        return value_40(value_42, value_44)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a), (state, capture0, capture1,))
                value_45 = _roots.keep(value_40(value_37, value_39))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882(state, local_t2p_l1583_a645ce4491_0, local_t2p_l1584_dc044e874b_1, local_t2p_l1585_321631bf4c_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882 = True
    with state._heap.frame(state, (local_t2p_l1583_a645ce4491_0, local_t2p_l1584_dc044e874b_1, local_t2p_l1585_321631bf4c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1585_321631bf4c_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1585_321631bf4c_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1583_a645ce4491_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1584_dc044e874b_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_9, value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70(state, local_t2p_l1608_e83a8139ff_0, local_t2p_l1609_1393d963e2_1, local_t2p_l1610_c5bb484954_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70, unit_232313f05355, unit_51fda80c043a, unit_5b13a77dc822, unit_5bbac5f8a3a6, unit_5f1acd6a945c, unit_7d0fb497d195, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70 = True
    with state._heap.frame(state, (local_t2p_l1608_e83a8139ff_0, local_t2p_l1609_1393d963e2_1, local_t2p_l1610_c5bb484954_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1610_c5bb484954_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("composeError")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("composeError")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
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
                        value_14 = _Cell("")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(1.0)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1610_c5bb484954_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("dispose_27480")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1609_1393d963e2_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        def value_23(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_24 = capture0.get()
                                value_25 = _Cell(value_24)
                                value_26 = capture1.get()
                                value_27 = _Cell(value_26)
                                return value_23(value_25, value_27)
                            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6), (state, capture0, capture1,))
                        value_28 = _roots.keep(value_23(value_20, value_22))
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_14, value_15, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l1610_c5bb484954_2.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("_runner")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("getOuterStack")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _roots.keep(_Vector([value_31, value_41], 2))
                        local_t2p_l1611_a7bad2e2da_42 = _roots.bind(_Cell(value_42))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l1611_a7bad2e2da_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("composeError")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_46, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1610_c5bb484954_2.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1608_e83a8139ff_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1609_1393d963e2_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                def value_58(capture0, capture1):
                    def invoke(argument2):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        return value_58(value_61, value_63)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc), (state, capture0, capture1,))
                value_64 = _roots.keep(value_58(value_55, value_57))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_65)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988(state, local_t2p_l1615_5019fb7d16_0, local_t2p_l1616_53e1bde191_1, local_t2p_l1617_f1611a09e7_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988, unit_a0a667bbea49, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988 = True
    with state._heap.frame(state, (local_t2p_l1615_5019fb7d16_0, local_t2p_l1616_53e1bde191_1, local_t2p_l1617_f1611a09e7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1617_f1611a09e7_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1615_5019fb7d16_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1616_53e1bde191_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _Cell(value_14)
                        return value_10(value_13, value_15)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_7, value_9))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_5, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1617_f1611a09e7_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1615_5019fb7d16_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1616_53e1bde191_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1):
                    def invoke(argument2):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _Cell(value_29)
                        return value_25(value_28, value_30)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200), (state, capture0, capture1,))
                value_31 = _roots.keep(value_25(value_22, value_24))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c(state, local_t2p_l1659_bbf23fe095_0, local_t2p_l1660_fd26f1426b_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ce1b27041777, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c = True
    with state._heap.frame(state, (local_t2p_l1659_bbf23fe095_0, local_t2p_l1660_fd26f1426b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1660_fd26f1426b_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1661_52dbb4c987_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1661_52dbb4c987_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = "_release"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l1662_2eeae88397_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1662_2eeae88397_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = _Cell("undefined")
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(True)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l1663_6fcafa651f_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1663_6fcafa651f_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1661_52dbb4c987_5
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1662_2eeae88397_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1663_6fcafa651f_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l1663_6fcafa651f_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1660_fd26f1426b_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1659_bbf23fe095_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f(state, local_t2p_l1722_6f7e1af8a8_0, local_t2p_l1723_8c3b309948_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f, unit_60fbd6d9aa40, unit_7d0fb497d195, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f = True
    with state._heap.frame(state, (local_t2p_l1722_6f7e1af8a8_0, local_t2p_l1723_8c3b309948_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1723_8c3b309948_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1723_8c3b309948_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1722_6f7e1af8a8_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1723_8c3b309948_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1722_6f7e1af8a8_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34(state, local_t2p_l1849_0bfb7e6490_0, local_t2p_l1850_2aec6ece6e_1, local_t2p_l1851_a3abf82a2e_2, local_t2p_l1852_16a853ecf2_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1849_0bfb7e6490_0, local_t2p_l1850_2aec6ece6e_1, local_t2p_l1851_a3abf82a2e_2, local_t2p_l1852_16a853ecf2_3, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005 = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005, unit_11ed6c08da3e, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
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
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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
