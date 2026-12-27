# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_7806_288fa5df69 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_7806_288fa5df69(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2, local_t2p_l136_ae846fa7aa_3, local_t2p_l137_81d478ef98_4, local_t2p_l138_ca7e7b6362_5, local_t2p_l139_5521bc3a57_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_7806_288fa5df69"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_7806_288fa5df69, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_621a3ceec29a, unit_633a2436f9b6, unit_73e301235121, unit_7e146a847f0c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_c99dae8318a7, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_7806_288fa5df69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_7806_288fa5df69 = True
    with state._heap.frame(state, (local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2, local_t2p_l136_ae846fa7aa_3, local_t2p_l137_81d478ef98_4, local_t2p_l138_ca7e7b6362_5, local_t2p_l139_5521bc3a57_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("error")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l140_e536a2cffc_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("vendor_cordis_src_reflect_ts:4108")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(1.0)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                def value_18():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_18()
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_12, value_13, value_14, value_15, value_16, value_17, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l138_ca7e7b6362_5.get()
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_26], 1)
                        local_t2p_l141_870182163f_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l141_870182163f_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_22, value_24, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_35)
                if value_36:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_37 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(True)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l142_7614050236_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l142_7614050236_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l142_7614050236_39
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = "get"
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_43,))
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_42, value_45)
                                _stmt_stack[-1].append(value_46)
                                local_t2p_l143_6d81c35155_46 = value_46
                                _roots.scopes[-1].append(local_t2p_l143_6d81c35155_46)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l142_7614050236_39
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l143_6d81c35155_46
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_49, value_51)
                                _stmt_stack[-1].append(value_52)
                                local_t2p_l144_afba9a0f90_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_54 = local_t2p_l144_afba9a0f90_52
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l142_7614050236_39
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l143_6d81c35155_46
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            with _roots.heap.scope_context:
                                try:
                                    value_60 = local_t2p_l137_81d478ef98_4.get()
                                    value_61 = _Cell(value_60)
                                    value_62 = local_t2p_l138_ca7e7b6362_5.get()
                                    value_63 = _Cell(value_62)
                                    value_64 = local_t2p_l139_5521bc3a57_6.get()
                                    value_65 = _Cell(value_64)
                                    value_66 = _Vector([value_61, value_63, value_65], 3)
                                    local_t2p_l145_0cd52f4c23_66 = _roots.bind(_Cell(value_66))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_68 = _roots.keep(local_t2p_l145_0cd52f4c23_66)
                                value_69 = value_68
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_55, value_57, value_59, value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = value_71
                        raise _Return(value_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(True)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l146_e0c98ecf34_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l146_e0c98ecf34_75
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = "has"
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_79,))
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_78, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l147_f90dc91665_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l147_f90dc91665_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l146_e0c98ecf34_75
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l147_f90dc91665_82
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_85, value_87)
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l148_6d4368a803_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l148_6d4368a803_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = local_t2p_l148_6d4368a803_88
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = local_t2p_l146_e0c98ecf34_75
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = local_t2p_l147_f90dc91665_82
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    with _roots.heap.scope_context:
                        try:
                            value_96 = local_t2p_l137_81d478ef98_4.get()
                            value_97 = _Cell(value_96)
                            value_98 = local_t2p_l138_ca7e7b6362_5.get()
                            value_99 = _Cell(value_98)
                            value_100 = _Vector([value_97, value_99], 2)
                            local_t2p_l149_a3697c3e83_100 = _roots.bind(_Cell(value_100))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l149_a3697c3e83_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_91, value_93, value_95, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = value_105
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_107)
                if value_108:
                    _stmt_stack.append([])
                    try:
                        value_109 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell("getTraceable")
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("getTraceable")
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_110, value_111, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l139_5521bc3a57_6.get()
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_119 = _Cell("Reflect")
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell(True)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_119, value_120)
                                        _stmt_stack[-1].append(value_121)
                                        local_t2p_l150_e87f8ce08f_121 = value_121
                                        _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_121)
                                    with _roots.heap.statement_context:
                                        value_123 = local_t2p_l150_e87f8ce08f_121
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = "get"
                                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_125,))
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_124, value_127)
                                        _stmt_stack[-1].append(value_128)
                                        local_t2p_l151_9fc4f6207a_128 = value_128
                                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_128)
                                    with _roots.heap.statement_context:
                                        value_130 = local_t2p_l150_e87f8ce08f_121
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = local_t2p_l151_9fc4f6207a_128
                                        value_133 = _Cell(value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_131, value_133)
                                        _stmt_stack[-1].append(value_134)
                                        local_t2p_l152_3241db987f_134 = value_134
                                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_134)
                                    value_136 = local_t2p_l152_3241db987f_134
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = local_t2p_l150_e87f8ce08f_121
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = local_t2p_l151_9fc4f6207a_128
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_142 = local_t2p_l137_81d478ef98_4.get()
                                            value_143 = _Cell(value_142)
                                            value_144 = local_t2p_l138_ca7e7b6362_5.get()
                                            value_145 = _Cell(value_144)
                                            value_146 = local_t2p_l139_5521bc3a57_6.get()
                                            value_147 = _Cell(value_146)
                                            value_148 = _Vector([value_143, value_145, value_147], 3)
                                            local_t2p_l153_32630c5be0_148 = _roots.bind(_Cell(value_148))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_150 = _roots.keep(local_t2p_l153_32630c5be0_148)
                                        value_151 = value_150
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_137, value_139, value_141, value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = value_153
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _roots.keep(_Vector([value_118, value_155], 2))
                                local_t2p_l154_d6377fcd0c_156 = _roots.bind(_Cell(value_156))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l154_d6377fcd0c_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell("getTraceable")
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(True)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_114, value_116, value_160, value_161, value_162)
                        _stmt_stack[-1].append(value_163)
                        raise _Return(value_163)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_164 = local_t2p_l140_e536a2cffc_10.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("vendor_cordis_src_reflect_ts:3799")
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell("createAccessError")
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(1.0)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell("")
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(True)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(True)
                _stmt_stack[-1].append(value_171)
                def value_172():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_172()
                    return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e), (state, ))
                value_173 = _roots.keep(value_172())
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_166, value_167, value_168, value_169, value_170, value_171, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_179 = local_t2p_l138_ca7e7b6362_5.get()
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_180)
                        value_182 = value_181 + "\" without inject"
                        value_183 = "cannot get property \"" + value_182
                        value_184 = value_183
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_184,))
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _roots.keep(_Vector([value_186], 1))
                        local_t2p_l155_a896252f35_187 = _roots.bind(_Cell(value_187))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = _roots.keep(local_t2p_l155_a896252f35_187)
                    value_190 = value_189
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("createAccessError")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(True)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_176, value_178, value_191, value_192, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_165, value_195)
            except (_Return, _Thrown) as _stmt_error:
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
                value_197 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_199 = _Cell("def")
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell(False)
                                _stmt_stack[-1].append(value_200)
                                value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_199, value_200)
                                _stmt_stack[-1].append(value_201)
                                local_t2p_l156_cfe87aebb9_201 = _roots.bind(_Cell(value_201))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_203 = _Cell("defSite")
                                _stmt_stack[-1].append(value_203)
                                value_204 = _Cell(False)
                                _stmt_stack[-1].append(value_204)
                                value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_203, value_204)
                                _stmt_stack[-1].append(value_205)
                                local_t2p_l157_50fb04dc1b_205 = value_205
                                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_205)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_207 = local_t2p_l156_cfe87aebb9_201.get()
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = local_t2p_l137_81d478ef98_4.get()
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell("reflect")
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_210, value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = _Cell("props")
                                _stmt_stack[-1].append(value_214)
                                value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_213, value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = _Cell(value_215)
                                _stmt_stack[-1].append(value_216)
                                value_217 = local_t2p_l138_ca7e7b6362_5.get()
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_216, value_218)
                                _stmt_stack[-1].append(value_219)
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_208, value_220)
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_222 = local_t2p_l156_cfe87aebb9_201.get()
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = _Cell(value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223)
                                        _stmt_stack[-1].append(value_224)
                                        local_t2p_l158_d72a5b5a82_224 = value_224
                                        _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_224)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_226 = local_t2p_l158_d72a5b5a82_224
                                    value_227 = value_226.tag
                                    value_228 = value_227 == 0
                                    value_229 = value_228
                                    if not value_228:
                                        value_230 = local_t2p_l158_d72a5b5a82_224
                                        value_231 = value_230.tag
                                        value_232 = value_231 == 1
                                        value_229 = value_232
                                    if value_229:
                                        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_234)
                                        value_233 = value_234
                                    else:
                                        value_235 = local_t2p_l158_d72a5b5a82_224
                                        value_236 = _Cell(value_235)
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = _Cell("type")
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_236, value_237)
                                        _stmt_stack[-1].append(value_238)
                                        value_233 = value_238
                                    value_239 = _roots.keep(value_233)
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = "accessor"
                                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_241,))
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_240, value_243)
                                value_245 = value_244
                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_245,))
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_247)
                                if value_248:
                                    with _roots.heap.statement_context:
                                        def value_249():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_250 = local_t2p_l156_cfe87aebb9_201.get()
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = _Cell(value_250)
                                                    _stmt_stack[-1].append(value_251)
                                                    value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251)
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = _Cell(value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = _Cell("get")
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_253, value_254)
                                                    _stmt_stack[-1].append(value_255)
                                                    local_t2p_l159_6525af1b89_255 = value_255
                                                    _roots.scopes[-1].append(local_t2p_l159_6525af1b89_255)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_257 = local_t2p_l159_6525af1b89_255
                                                    value_258 = _Cell(value_257)
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = "call"
                                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_259,))
                                                    _stmt_stack[-1].append(value_260)
                                                    value_261 = _Cell(value_260)
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_258, value_261)
                                                    _stmt_stack[-1].append(value_262)
                                                    local_t2p_l160_dba3228c45_262 = value_262
                                                    _roots.scopes[-1].append(local_t2p_l160_dba3228c45_262)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_264 = local_t2p_l159_6525af1b89_255
                                                    value_265 = _Cell(value_264)
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = local_t2p_l160_dba3228c45_262
                                                    value_267 = _Cell(value_266)
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_265, value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    local_t2p_l161_56399994a4_268 = value_268
                                                    _roots.scopes[-1].append(local_t2p_l161_56399994a4_268)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_270 = local_t2p_l161_56399994a4_268
                                                value_271 = _Cell(value_270)
                                                _stmt_stack[-1].append(value_271)
                                                value_272 = local_t2p_l159_6525af1b89_255
                                                value_273 = _Cell(value_272)
                                                _stmt_stack[-1].append(value_273)
                                                value_274 = local_t2p_l160_dba3228c45_262
                                                value_275 = _Cell(value_274)
                                                _stmt_stack[-1].append(value_275)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_276 = local_t2p_l139_5521bc3a57_6.get()
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = _Cell(value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        value_278 = local_t2p_l139_5521bc3a57_6.get()
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = _Cell(value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = _Cell(value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = _Cell("symbols")
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_281, value_282, value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = _Cell(value_284)
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = _Cell("receiver")
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_285, value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = _Cell(value_287)
                                                        _stmt_stack[-1].append(value_288)
                                                        value_289 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_279, value_288)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = _Cell(value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = local_t2p_l140_e536a2cffc_10.get()
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = _Cell(value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = _Cell(value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = _roots.keep(_Vector([value_277, value_290, value_294], 3))
                                                        local_t2p_l162_8080691cd2_295 = _roots.bind(_Cell(value_295))
                                                    value_297 = _roots.keep(local_t2p_l162_8080691cd2_295)
                                                    value_298 = value_297
                                                value_299 = _Cell(value_298)
                                                _stmt_stack[-1].append(value_299)
                                                value_300 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_271, value_273, value_275, value_299)
                                                _stmt_stack[-1].append(value_300)
                                                value_301 = value_300
                                            return value_301
                                        value_302 = _roots.keep(value_249())
                                        raise _Return(value_302)
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_303 = local_t2p_l157_50fb04dc1b_205
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_305 = local_t2p_l139_5521bc3a57_6.get()
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = _Cell(value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_309)
                                        value_310 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_308, value_309, value_310)
                                        _stmt_stack[-1].append(value_311)
                                        value_312 = _Cell(value_311)
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _Cell("shadow")
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_312, value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = _Cell(value_314)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_306, value_315)
                                        _stmt_stack[-1].append(value_316)
                                        local_t2p_l163_2b47db7f96_316 = value_316
                                        _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_316)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_318 = local_t2p_l163_2b47db7f96_316
                                    value_319 = value_318.tag
                                    value_320 = value_319 == 0
                                    value_321 = value_320
                                    if not value_320:
                                        value_322 = local_t2p_l163_2b47db7f96_316
                                        value_323 = value_322.tag
                                        value_324 = value_323 == 1
                                        value_321 = value_324
                                    if value_321:
                                        value_326 = local_t2p_l139_5521bc3a57_6.get()
                                        _stmt_stack[-1].append(value_326)
                                        value_325 = value_326
                                    else:
                                        value_327 = local_t2p_l163_2b47db7f96_316
                                        value_325 = value_327
                                    value_328 = _roots.keep(value_325)
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_304, value_329)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_331 = local_t2p_l157_50fb04dc1b_205
                                value_332 = _Cell(value_331)
                                _stmt_stack[-1].append(value_332)
                                value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332)
                                _stmt_stack[-1].append(value_333)
                                value_334 = _Cell(value_333)
                                _stmt_stack[-1].append(value_334)
                                value_335 = _Cell("fiber")
                                _stmt_stack[-1].append(value_335)
                                value_336 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_334, value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = _Cell(value_336)
                                _stmt_stack[-1].append(value_337)
                                value_338 = _Cell("runtime")
                                _stmt_stack[-1].append(value_338)
                                value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_337, value_338)
                                _stmt_stack[-1].append(value_339)
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                value_341 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_340)
                                value_342 = not (value_341)
                                value_343 = value_342
                                value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_343,))
                                _stmt_stack[-1].append(value_344)
                                value_345 = _Cell(value_344)
                                _stmt_stack[-1].append(value_345)
                                value_346 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_345)
                                if value_346:
                                    with _roots.heap.statement_context:
                                        def value_347():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_348 = local_t2p_l139_5521bc3a57_6.get()
                                                    _stmt_stack[-1].append(value_348)
                                                    value_349 = _Cell(value_348)
                                                    _stmt_stack[-1].append(value_349)
                                                    value_350 = _Cell("reflect")
                                                    _stmt_stack[-1].append(value_350)
                                                    value_351 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_349, value_350)
                                                    _stmt_stack[-1].append(value_351)
                                                    local_t2p_l164_eedf7b2887_351 = value_351
                                                    _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_351)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_353 = local_t2p_l164_eedf7b2887_351
                                                    value_354 = _Cell(value_353)
                                                    _stmt_stack[-1].append(value_354)
                                                    value_355 = "get"
                                                    value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_355,))
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = _Cell(value_356)
                                                    _stmt_stack[-1].append(value_357)
                                                    value_358 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_354, value_357)
                                                    _stmt_stack[-1].append(value_358)
                                                    local_t2p_l165_e9f40e69ab_358 = value_358
                                                    _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_358)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_360 = local_t2p_l164_eedf7b2887_351
                                                    value_361 = _Cell(value_360)
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = local_t2p_l165_e9f40e69ab_358
                                                    value_363 = _Cell(value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_361, value_363)
                                                    _stmt_stack[-1].append(value_364)
                                                    local_t2p_l166_17780fbaaa_364 = value_364
                                                    _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_364)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_366 = local_t2p_l166_17780fbaaa_364
                                                value_367 = _Cell(value_366)
                                                _stmt_stack[-1].append(value_367)
                                                value_368 = local_t2p_l164_eedf7b2887_351
                                                value_369 = _Cell(value_368)
                                                _stmt_stack[-1].append(value_369)
                                                value_370 = local_t2p_l165_e9f40e69ab_358
                                                value_371 = _Cell(value_370)
                                                _stmt_stack[-1].append(value_371)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_372 = local_t2p_l138_ca7e7b6362_5.get()
                                                        value_373 = _Cell(value_372)
                                                        value_374 = False
                                                        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_374,))
                                                        value_376 = _Cell(value_375)
                                                        value_377 = _Vector([value_373, value_376], 2)
                                                        local_t2p_l167_539316a31d_377 = _roots.bind(_Cell(value_377))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_379 = _roots.keep(local_t2p_l167_539316a31d_377)
                                                    value_380 = value_379
                                                value_381 = _Cell(value_380)
                                                _stmt_stack[-1].append(value_381)
                                                value_382 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_367, value_369, value_371, value_381)
                                                _stmt_stack[-1].append(value_382)
                                                value_383 = value_382
                                            return value_383
                                        value_384 = _roots.keep(value_347())
                                        raise _Return(value_384)
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_385 = local_t2p_l139_5521bc3a57_6.get()
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = _Cell(value_385)
                                        _stmt_stack[-1].append(value_386)
                                        value_387 = _Cell("events")
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_386, value_387)
                                        _stmt_stack[-1].append(value_388)
                                        local_t2p_l168_b0cb593167_388 = value_388
                                        _roots.scopes[-1].append(local_t2p_l168_b0cb593167_388)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_390 = local_t2p_l168_b0cb593167_388
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = "waterfall"
                                        value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_392,))
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = _Cell(value_393)
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_391, value_394)
                                        _stmt_stack[-1].append(value_395)
                                        local_t2p_l169_cfb1510321_395 = value_395
                                        _roots.scopes[-1].append(local_t2p_l169_cfb1510321_395)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_397 = local_t2p_l168_b0cb593167_388
                                        value_398 = _Cell(value_397)
                                        _stmt_stack[-1].append(value_398)
                                        value_399 = local_t2p_l169_cfb1510321_395
                                        value_400 = _Cell(value_399)
                                        _stmt_stack[-1].append(value_400)
                                        value_401 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_398, value_400)
                                        _stmt_stack[-1].append(value_401)
                                        local_t2p_l170_ee05324780_401 = value_401
                                        _roots.scopes[-1].append(local_t2p_l170_ee05324780_401)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_403 = local_t2p_l170_ee05324780_401
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = local_t2p_l168_b0cb593167_388
                                    value_406 = _Cell(value_405)
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = local_t2p_l169_cfb1510321_395
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_409 = "internal/get"
                                            value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_409,))
                                            _stmt_stack[-1].append(value_410)
                                            value_411 = _Cell(value_410)
                                            _stmt_stack[-1].append(value_411)
                                            value_412 = local_t2p_l139_5521bc3a57_6.get()
                                            _stmt_stack[-1].append(value_412)
                                            value_413 = _Cell(value_412)
                                            _stmt_stack[-1].append(value_413)
                                            value_414 = local_t2p_l138_ca7e7b6362_5.get()
                                            _stmt_stack[-1].append(value_414)
                                            value_415 = _Cell(value_414)
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = local_t2p_l140_e536a2cffc_10.get()
                                            _stmt_stack[-1].append(value_416)
                                            value_417 = _Cell(value_416)
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                                            _stmt_stack[-1].append(value_418)
                                            value_419 = _Cell(value_418)
                                            _stmt_stack[-1].append(value_419)
                                            value_420 = _Cell("")
                                            _stmt_stack[-1].append(value_420)
                                            value_421 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = _Cell("")
                                            _stmt_stack[-1].append(value_422)
                                            value_423 = _Cell(False)
                                            _stmt_stack[-1].append(value_423)
                                            value_424 = _Cell(True)
                                            _stmt_stack[-1].append(value_424)
                                            value_425 = local_t2p_l133_93c8fd8dd5_0.get()
                                            _stmt_stack[-1].append(value_425)
                                            value_426 = _Cell(value_425)
                                            _stmt_stack[-1].append(value_426)
                                            value_427 = local_t2p_l138_ca7e7b6362_5.get()
                                            _stmt_stack[-1].append(value_427)
                                            value_428 = _Cell(value_427)
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = local_t2p_l139_5521bc3a57_6.get()
                                            _stmt_stack[-1].append(value_429)
                                            value_430 = _Cell(value_429)
                                            _stmt_stack[-1].append(value_430)
                                            value_431 = local_t2p_l140_e536a2cffc_10.get()
                                            _stmt_stack[-1].append(value_431)
                                            value_432 = _Cell(value_431)
                                            _stmt_stack[-1].append(value_432)
                                            value_433 = local_t2p_l157_50fb04dc1b_205
                                            value_434 = _Cell(value_433)
                                            _stmt_stack[-1].append(value_434)
                                            def value_435(capture0, capture1, capture2, capture3, capture4):
                                                def invoke(argument5, argument6, argument7, argument8):
                                                    return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                                def clone():
                                                    value_436 = capture0.get()
                                                    value_437 = _Cell(value_436)
                                                    value_438 = capture1.get()
                                                    value_439 = _storage._copy_1aae260824799b(value_438, True)
                                                    value_440 = _Cell(value_439)
                                                    value_441 = capture2.get()
                                                    value_442 = _storage._copy_1aae260824799b(value_441, True)
                                                    value_443 = _Cell(value_442)
                                                    value_444 = capture3.get()
                                                    value_445 = _Cell(value_444)
                                                    value_446 = capture4.get()
                                                    value_447 = _Cell(value_446)
                                                    return value_435(value_437, value_440, value_443, value_445, value_447)
                                                return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c), (state, capture0, capture1, capture2, capture3, capture4,))
                                            value_448 = _roots.keep(value_435(value_426, value_428, value_430, value_432, value_434))
                                            value_449 = _Cell(value_448)
                                            _stmt_stack[-1].append(value_449)
                                            value_450 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_420, value_421, value_422, value_423, value_424, value_449)
                                            _stmt_stack[-1].append(value_450)
                                            value_451 = _Cell(value_450)
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = _roots.keep(_Vector([value_411, value_413, value_415, value_419, value_451], 5))
                                            local_t2p_l171_a234491217_452 = _roots.bind(_Cell(value_452))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_454 = _roots.keep(local_t2p_l171_a234491217_452)
                                        value_455 = value_454
                                    value_456 = _Cell(value_455)
                                    _stmt_stack[-1].append(value_456)
                                    value_457 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_404, value_406, value_408, value_456)
                                    _stmt_stack[-1].append(value_457)
                                    value_458 = value_457
                                raise _Return(value_458)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_198:
                        if value_198.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l172_329f1406cf_458 = _roots.bind(_Cell(value_198.value))
                                _stmt_stack.append([])
                                try:
                                    value_460 = local_t2p_l172_329f1406cf_458.get()
                                    _stmt_stack[-1].append(value_460)
                                    value_461 = _Cell(value_460)
                                    _stmt_stack[-1].append(value_461)
                                    value_462 = local_t2p_l140_e536a2cffc_10.get()
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = _Cell(value_462)
                                    _stmt_stack[-1].append(value_463)
                                    value_464 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_463)
                                    _stmt_stack[-1].append(value_464)
                                    value_465 = _Cell(value_464)
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_461, value_465)
                                    value_467 = value_466
                                    value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_467,))
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = _Cell(value_468)
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_469)
                                    if value_470:
                                        value_472 = _Cell("vendor_cordis_src_reflect_ts:3460")
                                        _stmt_stack[-1].append(value_472)
                                        value_473 = _Cell("enhanceAccessError")
                                        _stmt_stack[-1].append(value_473)
                                        value_474 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_474)
                                        value_475 = _Cell("")
                                        _stmt_stack[-1].append(value_475)
                                        value_476 = _Cell(True)
                                        _stmt_stack[-1].append(value_476)
                                        value_477 = _Cell(True)
                                        _stmt_stack[-1].append(value_477)
                                        def value_478():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_478()
                                            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b), (state, ))
                                        value_479 = _roots.keep(value_478())
                                        value_480 = _Cell(value_479)
                                        _stmt_stack[-1].append(value_480)
                                        value_481 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_472, value_473, value_474, value_475, value_476, value_477, value_480)
                                        _stmt_stack[-1].append(value_481)
                                        value_482 = _Cell(value_481)
                                        _stmt_stack[-1].append(value_482)
                                        value_483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_483)
                                        value_484 = _Cell(value_483)
                                        _stmt_stack[-1].append(value_484)
                                        def value_485():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_486 = local_t2p_l172_329f1406cf_458.get()
                                                    value_487 = _Cell(value_486)
                                                    value_488 = _Vector([value_487], 1)
                                                    local_t2p_l173_06567c6827_488 = _roots.bind(_Cell(value_488))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_490 = _roots.keep(local_t2p_l173_06567c6827_488)
                                                value_491 = value_490
                                            return value_491
                                        value_492 = _roots.keep(value_485())
                                        value_493 = _Cell(value_492)
                                        _stmt_stack[-1].append(value_493)
                                        value_494 = _Cell("enhanceAccessError")
                                        _stmt_stack[-1].append(value_494)
                                        value_495 = _Cell(True)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_482, value_484, value_493, value_494, value_495)
                                        _stmt_stack[-1].append(value_496)
                                        value_471 = value_496
                                    else:
                                        value_497 = local_t2p_l172_329f1406cf_458.get()
                                        _stmt_stack[-1].append(value_497)
                                        value_471 = value_497
                                    raise _Thrown("_exception_1aae260824799b", value_471, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_198:
                    value_197 = value_198
                if not isinstance(value_197, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_197):
                            pass
                    except BaseException as value_198:
                        value_197 = value_198
                if value_197 is not None:
                    raise value_197
            _stmt_stack.append([])
            try:
                value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_498)
                raise _Return(value_498)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9676_d3cbd710c3 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_9676_d3cbd710c3(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l185_cf50a3ed13_6, local_t2p_l186_9ff616a9ae_7):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_9676_d3cbd710c3"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9676_d3cbd710c3, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9676_d3cbd710c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9676_d3cbd710c3 = True
    with state._heap.frame(state, (local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, local_t2p_l185_cf50a3ed13_6, local_t2p_l186_9ff616a9ae_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l182_cadb927072_3.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("reflect")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l187_a8ac76b31e_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l187_a8ac76b31e_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "set"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l188_42f5e9db0d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l187_a8ac76b31e_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l188_42f5e9db0d_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l189_8a5c294126_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l189_8a5c294126_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l189_8a5c294126_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l187_a8ac76b31e_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l188_42f5e9db0d_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l180_1b5db7117d_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l181_d33c509333_2.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l183_c8ce4b4dfb_4.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_34, value_36, value_40], 3))
                            local_t2p_l190_f685e4f0ec_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l190_f685e4f0ec_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_28, value_30, value_32, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_90_b9df35ee30 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_90_b9df35ee30(state, local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2, local_t2p_l234_99f8724dff_3, local_t2p_l235_26c22d455c_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_90_b9df35ee30"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_90_b9df35ee30, unit_8bbb157562b1, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_90_b9df35ee30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_90_b9df35ee30 = True
    with state._heap.frame(state, (local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2, local_t2p_l234_99f8724dff_3, local_t2p_l235_26c22d455c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l231_a364d5672e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l235_26c22d455c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l232_30d45adcf1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l233_e0ea624ee3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l235_26c22d455c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l235_26c22d455c_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l235_26c22d455c_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l235_26c22d455c_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(3.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_fn_9012_c03c4066b8(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28, value_33)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_e9c931e89a = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_15_e9c931e89a(state, local_t2p_l593_49880a0aff_0, local_t2p_l594_2eb9e74e20_1, local_t2p_l595_702cd2a90c_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_15_e9c931e89a"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_e9c931e89a, unit_8bbb157562b1, unit_c99dae8318a7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_e9c931e89a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_e9c931e89a = True
    with state._heap.frame(state, (local_t2p_l593_49880a0aff_0, local_t2p_l594_2eb9e74e20_1, local_t2p_l595_702cd2a90c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l593_49880a0aff_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l594_2eb9e74e20_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l595_702cd2a90c_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l595_702cd2a90c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_method__0193ddc2e9(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_export__21f92a00e0 = False
def fn_vendor_cordis_src_reflect_ts_t2p_export__21f92a00e0(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_export__21f92a00e0"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__21f92a00e0, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__21f92a00e0:
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__21f92a00e0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_reflect_ts_ReflectServ_86ef75483a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
