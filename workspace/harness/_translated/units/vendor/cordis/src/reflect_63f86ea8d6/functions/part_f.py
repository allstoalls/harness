# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693(state) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693, unit_0318d9b8e7b9, unit_17c2fe8cd71e, unit_1e1d5992a89a, unit_22cf4059b657, unit_3d0c4d3b503e, unit_486a33170457, unit_4d89f1d7a209, unit_633a2436f9b6, unit_73e301235121, unit_7e146a847f0c, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac73ed8aef22, unit_af5f5a333bcf, unit_b692c8740207, unit_bfeebae9a157, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e52c2eb7c37a, unit_eadacdd80e84, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_reflect_ts_RESERVED_WO_67076d79f3.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    try:
                        value_3 = "prototype"
                        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
                        value_5 = _Cell(value_4)
                        value_6 = "then"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_5, value_8], 2)
                        local_t2p_l87_b8501ed3b0_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l87_b8501ed3b0_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = state.global_vendor_cordis_src_reflect_ts_NamespaceHa_b9c0c29c43.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("NamespaceHandler")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l88_53a4f681e3_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l89_8ab40717a2_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("NamespaceHandler")
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l88_53a4f681e3_21
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        def value_28(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_29 = capture0.get()
                                value_30 = _Cell(value_29)
                                return value_28(value_30)
                            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1), (state, capture0,))
                        value_31 = _roots.keep(value_28(value_27))
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l89_8ab40717a2_23
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_25, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l90_7eadb0def4_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l90_7eadb0def4_35
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("prototype")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l91_73f9084c56_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l91_73f9084c56_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l91_73f9084c56_40
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("get")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("get")
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(2.0)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l88_53a4f681e3_21
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        def value_49(capture0):
                            def invoke(argument1, argument2):
                                return unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_50 = capture0.get()
                                value_51 = _Cell(value_50)
                                return value_49(value_51)
                            return _Function(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f, invoke, clone, state._function_code(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f), (state, capture0,))
                        value_52 = _roots.keep(value_49(value_48))
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_45, value_46, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_43, value_44, value_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l91_73f9084c56_40
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("set")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("set")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(3.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l88_53a4f681e3_21
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        def value_64(capture0):
                            def invoke(argument1, argument2):
                                return unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_65 = capture0.get()
                                value_66 = _Cell(value_65)
                                return value_64(value_66)
                            return _Function(unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60, invoke, clone, state._function_code(unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60), (state, capture0,))
                        value_67 = _roots.keep(value_64(value_63))
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_60, value_61, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_58, value_59, value_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l91_73f9084c56_40
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("has")
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("has")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(2.0)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l88_53a4f681e3_21
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        def value_79(capture0):
                            def invoke(argument1, argument2):
                                return unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_80 = capture0.get()
                                value_81 = _Cell(value_80)
                                return value_79(value_81)
                            return _Function(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39, invoke, clone, state._function_code(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39), (state, capture0,))
                        value_82 = _roots.keep(value_79(value_78))
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_75, value_76, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_73, value_74, value_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l88_53a4f681e3_21
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l90_7eadb0def4_35
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = local_t2p_l90_7eadb0def4_35
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = state.global_vendor_cordis_src_reflect_ts_ReflectServ_4822bc7caa.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_98 = _Cell("ReflectService")
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(False)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_98, value_99)
                        _stmt_stack[-1].append(value_100)
                        local_t2p_l92_887e886a3b_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l92_887e886a3b_100)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l93_bae8f70828_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_102)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = _Cell("ReflectService")
                        _stmt_stack[-1].append(value_104)
                        value_105 = local_t2p_l92_887e886a3b_100
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        def value_107(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_108 = capture0.get()
                                value_109 = _Cell(value_108)
                                return value_107(value_109)
                            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24), (state, capture0,))
                        value_110 = _roots.keep(value_107(value_106))
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l93_bae8f70828_102
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_104, value_111, value_113)
                        _stmt_stack[-1].append(value_114)
                        local_t2p_l94_457d2acd90_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l94_457d2acd90_114
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("prototype")
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l95_83189293b8_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l95_83189293b8_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l95_83189293b8_119
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("get")
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("get")
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(1.0)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l92_887e886a3b_100
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        def value_128(capture0):
                            def invoke(argument1, argument2):
                                return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_129 = capture0.get()
                                value_130 = _Cell(value_129)
                                return value_128(value_130)
                            return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17), (state, capture0,))
                        value_131 = _roots.keep(value_128(value_127))
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_124, value_125, value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_122, value_123, value_134)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l95_83189293b8_119
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("_getImpl")
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("_getImpl")
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(1.0)
                        _stmt_stack[-1].append(value_140)
                        value_141 = local_t2p_l92_887e886a3b_100
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        def value_143(capture0):
                            def invoke(argument1, argument2):
                                return unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_144 = capture0.get()
                                value_145 = _Cell(value_144)
                                return value_143(value_145)
                            return _Function(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0, invoke, clone, state._function_code(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0), (state, capture0,))
                        value_146 = _roots.keep(value_143(value_142))
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_139, value_140, value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_137, value_138, value_149)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l95_83189293b8_119
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell("set")
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell("set")
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(3.0)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l92_887e886a3b_100
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        def value_158(capture0):
                            def invoke(argument1, argument2):
                                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_159 = capture0.get()
                                value_160 = _Cell(value_159)
                                return value_158(value_160)
                            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22), (state, capture0,))
                        value_161 = _roots.keep(value_158(value_157))
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_154, value_155, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_152, value_153, value_164)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_166 = local_t2p_l95_83189293b8_119
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("provide")
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell("provide")
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(3.0)
                        _stmt_stack[-1].append(value_170)
                        value_171 = local_t2p_l92_887e886a3b_100
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        def value_173(capture0):
                            def invoke(argument1, argument2):
                                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_174 = capture0.get()
                                value_175 = _Cell(value_174)
                                return value_173(value_175)
                            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9), (state, capture0,))
                        value_176 = _roots.keep(value_173(value_172))
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_169, value_170, value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_167, value_168, value_179)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_181 = local_t2p_l95_83189293b8_119
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell("notify")
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("notify")
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(1.0)
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l92_887e886a3b_100
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        def value_188(capture0):
                            def invoke(argument1, argument2):
                                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_189 = capture0.get()
                                value_190 = _Cell(value_189)
                                return value_188(value_190)
                            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4), (state, capture0,))
                        value_191 = _roots.keep(value_188(value_187))
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_184, value_185, value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_182, value_183, value_194)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_196 = local_t2p_l95_83189293b8_119
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("accessor")
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("accessor")
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(2.0)
                        _stmt_stack[-1].append(value_200)
                        value_201 = local_t2p_l92_887e886a3b_100
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        def value_203(capture0):
                            def invoke(argument1, argument2):
                                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_204 = capture0.get()
                                value_205 = _Cell(value_204)
                                return value_203(value_205)
                            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652), (state, capture0,))
                        value_206 = _roots.keep(value_203(value_202))
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_199, value_200, value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_197, value_198, value_209)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_211 = local_t2p_l95_83189293b8_119
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell("namespace")
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("namespace")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(1.0)
                        _stmt_stack[-1].append(value_215)
                        value_216 = local_t2p_l92_887e886a3b_100
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        def value_218(capture0):
                            def invoke(argument1, argument2):
                                return unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_219 = capture0.get()
                                value_220 = _Cell(value_219)
                                return value_218(value_220)
                            return _Function(unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a, invoke, clone, state._function_code(unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a), (state, capture0,))
                        value_221 = _roots.keep(value_218(value_217))
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_214, value_215, value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_212, value_213, value_224)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_226 = local_t2p_l95_83189293b8_119
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell("mixin")
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell("mixin")
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(2.0)
                        _stmt_stack[-1].append(value_230)
                        value_231 = local_t2p_l92_887e886a3b_100
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        def value_233(capture0):
                            def invoke(argument1, argument2):
                                return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_234 = capture0.get()
                                value_235 = _Cell(value_234)
                                return value_233(value_235)
                            return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1), (state, capture0,))
                        value_236 = _roots.keep(value_233(value_232))
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_229, value_230, value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_227, value_228, value_239)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_241 = local_t2p_l95_83189293b8_119
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell("trace")
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("trace")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(1.0)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l92_887e886a3b_100
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        def value_248(capture0):
                            def invoke(argument1, argument2):
                                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_249 = capture0.get()
                                value_250 = _Cell(value_249)
                                return value_248(value_250)
                            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6), (state, capture0,))
                        value_251 = _roots.keep(value_248(value_247))
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_244, value_245, value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_242, value_243, value_254)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_256 = local_t2p_l95_83189293b8_119
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell("bind")
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell("bind")
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(1.0)
                        _stmt_stack[-1].append(value_260)
                        value_261 = local_t2p_l92_887e886a3b_100
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        def value_263(capture0):
                            def invoke(argument1, argument2):
                                return unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_264 = capture0.get()
                                value_265 = _Cell(value_264)
                                return value_263(value_265)
                            return _Function(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8, invoke, clone, state._function_code(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8), (state, capture0,))
                        value_266 = _roots.keep(value_263(value_262))
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_259, value_260, value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_257, value_258, value_269)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_271 = local_t2p_l92_887e886a3b_100
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = local_t2p_l94_457d2acd90_114
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_272, value_274)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_276 = local_t2p_l94_457d2acd90_114
                                local_t2p_l96_15cb31a92e_276 = value_276
                                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_276)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_278 = local_t2p_l94_457d2acd90_114
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = _Cell("handler")
                                _stmt_stack[-1].append(value_280)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_281 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_281)
                                        local_t2p_l97_710aa6b62f_281 = value_281
                                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_281)
                                    with _roots.heap.statement_context:
                                        value_283 = local_t2p_l97_710aa6b62f_281
                                        value_284 = _Cell(value_283)
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = _Cell("get")
                                        _stmt_stack[-1].append(value_285)
                                        value_286 = _Cell("get")
                                        _stmt_stack[-1].append(value_286)
                                        value_287 = _Cell(3.0)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = _Cell("")
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = _Cell(False)
                                        _stmt_stack[-1].append(value_289)
                                        value_290 = _Cell(True)
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = local_t2p_l92_887e886a3b_100
                                        value_292 = _Cell(value_291)
                                        _stmt_stack[-1].append(value_292)
                                        def value_293(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_294 = capture0.get()
                                                value_295 = _Cell(value_294)
                                                return value_293(value_295)
                                            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2), (state, capture0,))
                                        value_296 = _roots.keep(value_293(value_292))
                                        value_297 = _Cell(value_296)
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_286, value_287, value_288, value_289, value_290, value_297)
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = _Cell(value_298)
                                        _stmt_stack[-1].append(value_299)
                                        value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_284, value_285, value_299)
                                    with _roots.heap.statement_context:
                                        value_301 = local_t2p_l97_710aa6b62f_281
                                        value_302 = _Cell(value_301)
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = _Cell("set")
                                        _stmt_stack[-1].append(value_303)
                                        value_304 = _Cell("set")
                                        _stmt_stack[-1].append(value_304)
                                        value_305 = _Cell(4.0)
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = _Cell("")
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = _Cell(False)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell(True)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = local_t2p_l92_887e886a3b_100
                                        value_310 = _Cell(value_309)
                                        _stmt_stack[-1].append(value_310)
                                        def value_311(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_312 = capture0.get()
                                                value_313 = _Cell(value_312)
                                                return value_311(value_313)
                                            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99), (state, capture0,))
                                        value_314 = _roots.keep(value_311(value_310))
                                        value_315 = _Cell(value_314)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_304, value_305, value_306, value_307, value_308, value_315)
                                        _stmt_stack[-1].append(value_316)
                                        value_317 = _Cell(value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_302, value_303, value_317)
                                    with _roots.heap.statement_context:
                                        value_319 = local_t2p_l97_710aa6b62f_281
                                        value_320 = _Cell(value_319)
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = _Cell("has")
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = _Cell("has")
                                        _stmt_stack[-1].append(value_322)
                                        value_323 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = _Cell("")
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = _Cell(False)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = _Cell(True)
                                        _stmt_stack[-1].append(value_326)
                                        value_327 = local_t2p_l92_887e886a3b_100
                                        value_328 = _Cell(value_327)
                                        _stmt_stack[-1].append(value_328)
                                        def value_329(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_330 = capture0.get()
                                                value_331 = _Cell(value_330)
                                                return value_329(value_331)
                                            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49), (state, capture0,))
                                        value_332 = _roots.keep(value_329(value_328))
                                        value_333 = _Cell(value_332)
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_322, value_323, value_324, value_325, value_326, value_333)
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = _Cell(value_334)
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_320, value_321, value_335)
                                    value_337 = local_t2p_l97_710aa6b62f_281
                                    value_338 = value_337
                                value_339 = _Cell(value_338)
                                _stmt_stack[-1].append(value_339)
                                value_340 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_279, value_280, value_339)
                            except (_Return, _Thrown) as _stmt_error:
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
                    value_341 = local_t2p_l94_457d2acd90_114
                    value_342 = value_341
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_343)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, local_t2p_l378_4cbf8bf8ea_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e, unit_486a33170457, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e = True
    with state._heap.frame(state, (local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, local_t2p_l378_4cbf8bf8ea_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l378_4cbf8bf8ea_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("ctx")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("fiber")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("provisions")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l379_bc5cb47596_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l379_bc5cb47596_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l379_bc5cb47596_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "delete"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l380_2a14d53fa9_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l380_2a14d53fa9_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l379_bc5cb47596_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l380_2a14d53fa9_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l381_1f63369ed3_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l381_1f63369ed3_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l381_1f63369ed3_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l379_bc5cb47596_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l380_2a14d53fa9_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l376_fb16f85676_2.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l382_eec980ca0d_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l382_eec980ca0d_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l378_4cbf8bf8ea_4.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l374_9ec5c4477e_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l375_d66d67585e_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l376_fb16f85676_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l377_3c3776ac74_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                        value_62 = _Cell(value_61)
                        value_63 = capture1.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture2.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture3.get()
                        value_68 = _Cell(value_67)
                        return value_59(value_62, value_64, value_66, value_68)
                    return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e), (state, capture0, capture1, capture2, capture3,))
                value_69 = _roots.keep(value_59(value_52, value_54, value_56, value_58))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_70)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9(state, local_t2p_l712_bf83713cf2_0, local_t2p_l713_5ca124dbfe_1, local_t2p_l714_8cfc59fefb_2, local_t2p_l715_cfe8407563_3, local_t2p_l716_627dc18c6e_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9 = True
    with state._heap.frame(state, (local_t2p_l712_bf83713cf2_0, local_t2p_l713_5ca124dbfe_1, local_t2p_l714_8cfc59fefb_2, local_t2p_l715_cfe8407563_3, local_t2p_l716_627dc18c6e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l716_627dc18c6e_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92(state, local_t2p_l771_ef86241590_0, local_t2p_l772_01e028b4d2_1, local_t2p_l773_25a2d54c13_2, local_t2p_l774_f1bfee5ad1_3, local_t2p_l775_706758f197_4, local_t2p_l776_8a3d472d54_5, local_t2p_l777_73013fae5a_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92, unit_bfeebae9a157, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92 = True
    with state._heap.frame(state, (local_t2p_l771_ef86241590_0, local_t2p_l772_01e028b4d2_1, local_t2p_l773_25a2d54c13_2, local_t2p_l774_f1bfee5ad1_3, local_t2p_l775_706758f197_4, local_t2p_l776_8a3d472d54_5, local_t2p_l777_73013fae5a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l771_ef86241590_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l772_01e028b4d2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l773_25a2d54c13_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l777_73013fae5a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l774_f1bfee5ad1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l775_706758f197_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l776_8a3d472d54_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l777_73013fae5a_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l777_73013fae5a_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(1.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l777_73013fae5a_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(2.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_fn_1861_c3598b6e0c(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26, value_31, value_36)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0(state, local_t2p_l909_909fbe256a_0, local_t2p_l910_a5cac83124_1, local_t2p_l911_219720eed0_2, local_t2p_l912_0f23a44815_3, local_t2p_l913_fad8ad5d81_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0, unit_a28d0c353178, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0 = True
    with state._heap.frame(state, (local_t2p_l909_909fbe256a_0, local_t2p_l910_a5cac83124_1, local_t2p_l911_219720eed0_2, local_t2p_l912_0f23a44815_3, local_t2p_l913_fad8ad5d81_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l913_fad8ad5d81_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("entries_17914")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("entries")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, value_8, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l913_fad8ad5d81_4.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("getTarget_18015")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("getTarget")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_13, value_14, value_15, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l913_fad8ad5d81_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l909_909fbe256a_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l910_a5cac83124_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l911_219720eed0_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l912_0f23a44815_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture3.get()
                        value_38 = _Cell(value_37)
                        return value_28(value_31, value_34, value_36, value_38)
                    return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359), (state, capture0, capture1, capture2, capture3,))
                value_39 = _roots.keep(value_28(value_21, value_23, value_25, value_27))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_40)
            except (_Return, _Thrown) as _stmt_error:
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
