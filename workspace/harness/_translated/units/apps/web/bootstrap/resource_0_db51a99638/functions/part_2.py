# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_fn_848____08f4157965 = False
def fn_resource_0_mjs_t2p_fn_848____08f4157965(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, local_t2p_l74_dfd2936577_4, local_t2p_l75_8904cfc5f1_5, local_t2p_l76_7abea40ec6_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_848____08f4157965"
    global _linked_fn_resource_0_mjs_t2p_fn_848____08f4157965, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_848____08f4157965:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_848____08f4157965 = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, local_t2p_l74_dfd2936577_4, local_t2p_l75_8904cfc5f1_5, local_t2p_l76_7abea40ec6_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l71_410ee583b3_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("factories")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l77_93acd82ba8_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l77_93acd82ba8_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "has"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l78_74f2c69a00_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l77_93acd82ba8_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l78_74f2c69a00_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l79_e582939d8a_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l79_e582939d8a_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l79_e582939d8a_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l77_93acd82ba8_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l78_74f2c69a00_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l72_8a8b358134_2.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l80_57d75c6e32_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l80_57d75c6e32_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_41)
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = _Cell("Error")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(True)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_47 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(True)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_47, value_48)
                                        _stmt_stack[-1].append(value_49)
                                        local_t2p_l81_ac80d6242e_49 = value_49
                                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_49)
                                    with _roots.heap.statement_context:
                                        value_51 = local_t2p_l81_ac80d6242e_49
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = "stringify"
                                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_53,))
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_52, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        local_t2p_l82_620cd159b2_56 = value_56
                                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_56)
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l81_ac80d6242e_49
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = local_t2p_l82_620cd159b2_56
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_59, value_61)
                                        _stmt_stack[-1].append(value_62)
                                        local_t2p_l83_8862fa430a_62 = value_62
                                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_62)
                                    value_64 = local_t2p_l83_8862fa430a_62
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l81_ac80d6242e_49
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l82_620cd159b2_56
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_70 = local_t2p_l72_8a8b358134_2.get()
                                            value_71 = _Cell(value_70)
                                            value_72 = _Vector([value_71], 1)
                                            local_t2p_l84_b80febd6a6_72 = _roots.bind(_Cell(value_72))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_74 = _roots.keep(local_t2p_l84_b80febd6a6_72)
                                        value_75 = value_74
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_65, value_67, value_69, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = value_77
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_79)
                                value_81 = value_80 + " is already registered"
                                value_82 = "script-realms: provider " + value_81
                                value_83 = value_82
                                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_83,))
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _roots.keep(_Vector([value_85], 1))
                                local_t2p_l85_d19e62c43f_86 = _roots.bind(_Cell(value_86))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l85_d19e62c43f_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_46, value_90)
                        _stmt_stack[-1].append(value_91)
                        raise _Thrown("_exception_1aae260824799b", value_91, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_92 = local_t2p_l71_410ee583b3_1.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("factories")
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_93, value_94)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l86_e42fdd540d_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l86_e42fdd540d_95
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = "set"
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_99,))
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_98, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l87_b8501ed3b0_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l86_e42fdd540d_95
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l87_b8501ed3b0_102
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_105, value_107)
                        _stmt_stack[-1].append(value_108)
                        local_t2p_l88_53a4f681e3_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = local_t2p_l88_53a4f681e3_108
                    value_111 = _Cell(value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = local_t2p_l86_e42fdd540d_95
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = local_t2p_l87_b8501ed3b0_102
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    with _roots.heap.scope_context:
                        try:
                            value_116 = local_t2p_l72_8a8b358134_2.get()
                            value_117 = _Cell(value_116)
                            value_118 = local_t2p_l73_0c46b7f83c_3.get()
                            value_119 = _Cell(value_118)
                            value_120 = _Vector([value_117, value_119], 2)
                            local_t2p_l89_8ab40717a2_120 = _roots.bind(_Cell(value_120))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_122 = _roots.keep(local_t2p_l89_8ab40717a2_120)
                        value_123 = value_122
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_111, value_113, value_115, value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = value_125
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_127 = _Cell("")
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(0.0)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("()=>{this.factories.delete(name)}")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(False)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(True)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l72_8a8b358134_2.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                def value_138(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_1009____cfb4940236(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_139 = capture0.get()
                        value_140 = _Cell(value_139)
                        value_141 = capture1.get()
                        value_142 = _storage._copy_1aae260824799b(value_141, True)
                        value_143 = _Cell(value_142)
                        value_144 = capture2.get()
                        value_145 = _storage._copy_1aae260824799b(value_144, True)
                        value_146 = _Cell(value_145)
                        return value_138(value_140, value_143, value_146)
                    return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_1009____cfb4940236, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_1009____cfb4940236), (state, capture0, capture1, capture2,))
                value_147 = _roots.keep(value_138(value_133, value_135, value_137))
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_127, value_128, value_129, value_130, value_131, value_148)
                _stmt_stack[-1].append(value_149)
                raise _Return(value_149)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_150)
                raise _Return(value_150)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17 = False
def fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17, unit_508c2b477129, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_1100_1359_1388__569ba06f17 = True
    with state._heap.frame(state, (local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l130_57da4bd172_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l130_57da4bd172_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l127_ca7e0756c7_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l128_3a025aedb1_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l129_56603719a4_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_508c2b477129.fn_resource_0_mjs_t2p_async_1100_1352_1388__ed5b9afabf(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _Cell(value_22)
                        return value_17(value_19, value_21, value_23)
                    return _Function(unit_508c2b477129.fn_resource_0_mjs_t2p_async_1100_1352_1388__ed5b9afabf, invoke, clone, state._function_code(unit_508c2b477129.fn_resource_0_mjs_t2p_async_1100_1352_1388__ed5b9afabf), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_17(value_12, value_14, value_16))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_6, value_10, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5939_5990__d0824214ad = False
def fn_resource_0_mjs_t2p_async_5497_5939_5990__d0824214ad(state, local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5939_5990__d0824214ad"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5939_5990__d0824214ad, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5939_5990__d0824214ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_5497_5939_5990__d0824214ad = True
    with state._heap.frame(state, (local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l364_986e6144f4_3.get()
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
                    try:
                        value_11 = "initial iframe document is unavailable"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l365_dc11485d25_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l365_dc11485d25_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_10, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l364_986e6144f4_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l361_5f6d7b4964_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l362_879b73cb89_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l363_609a962c3d_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_5497_5933_5991__7e8fc2e9cf(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        return value_30(value_32, value_34, value_36)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_5497_5933_5991__7e8fc2e9cf, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_5497_5933_5991__7e8fc2e9cf), (state, capture0, capture1, capture2,))
                value_37 = _roots.keep(value_30(value_25, value_27, value_29))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4 = False
def fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4(state, local_t2p_l641_85da2fe7a1_0, local_t2p_l642_998f1173c8_1, local_t2p_l643_9b82357b6d_2, local_t2p_l644_1fb6468999_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e8a5ae1c6959, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2516_2564__233d15a1b4 = True
    with state._heap.frame(state, (local_t2p_l641_85da2fe7a1_0, local_t2p_l642_998f1173c8_1, local_t2p_l643_9b82357b6d_2, local_t2p_l644_1fb6468999_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l644_1fb6468999_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l643_9b82357b6d_2.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l645_e74e9d1d11_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l645_e74e9d1d11_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "has"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l646_9f9576e58c_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l646_9f9576e58c_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l645_e74e9d1d11_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l646_9f9576e58c_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l647_f7fab69391_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l647_f7fab69391_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l647_f7fab69391_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l645_e74e9d1d11_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l646_9f9576e58c_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l644_1fb6468999_3.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("name_2497")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _roots.keep(_Vector([value_34], 1))
                                    local_t2p_l648_ad779565a6_35 = _roots.bind(_Cell(value_35))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = _roots.keep(local_t2p_l648_ad779565a6_35)
                                value_38 = value_37
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = value_40
                        local_t2p_l649_05842a0753_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l649_05842a0753_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l649_05842a0753_41
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_44)
                    if value_45:
                        value_47 = local_t2p_l649_05842a0753_41
                        value_46 = value_47
                    else:
                        value_48 = local_t2p_l644_1fb6468999_3.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("window")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l644_1fb6468999_3.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("name_2497")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_56, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_59)
                        value_61 = value_60
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_380561____ac2c8b0513(state, value_54, value_63)
                        value_65 = value_64
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        value_46 = value_66
                    value_67 = _roots.keep(value_46)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l644_1fb6468999_3.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l641_85da2fe7a1_0.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l642_998f1173c8_1.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l643_9b82357b6d_2.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                def value_78(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_79 = capture0.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture1.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture2.get()
                        value_84 = _Cell(value_83)
                        return value_78(value_80, value_82, value_84)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2513_2646__93af1624b4), (state, capture0, capture1, capture2,))
                value_85 = _roots.keep(value_78(value_73, value_75, value_77))
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_71, value_86)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2505_2512__89b5666cfc = False
def fn_resource_0_mjs_t2p_async_2401_2505_2512__89b5666cfc(state, local_t2p_l682_ba80ab6d2f_0, local_t2p_l683_80b808841d_1, local_t2p_l684_6b13b4dad6_2, local_t2p_l685_bed57af6b0_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2505_2512__89b5666cfc"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2505_2512__89b5666cfc, unit_4c2ce7d21b60, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2505_2512__89b5666cfc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2505_2512__89b5666cfc = True
    with state._heap.frame(state, (local_t2p_l682_ba80ab6d2f_0, local_t2p_l683_80b808841d_1, local_t2p_l684_6b13b4dad6_2, local_t2p_l685_bed57af6b0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l685_bed57af6b0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l685_bed57af6b0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("entries_2454")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l685_bed57af6b0_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l682_ba80ab6d2f_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l683_80b808841d_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l684_6b13b4dad6_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_2401_2487_2646__d446f816b4(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_2401_2487_2646__d446f816b4, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_2401_2487_2646__d446f816b4), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_fn_3859____a367b5c02c = False
def fn_resource_0_mjs_t2p_fn_3859____a367b5c02c(state, local_t2p_l829_99e41982d7_0, local_t2p_l830_503ec3ddf1_1, local_t2p_l831_ccd751c3fb_2, local_t2p_l832_11000a4a39_3, local_t2p_l833_1647a4a6e9_4, local_t2p_l834_20f6b72b5c_5, local_t2p_l835_11a38ffe53_6, local_t2p_l836_70b0063153_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_3859____a367b5c02c"
    global _linked_fn_resource_0_mjs_t2p_fn_3859____a367b5c02c, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_3859____a367b5c02c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_3859____a367b5c02c = True
    with state._heap.frame(state, (local_t2p_l829_99e41982d7_0, local_t2p_l830_503ec3ddf1_1, local_t2p_l831_ccd751c3fb_2, local_t2p_l832_11000a4a39_3, local_t2p_l833_1647a4a6e9_4, local_t2p_l834_20f6b72b5c_5, local_t2p_l835_11a38ffe53_6, local_t2p_l836_70b0063153_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l836_70b0063153_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("filename")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l831_ccd751c3fb_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_13, value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_21)
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l832_11000a4a39_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_29 = local_t2p_l830_503ec3ddf1_1.get()
                                        local_t2p_l837_b176fe1916_29 = value_29
                                        _roots.scopes[-1].append(local_t2p_l837_b176fe1916_29)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_31 = local_t2p_l837_b176fe1916_29
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = "executionError"
                                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_33,))
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_32, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        local_t2p_l838_d87e7a1018_36 = value_36
                                        _roots.scopes[-1].append(local_t2p_l838_d87e7a1018_36)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_38 = local_t2p_l837_b176fe1916_29
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = local_t2p_l838_d87e7a1018_36
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_39, value_41)
                                        _stmt_stack[-1].append(value_42)
                                        local_t2p_l839_a396722b54_42 = value_42
                                        _roots.scopes[-1].append(local_t2p_l839_a396722b54_42)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_44 = local_t2p_l839_a396722b54_42
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l837_b176fe1916_29
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l838_d87e7a1018_36
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_50 = local_t2p_l831_ccd751c3fb_2.get()
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _Cell(value_52)
                                            _stmt_stack[-1].append(value_53)
                                            def value_54():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_55 = local_t2p_l836_70b0063153_7.get()
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _Cell(value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = _Cell("error")
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_56, value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        local_t2p_l840_306f836722_58 = value_58
                                                        _roots.scopes[-1].append(local_t2p_l840_306f836722_58)
                                                    value_60 = local_t2p_l840_306f836722_58
                                                    value_61 = value_60.tag
                                                    value_62 = value_61 == 0
                                                    value_63 = value_62
                                                    if not value_62:
                                                        value_64 = local_t2p_l840_306f836722_58
                                                        value_65 = value_64.tag
                                                        value_66 = value_65 == 1
                                                        value_63 = value_66
                                                    if value_63:
                                                        value_68 = local_t2p_l836_70b0063153_7.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell("message")
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_69, value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_67 = value_71
                                                    else:
                                                        value_72 = local_t2p_l840_306f836722_58
                                                        value_67 = value_72
                                                    value_73 = _roots.keep(value_67)
                                                return value_73
                                            value_74 = _roots.keep(value_54())
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _roots.keep(_Vector([value_53, value_75], 2))
                                            local_t2p_l841_64d3f155f0_76 = _roots.bind(_Cell(value_76))
                                        value_78 = _roots.keep(local_t2p_l841_64d3f155f0_76)
                                        value_79 = value_78
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_45, value_47, value_49, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = value_81
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _roots.keep(_Vector([value_83], 1))
                                local_t2p_l842_6642327029_84 = _roots.bind(_Cell(value_84))
                            value_86 = _roots.keep(local_t2p_l842_6642327029_84)
                            value_87 = value_86
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("finish")
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(True)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_26, value_28, value_88, value_89, value_90)
                        _stmt_stack[-1].append(value_91)
                else:
                    pass
            try:
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_92)
                return value_92
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_3859____be6a8beee2 = False
def fn_resource_0_mjs_t2p_call_3859____be6a8beee2(state, local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1, local_t2p_l845_203952d32f_2, local_t2p_l846_4f06959680_3, local_t2p_l847_6e7a22aa7c_4, local_t2p_l848_a567c30fd7_5, local_t2p_l849_f06c4e3c00_6, local_t2p_l850_0b696ecda2_7):
    "Generated function: fn_resource_0_mjs_t2p_call_3859____be6a8beee2"
    global _linked_fn_resource_0_mjs_t2p_call_3859____be6a8beee2, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_3859____be6a8beee2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_3859____be6a8beee2 = True
    with state._heap.frame(state, (local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1, local_t2p_l845_203952d32f_2, local_t2p_l846_4f06959680_3, local_t2p_l847_6e7a22aa7c_4, local_t2p_l848_a567c30fd7_5, local_t2p_l849_f06c4e3c00_6, local_t2p_l850_0b696ecda2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l843_fa5e63dcb0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l844_629c53ca5e_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l845_203952d32f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l846_4f06959680_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l850_0b696ecda2_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l847_6e7a22aa7c_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l848_a567c30fd7_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l850_0b696ecda2_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_resource_0_mjs_t2p_fn_3859____a367b5c02c(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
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

_linked_fn_resource_0_mjs_t2p_fn_3331____65b0ce5ae0 = False
def fn_resource_0_mjs_t2p_fn_3331____65b0ce5ae0(state, local_t2p_l873_0f0d041dcc_0, local_t2p_l874_6b05b47c9c_1, local_t2p_l875_a1e9e482e6_2, local_t2p_l876_47a0f54ff9_3, local_t2p_l877_419d30831f_4, local_t2p_l878_8a378dbd45_5, local_t2p_l879_00509f165a_6, local_t2p_l880_52670afae0_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_3331____65b0ce5ae0"
    global _linked_fn_resource_0_mjs_t2p_fn_3331____65b0ce5ae0, unit_05b0e11c6767, unit_0f7ae018257e, unit_36522bb3f655, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_3331____65b0ce5ae0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_3331____65b0ce5ae0 = True
    with state._heap.frame(state, (local_t2p_l873_0f0d041dcc_0, local_t2p_l874_6b05b47c9c_1, local_t2p_l875_a1e9e482e6_2, local_t2p_l876_47a0f54ff9_3, local_t2p_l877_419d30831f_4, local_t2p_l878_8a378dbd45_5, local_t2p_l879_00509f165a_6, local_t2p_l880_52670afae0_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("element")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l881_b4a7eb71be_11 = value_11
                _roots.scopes[-1].append(local_t2p_l881_b4a7eb71be_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("settled")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l882_9d551eadc5_15 = value_15
                _roots.scopes[-1].append(local_t2p_l882_9d551eadc5_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("finish")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l883_04753322ef_19 = value_19
                _roots.scopes[-1].append(local_t2p_l883_04753322ef_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("onLoad")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l884_c044311f5f_23 = value_23
                _roots.scopes[-1].append(local_t2p_l884_c044311f5f_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("onError")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l885_4a798794b6_27 = value_27
                _roots.scopes[-1].append(local_t2p_l885_4a798794b6_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = _Cell("onExecutionError")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l886_1e2d09f06c_31 = value_31
                _roots.scopes[-1].append(local_t2p_l886_1e2d09f06c_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = _Cell("cancel")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l887_cde8f3ad78_35 = value_35
                _roots.scopes[-1].append(local_t2p_l887_cde8f3ad78_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l881_b4a7eb71be_11
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l874_6b05b47c9c_1.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("document")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l888_2e85d73c00_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l888_2e85d73c00_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l888_2e85d73c00_42
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = "createElement"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_46,))
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_45, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l889_49782b2e23_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l889_49782b2e23_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l888_2e85d73c00_42
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l889_49782b2e23_49
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_52, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l890_81eec5714b_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l890_81eec5714b_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = local_t2p_l890_81eec5714b_55
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l888_2e85d73c00_42
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l889_49782b2e23_49
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    with _roots.heap.scope_context:
                        try:
                            value_63 = "script"
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_63,))
                            value_65 = _Cell(value_64)
                            value_66 = _Vector([value_65], 1)
                            local_t2p_l891_d1382abcb2_66 = _roots.bind(_Cell(value_66))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l891_d1382abcb2_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_58, value_60, value_62, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_75 = local_t2p_l881_b4a7eb71be_11
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l892_9fa616feda_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l892_9fa616feda_77)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_79 = "async"
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_79,))
                        local_t2p_l893_e4f1de5e53_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l893_e4f1de5e53_80)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_82 = True
                            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_82,))
                            local_t2p_l894_2801a66eb1_83 = value_83
                            _roots.scopes[-1].append(local_t2p_l894_2801a66eb1_83)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_85 = local_t2p_l892_9fa616feda_77
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l893_e4f1de5e53_80
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l894_2801a66eb1_83
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_86, value_88, value_90, value_91)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_93 = local_t2p_l894_2801a66eb1_83
                        value_94 = value_93
                    value_95 = _roots.keep(value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_96 = local_t2p_l881_b4a7eb71be_11
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l895_a5e669fba9_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l895_a5e669fba9_98)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_100 = "src"
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_100,))
                        local_t2p_l896_cb333022e9_101 = value_101
                        _roots.scopes[-1].append(local_t2p_l896_cb333022e9_101)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_103 = local_t2p_l875_a1e9e482e6_2.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                            _stmt_stack[-1].append(value_105)
                            local_t2p_l897_3dd52b6d85_105 = value_105
                            _roots.scopes[-1].append(local_t2p_l897_3dd52b6d85_105)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_107 = local_t2p_l895_a5e669fba9_98
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l896_cb333022e9_101
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l897_3dd52b6d85_105
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_108, value_110, value_112, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = local_t2p_l897_3dd52b6d85_105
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
                value_118 = local_t2p_l882_9d551eadc5_15
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = False
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_120,))
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_124 = local_t2p_l883_04753322ef_19
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell("finish")
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(1.0)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("error=>{if(settled)return;settled=true;this.pending.delete(cancel);element.removeEventListener(`load`,onLoad);element.removeEventListener(`error`,onError);this.window.removeEventListener(`error`,onExecutionError);element.remove();if(error===void 0)resolve();else reject(error)}")
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(False)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(True)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l873_0f0d041dcc_0.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l874_6b05b47c9c_1.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l879_00509f165a_6.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l880_52670afae0_7.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l881_b4a7eb71be_11
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l882_9d551eadc5_15
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l884_c044311f5f_23
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l885_4a798794b6_27
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l886_1e2d09f06c_31
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = local_t2p_l887_cde8f3ad78_35
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                def value_151(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
                    def invoke(argument10, argument11, argument12, argument13):
                        return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_3468____040caac560(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, _Cell(argument10), _Cell(argument11), _Cell(argument12), _Cell(argument13))
                    def clone():
                        value_152 = capture0.get()
                        value_153 = _Cell(value_152)
                        value_154 = capture1.get()
                        value_155 = _storage._copy_1aae260824799b(value_154, True)
                        value_156 = _Cell(value_155)
                        value_157 = capture2.get()
                        value_158 = _storage._copy_1aae260824799b(value_157, True)
                        value_159 = _Cell(value_158)
                        value_160 = capture3.get()
                        value_161 = _storage._copy_1aae260824799b(value_160, True)
                        value_162 = _Cell(value_161)
                        value_163 = capture4.get()
                        value_164 = _Cell(value_163)
                        value_165 = capture5.get()
                        value_166 = _Cell(value_165)
                        value_167 = capture6.get()
                        value_168 = _Cell(value_167)
                        value_169 = capture7.get()
                        value_170 = _Cell(value_169)
                        value_171 = capture8.get()
                        value_172 = _Cell(value_171)
                        value_173 = capture9.get()
                        value_174 = _Cell(value_173)
                        return value_151(value_153, value_156, value_159, value_162, value_164, value_166, value_168, value_170, value_172, value_174)
                    return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_3468____040caac560, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_3468____040caac560), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
                value_175 = _roots.keep(value_151(value_132, value_134, value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150))
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_126, value_127, value_128, value_129, value_130, value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_125, value_178)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_180 = local_t2p_l884_c044311f5f_23
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("onLoad")
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(0.0)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("()=>{finish()}")
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(False)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(True)
                _stmt_stack[-1].append(value_186)
                value_187 = local_t2p_l873_0f0d041dcc_0.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l883_04753322ef_19
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                def value_191(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_3759____3d667a54f8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_192 = capture0.get()
                        value_193 = _Cell(value_192)
                        value_194 = capture1.get()
                        value_195 = _Cell(value_194)
                        return value_191(value_193, value_195)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_3759____3d667a54f8, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_3759____3d667a54f8), (state, capture0, capture1,))
                value_196 = _roots.keep(value_191(value_188, value_190))
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_182, value_183, value_184, value_185, value_186, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_199)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_201 = local_t2p_l885_4a798794b6_27
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("onError")
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(1.0)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("event=>{finish(this.executionError(url,event))}")
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(False)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(True)
                _stmt_stack[-1].append(value_207)
                value_208 = local_t2p_l873_0f0d041dcc_0.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l874_6b05b47c9c_1.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = local_t2p_l875_a1e9e482e6_2.get()
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = local_t2p_l883_04753322ef_19
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                def value_216(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_217 = capture0.get()
                        value_218 = _Cell(value_217)
                        value_219 = capture1.get()
                        value_220 = _storage._copy_1aae260824799b(value_219, True)
                        value_221 = _Cell(value_220)
                        value_222 = capture2.get()
                        value_223 = _Cell(value_222)
                        value_224 = capture3.get()
                        value_225 = _Cell(value_224)
                        return value_216(value_218, value_221, value_223, value_225)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9), (state, capture0, capture1, capture2, capture3,))
                value_226 = _roots.keep(value_216(value_209, value_211, value_213, value_215))
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_203, value_204, value_205, value_206, value_207, value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_229)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_231 = local_t2p_l886_1e2d09f06c_31
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell("onExecutionError")
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(1.0)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("event=>{if(event.filename===url)finish(this.executionError(url,event.error??event.message))}")
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(False)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(True)
                _stmt_stack[-1].append(value_237)
                value_238 = local_t2p_l873_0f0d041dcc_0.get()
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = local_t2p_l874_6b05b47c9c_1.get()
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = local_t2p_l875_a1e9e482e6_2.get()
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = local_t2p_l883_04753322ef_19
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                def value_246(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_resource_0_mjs_t2p_call_3859____be6a8beee2(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_247 = capture0.get()
                        value_248 = _Cell(value_247)
                        value_249 = capture1.get()
                        value_250 = _storage._copy_1aae260824799b(value_249, True)
                        value_251 = _Cell(value_250)
                        value_252 = capture2.get()
                        value_253 = _Cell(value_252)
                        value_254 = capture3.get()
                        value_255 = _Cell(value_254)
                        return value_246(value_248, value_251, value_253, value_255)
                    return _Function(fn_resource_0_mjs_t2p_call_3859____be6a8beee2, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_3859____be6a8beee2), (state, capture0, capture1, capture2, capture3,))
                value_256 = _roots.keep(value_246(value_239, value_241, value_243, value_245))
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_233, value_234, value_235, value_236, value_237, value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_232, value_259)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_261 = local_t2p_l887_cde8f3ad78_35
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell("cancel")
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(0.0)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell("()=>{finish(this.executionError(url,this.options.signal.reason??new Error(`ScriptRealm disposed`)))}")
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(False)
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(True)
                _stmt_stack[-1].append(value_267)
                value_268 = local_t2p_l873_0f0d041dcc_0.get()
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = local_t2p_l874_6b05b47c9c_1.get()
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = local_t2p_l875_a1e9e482e6_2.get()
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = local_t2p_l883_04753322ef_19
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                def value_276(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_3965____4f4a225c5b(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_277 = capture0.get()
                        value_278 = _Cell(value_277)
                        value_279 = capture1.get()
                        value_280 = _storage._copy_1aae260824799b(value_279, True)
                        value_281 = _Cell(value_280)
                        value_282 = capture2.get()
                        value_283 = _Cell(value_282)
                        value_284 = capture3.get()
                        value_285 = _Cell(value_284)
                        return value_276(value_278, value_281, value_283, value_285)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_3965____4f4a225c5b, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_3965____4f4a225c5b), (state, capture0, capture1, capture2, capture3,))
                value_286 = _roots.keep(value_276(value_269, value_271, value_273, value_275))
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_263, value_264, value_265, value_266, value_267, value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_262, value_289)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_291 = local_t2p_l881_b4a7eb71be_11
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_292)
                        _stmt_stack[-1].append(value_293)
                        local_t2p_l898_3a443874b5_293 = value_293
                        _roots.scopes[-1].append(local_t2p_l898_3a443874b5_293)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_295 = local_t2p_l898_3a443874b5_293
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = "addEventListener"
                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_297,))
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_296, value_299)
                        _stmt_stack[-1].append(value_300)
                        local_t2p_l899_4fde799f57_300 = value_300
                        _roots.scopes[-1].append(local_t2p_l899_4fde799f57_300)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l898_3a443874b5_293
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = local_t2p_l899_4fde799f57_300
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_303, value_305)
                        _stmt_stack[-1].append(value_306)
                        local_t2p_l900_89fe1ccc52_306 = value_306
                        _roots.scopes[-1].append(local_t2p_l900_89fe1ccc52_306)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_308 = local_t2p_l900_89fe1ccc52_306
                    value_309 = _Cell(value_308)
                    _stmt_stack[-1].append(value_309)
                    value_310 = local_t2p_l898_3a443874b5_293
                    value_311 = _Cell(value_310)
                    _stmt_stack[-1].append(value_311)
                    value_312 = local_t2p_l899_4fde799f57_300
                    value_313 = _Cell(value_312)
                    _stmt_stack[-1].append(value_313)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_314 = "load"
                            value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_314,))
                            _stmt_stack[-1].append(value_315)
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = local_t2p_l884_c044311f5f_23
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318)
                            _stmt_stack[-1].append(value_319)
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_321 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_321)
                                    local_t2p_l901_5009d65922_321 = value_321
                                    _roots.scopes[-1].append(local_t2p_l901_5009d65922_321)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_323 = local_t2p_l901_5009d65922_321
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _Cell("once")
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = True
                                    value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_326,))
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_324, value_325, value_328)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_330 = local_t2p_l901_5009d65922_321
                                value_331 = value_330
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = _roots.keep(_Vector([value_316, value_320, value_332], 3))
                            local_t2p_l902_a41dcfb6d4_333 = _roots.bind(_Cell(value_333))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_335 = _roots.keep(local_t2p_l902_a41dcfb6d4_333)
                        value_336 = value_335
                    value_337 = _Cell(value_336)
                    _stmt_stack[-1].append(value_337)
                    value_338 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_309, value_311, value_313, value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = value_338
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_340 = local_t2p_l881_b4a7eb71be_11
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341)
                        _stmt_stack[-1].append(value_342)
                        local_t2p_l903_d57d2019b6_342 = value_342
                        _roots.scopes[-1].append(local_t2p_l903_d57d2019b6_342)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_344 = local_t2p_l903_d57d2019b6_342
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = "addEventListener"
                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_346,))
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_345, value_348)
                        _stmt_stack[-1].append(value_349)
                        local_t2p_l904_e7b9d7ae21_349 = value_349
                        _roots.scopes[-1].append(local_t2p_l904_e7b9d7ae21_349)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_351 = local_t2p_l903_d57d2019b6_342
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = local_t2p_l904_e7b9d7ae21_349
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_352, value_354)
                        _stmt_stack[-1].append(value_355)
                        local_t2p_l905_9650a0a178_355 = value_355
                        _roots.scopes[-1].append(local_t2p_l905_9650a0a178_355)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_357 = local_t2p_l905_9650a0a178_355
                    value_358 = _Cell(value_357)
                    _stmt_stack[-1].append(value_358)
                    value_359 = local_t2p_l903_d57d2019b6_342
                    value_360 = _Cell(value_359)
                    _stmt_stack[-1].append(value_360)
                    value_361 = local_t2p_l904_e7b9d7ae21_349
                    value_362 = _Cell(value_361)
                    _stmt_stack[-1].append(value_362)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_363 = "error"
                            value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_363,))
                            _stmt_stack[-1].append(value_364)
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = local_t2p_l885_4a798794b6_27
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367)
                            _stmt_stack[-1].append(value_368)
                            value_369 = _Cell(value_368)
                            _stmt_stack[-1].append(value_369)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_370 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_370)
                                    local_t2p_l906_90092b2cc7_370 = value_370
                                    _roots.scopes[-1].append(local_t2p_l906_90092b2cc7_370)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_372 = local_t2p_l906_90092b2cc7_370
                                    value_373 = _Cell(value_372)
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = _Cell("once")
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = True
                                    value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_375,))
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = _Cell(value_376)
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_373, value_374, value_377)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_379 = local_t2p_l906_90092b2cc7_370
                                value_380 = value_379
                            value_381 = _Cell(value_380)
                            _stmt_stack[-1].append(value_381)
                            value_382 = _roots.keep(_Vector([value_365, value_369, value_381], 3))
                            local_t2p_l907_a3437a993c_382 = _roots.bind(_Cell(value_382))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_384 = _roots.keep(local_t2p_l907_a3437a993c_382)
                        value_385 = value_384
                    value_386 = _Cell(value_385)
                    _stmt_stack[-1].append(value_386)
                    value_387 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_358, value_360, value_362, value_386)
                    _stmt_stack[-1].append(value_387)
                    value_388 = value_387
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_389 = local_t2p_l874_6b05b47c9c_1.get()
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell("window")
                        _stmt_stack[-1].append(value_391)
                        value_392 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_390, value_391)
                        _stmt_stack[-1].append(value_392)
                        local_t2p_l908_7db36b2428_392 = value_392
                        _roots.scopes[-1].append(local_t2p_l908_7db36b2428_392)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_394 = local_t2p_l908_7db36b2428_392
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        value_396 = "addEventListener"
                        value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_396,))
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell(value_397)
                        _stmt_stack[-1].append(value_398)
                        value_399 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_395, value_398)
                        _stmt_stack[-1].append(value_399)
                        local_t2p_l909_909fbe256a_399 = value_399
                        _roots.scopes[-1].append(local_t2p_l909_909fbe256a_399)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_401 = local_t2p_l908_7db36b2428_392
                        value_402 = _Cell(value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = local_t2p_l909_909fbe256a_399
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_402, value_404)
                        _stmt_stack[-1].append(value_405)
                        local_t2p_l910_a5cac83124_405 = value_405
                        _roots.scopes[-1].append(local_t2p_l910_a5cac83124_405)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_407 = local_t2p_l910_a5cac83124_405
                    value_408 = _Cell(value_407)
                    _stmt_stack[-1].append(value_408)
                    value_409 = local_t2p_l908_7db36b2428_392
                    value_410 = _Cell(value_409)
                    _stmt_stack[-1].append(value_410)
                    value_411 = local_t2p_l909_909fbe256a_399
                    value_412 = _Cell(value_411)
                    _stmt_stack[-1].append(value_412)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_413 = "error"
                            value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_413,))
                            _stmt_stack[-1].append(value_414)
                            value_415 = _Cell(value_414)
                            _stmt_stack[-1].append(value_415)
                            value_416 = local_t2p_l886_1e2d09f06c_31
                            value_417 = _Cell(value_416)
                            _stmt_stack[-1].append(value_417)
                            value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                            _stmt_stack[-1].append(value_418)
                            value_419 = _Cell(value_418)
                            _stmt_stack[-1].append(value_419)
                            value_420 = _roots.keep(_Vector([value_415, value_419], 2))
                            local_t2p_l911_219720eed0_420 = _roots.bind(_Cell(value_420))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_422 = _roots.keep(local_t2p_l911_219720eed0_420)
                        value_423 = value_422
                    value_424 = _Cell(value_423)
                    _stmt_stack[-1].append(value_424)
                    value_425 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_408, value_410, value_412, value_424)
                    _stmt_stack[-1].append(value_425)
                    value_426 = value_425
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_427 = local_t2p_l874_6b05b47c9c_1.get()
                        _stmt_stack[-1].append(value_427)
                        value_428 = _Cell(value_427)
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell("pending")
                        _stmt_stack[-1].append(value_429)
                        value_430 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_428, value_429)
                        _stmt_stack[-1].append(value_430)
                        local_t2p_l912_0f23a44815_430 = value_430
                        _roots.scopes[-1].append(local_t2p_l912_0f23a44815_430)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_432 = local_t2p_l912_0f23a44815_430
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = "add"
                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_434,))
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_433, value_436)
                        _stmt_stack[-1].append(value_437)
                        local_t2p_l913_fad8ad5d81_437 = value_437
                        _roots.scopes[-1].append(local_t2p_l913_fad8ad5d81_437)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_439 = local_t2p_l912_0f23a44815_430
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = local_t2p_l913_fad8ad5d81_437
                        value_442 = _Cell(value_441)
                        _stmt_stack[-1].append(value_442)
                        value_443 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_440, value_442)
                        _stmt_stack[-1].append(value_443)
                        local_t2p_l914_cc39e8f058_443 = value_443
                        _roots.scopes[-1].append(local_t2p_l914_cc39e8f058_443)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_445 = local_t2p_l914_cc39e8f058_443
                    value_446 = _Cell(value_445)
                    _stmt_stack[-1].append(value_446)
                    value_447 = local_t2p_l912_0f23a44815_430
                    value_448 = _Cell(value_447)
                    _stmt_stack[-1].append(value_448)
                    value_449 = local_t2p_l913_fad8ad5d81_437
                    value_450 = _Cell(value_449)
                    _stmt_stack[-1].append(value_450)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_451 = local_t2p_l887_cde8f3ad78_35
                            value_452 = _Cell(value_451)
                            _stmt_stack[-1].append(value_452)
                            value_453 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_452)
                            _stmt_stack[-1].append(value_453)
                            value_454 = _Cell(value_453)
                            _stmt_stack[-1].append(value_454)
                            value_455 = _roots.keep(_Vector([value_454], 1))
                            local_t2p_l915_8f4ac80bf9_455 = _roots.bind(_Cell(value_455))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_457 = _roots.keep(local_t2p_l915_8f4ac80bf9_455)
                        value_458 = value_457
                    value_459 = _Cell(value_458)
                    _stmt_stack[-1].append(value_459)
                    value_460 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_446, value_448, value_450, value_459)
                    _stmt_stack[-1].append(value_460)
                    value_461 = value_460
            except (_Return, _Thrown) as _stmt_error:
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
                value_462 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_464 = local_t2p_l874_6b05b47c9c_1.get()
                                    _stmt_stack[-1].append(value_464)
                                    value_465 = _Cell(value_464)
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = _Cell("document")
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_465, value_466)
                                    _stmt_stack[-1].append(value_467)
                                    value_468 = _Cell(value_467)
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = _Cell("head")
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_468, value_469)
                                    _stmt_stack[-1].append(value_470)
                                    local_t2p_l916_39a91f0ae6_470 = value_470
                                    _roots.scopes[-1].append(local_t2p_l916_39a91f0ae6_470)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_472 = local_t2p_l916_39a91f0ae6_470
                                    value_473 = _Cell(value_472)
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = "append"
                                    value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_474,))
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = _Cell(value_475)
                                    _stmt_stack[-1].append(value_476)
                                    value_477 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_473, value_476)
                                    _stmt_stack[-1].append(value_477)
                                    local_t2p_l917_2f1829726b_477 = value_477
                                    _roots.scopes[-1].append(local_t2p_l917_2f1829726b_477)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_479 = local_t2p_l916_39a91f0ae6_470
                                    value_480 = _Cell(value_479)
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = local_t2p_l917_2f1829726b_477
                                    value_482 = _Cell(value_481)
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_480, value_482)
                                    _stmt_stack[-1].append(value_483)
                                    local_t2p_l918_0317907e44_483 = value_483
                                    _roots.scopes[-1].append(local_t2p_l918_0317907e44_483)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_485 = local_t2p_l918_0317907e44_483
                                value_486 = _Cell(value_485)
                                _stmt_stack[-1].append(value_486)
                                value_487 = local_t2p_l916_39a91f0ae6_470
                                value_488 = _Cell(value_487)
                                _stmt_stack[-1].append(value_488)
                                value_489 = local_t2p_l917_2f1829726b_477
                                value_490 = _Cell(value_489)
                                _stmt_stack[-1].append(value_490)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_491 = local_t2p_l881_b4a7eb71be_11
                                        value_492 = _Cell(value_491)
                                        _stmt_stack[-1].append(value_492)
                                        value_493 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_492)
                                        _stmt_stack[-1].append(value_493)
                                        value_494 = _Cell(value_493)
                                        _stmt_stack[-1].append(value_494)
                                        value_495 = _roots.keep(_Vector([value_494], 1))
                                        local_t2p_l919_656cf0cafa_495 = _roots.bind(_Cell(value_495))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_497 = _roots.keep(local_t2p_l919_656cf0cafa_495)
                                    value_498 = value_497
                                value_499 = _Cell(value_498)
                                _stmt_stack[-1].append(value_499)
                                value_500 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_486, value_488, value_490, value_499)
                                _stmt_stack[-1].append(value_500)
                                value_501 = value_500
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_463:
                        if value_463.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l920_69fd72e8f7_501 = _roots.bind(_Cell(value_463.value))
                                with _roots.heap.statement_context:
                                    value_503 = local_t2p_l883_04753322ef_19
                                    value_504 = _Cell(value_503)
                                    _stmt_stack[-1].append(value_504)
                                    value_505 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_504)
                                    _stmt_stack[-1].append(value_505)
                                    value_506 = _Cell(value_505)
                                    _stmt_stack[-1].append(value_506)
                                    value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_507)
                                    value_508 = _Cell(value_507)
                                    _stmt_stack[-1].append(value_508)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_509():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_510 = local_t2p_l874_6b05b47c9c_1.get()
                                                        local_t2p_l921_7b8cf40a5a_510 = value_510
                                                        _roots.scopes[-1].append(local_t2p_l921_7b8cf40a5a_510)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_512 = local_t2p_l921_7b8cf40a5a_510
                                                        value_513 = _Cell(value_512)
                                                        _stmt_stack[-1].append(value_513)
                                                        value_514 = "executionError"
                                                        value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_514,))
                                                        _stmt_stack[-1].append(value_515)
                                                        value_516 = _Cell(value_515)
                                                        _stmt_stack[-1].append(value_516)
                                                        value_517 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_513, value_516)
                                                        _stmt_stack[-1].append(value_517)
                                                        local_t2p_l922_ec6882db8b_517 = value_517
                                                        _roots.scopes[-1].append(local_t2p_l922_ec6882db8b_517)
                                                    with _roots.heap.statement_context:
                                                        value_519 = local_t2p_l921_7b8cf40a5a_510
                                                        value_520 = _Cell(value_519)
                                                        _stmt_stack[-1].append(value_520)
                                                        value_521 = local_t2p_l922_ec6882db8b_517
                                                        value_522 = _Cell(value_521)
                                                        _stmt_stack[-1].append(value_522)
                                                        value_523 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_520, value_522)
                                                        _stmt_stack[-1].append(value_523)
                                                        local_t2p_l923_8eaca52f49_523 = value_523
                                                        _roots.scopes[-1].append(local_t2p_l923_8eaca52f49_523)
                                                    value_525 = local_t2p_l923_8eaca52f49_523
                                                    value_526 = _Cell(value_525)
                                                    _stmt_stack[-1].append(value_526)
                                                    value_527 = local_t2p_l921_7b8cf40a5a_510
                                                    value_528 = _Cell(value_527)
                                                    _stmt_stack[-1].append(value_528)
                                                    value_529 = local_t2p_l922_ec6882db8b_517
                                                    value_530 = _Cell(value_529)
                                                    _stmt_stack[-1].append(value_530)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_531 = local_t2p_l875_a1e9e482e6_2.get()
                                                            _stmt_stack[-1].append(value_531)
                                                            value_532 = _Cell(value_531)
                                                            _stmt_stack[-1].append(value_532)
                                                            value_533 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_532)
                                                            _stmt_stack[-1].append(value_533)
                                                            value_534 = _Cell(value_533)
                                                            _stmt_stack[-1].append(value_534)
                                                            value_535 = local_t2p_l920_69fd72e8f7_501.get()
                                                            _stmt_stack[-1].append(value_535)
                                                            value_536 = _Cell(value_535)
                                                            _stmt_stack[-1].append(value_536)
                                                            value_537 = _roots.keep(_Vector([value_534, value_536], 2))
                                                            local_t2p_l924_90476d8159_537 = _roots.bind(_Cell(value_537))
                                                        value_539 = _roots.keep(local_t2p_l924_90476d8159_537)
                                                        value_540 = value_539
                                                    value_541 = _Cell(value_540)
                                                    _stmt_stack[-1].append(value_541)
                                                    value_542 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_526, value_528, value_530, value_541)
                                                    _stmt_stack[-1].append(value_542)
                                                    value_543 = value_542
                                                return value_543
                                            value_544 = _roots.keep(value_509())
                                            value_545 = _Cell(value_544)
                                            _stmt_stack[-1].append(value_545)
                                            value_546 = _roots.keep(_Vector([value_545], 1))
                                            local_t2p_l925_62f5dd8f2e_546 = _roots.bind(_Cell(value_546))
                                        value_548 = _roots.keep(local_t2p_l925_62f5dd8f2e_546)
                                        value_549 = value_548
                                    value_550 = _Cell(value_549)
                                    _stmt_stack[-1].append(value_550)
                                    value_551 = _Cell("finish")
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = _Cell(True)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_506, value_508, value_550, value_551, value_552)
                                    _stmt_stack[-1].append(value_553)
                        else:
                            raise
                except BaseException as value_463:
                    value_462 = value_463
                if not isinstance(value_462, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_462):
                            pass
                    except BaseException as value_463:
                        value_462 = value_463
                if value_462 is not None:
                    raise value_462
            _stmt_stack.append([])
            try:
                value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_554)
                raise _Return(value_554)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8 = False
def fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8(state, local_t2p_l976_f1addb610b_0, local_t2p_l977_5ddcbbd744_1, local_t2p_l978_83591d0c96_2, local_t2p_l979_34bd622c05_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8, unit_36522bb3f655, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8 = True
    with state._heap.frame(state, (local_t2p_l976_f1addb610b_0, local_t2p_l977_5ddcbbd744_1, local_t2p_l978_83591d0c96_2, local_t2p_l979_34bd622c05_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l979_34bd622c05_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l976_f1addb610b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l977_5ddcbbd744_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l978_83591d0c96_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture2.get()
                        value_19 = _Cell(value_18)
                        return value_13(value_15, value_17, value_19)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_3134_3261_3266__1c5a9687b1), (state, capture0, capture1, capture2,))
                value_20 = _roots.keep(value_13(value_8, value_10, value_12))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_6, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l979_34bd622c05_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l976_f1addb610b_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l977_5ddcbbd744_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l978_83591d0c96_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        return value_31(value_33, value_35, value_37)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3), (state, capture0, capture1, capture2,))
                value_38 = _roots.keep(value_31(value_26, value_28, value_30))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_4692____654f62a3b2 = False
def fn_resource_0_mjs_t2p_method_4692____654f62a3b2(state, local_t2p_l1045_ab2d5a769b_0, local_t2p_l1046_8a5979f102_1, local_t2p_l1047_ebda1aa032_2, local_t2p_l1048_766e164b27_3):
    "Generated function: fn_resource_0_mjs_t2p_method_4692____654f62a3b2"
    global _linked_fn_resource_0_mjs_t2p_method_4692____654f62a3b2, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_4692____654f62a3b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_4692____654f62a3b2 = True
    with state._heap.frame(state, (local_t2p_l1045_ab2d5a769b_0, local_t2p_l1046_8a5979f102_1, local_t2p_l1047_ebda1aa032_2, local_t2p_l1048_766e164b27_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1048_766e164b27_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("closed")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_11)
                        raise _Return(value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_12 = local_t2p_l1048_766e164b27_3.get()
                        local_t2p_l1049_1a0bc7ea77_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1049_1a0bc7ea77_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_14 = "closed"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        local_t2p_l1050_c6e972a369_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1050_c6e972a369_15)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_17 = True
                            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
                            local_t2p_l1051_c275c7fbfe_18 = value_18
                            _roots.scopes[-1].append(local_t2p_l1051_c275c7fbfe_18)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l1049_1a0bc7ea77_12
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l1050_c6e972a369_15
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l1051_c275c7fbfe_18
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(True)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_21, value_23, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_28 = local_t2p_l1051_c275c7fbfe_18
                        value_29 = value_28
                    value_30 = _roots.keep(value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_31 = local_t2p_l1048_766e164b27_3.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("options")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("signal")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l1052_78b45c0cec_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l1052_78b45c0cec_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l1052_78b45c0cec_37
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = "removeEventListener"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_41,))
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_40, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l1053_2918442e62_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l1053_2918442e62_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l1052_78b45c0cec_37
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l1053_2918442e62_44
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_47, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l1054_6d22659b4b_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l1054_6d22659b4b_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l1054_6d22659b4b_50
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l1052_78b45c0cec_37
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l1053_2918442e62_44
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_58 = "abort"
                            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_58,))
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l1048_766e164b27_3.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("abort")
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_62, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _roots.keep(_Vector([value_60, value_65], 2))
                            local_t2p_l1055_c754651b30_66 = _roots.bind(_Cell(value_66))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l1055_c754651b30_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_53, value_55, value_57, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
            except (_Return, _Thrown) as _stmt_error:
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
                                value_73 = _Vector([], 0)
                                local_t2p_l1056_07a6cac437_73 = _roots.bind(_Cell(value_73))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_75 = _roots.keep(local_t2p_l1056_07a6cac437_73)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l1048_766e164b27_3.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("pending")
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_78, value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_76, value_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l1056_07a6cac437_73)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_87)
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l1057_38a370793d_88 = _roots.bind(_Cell(value_88))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l1057_38a370793d_88.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(0.0)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_91, value_92)
                        local_t2p_l1058_45c2ad1b1e_93 = value_93
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_95 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_97 = local_t2p_l1058_45c2ad1b1e_93
                                            value_98 = value_97 >= 0.0
                                            value_99 = value_98
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_99:
                                            break
                                        try:
                                            def value_100():
                                                nonlocal local_t2p_l1058_45c2ad1b1e_93
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l1057_38a370793d_88.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = local_t2p_l1058_45c2ad1b1e_93
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_102, value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        local_t2p_l1059_28710943fe_105 = value_105
                                                        _roots.scopes[-1].append(local_t2p_l1059_28710943fe_105)
                                                    with _roots.heap.statement_context:
                                                        value_107 = local_t2p_l1059_28710943fe_105
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_111 = _Vector([], 0)
                                                                local_t2p_l1060_b52a25be5c_111 = _roots.bind(_Cell(value_111))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_113 = _roots.keep(local_t2p_l1060_b52a25be5c_111)
                                                            value_114 = value_113
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = _Cell("cancel")
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(True)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_108, value_110, value_115, value_116, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                            value_100()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_119():
                                                nonlocal local_t2p_l1058_45c2ad1b1e_93
                                                _stmt_stack.append([])
                                                try:
                                                    value_120 = local_t2p_l1057_38a370793d_88.get()
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = local_t2p_l1058_45c2ad1b1e_93
                                                    value_123 = value_122 + 1.0
                                                    value_124 = _Cell(value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_121, value_124)
                                                    local_t2p_l1058_45c2ad1b1e_93 = value_125
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_119()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_96:
                                if value_96.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1061_5e89641294_125 = _roots.bind(_Cell(value_96.value))
                                        with _roots.heap.statement_context:
                                            value_127 = None
                                            try:
                                                try:
                                                    def value_129():
                                                        nonlocal local_t2p_l1058_45c2ad1b1e_93
                                                        with _roots.heap.statement_context:
                                                            value_130 = local_t2p_l1057_38a370793d_88.get()
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = _Cell(value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                            value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_131)
                                                    value_129()
                                                except _Thrown as value_128:
                                                    if value_128.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1062_6b4fc901c6_132 = _roots.bind(_Cell(value_128.value))
                                                    else:
                                                        raise
                                            except BaseException as value_128:
                                                value_127 = value_128
                                            if not isinstance(value_127, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_127):
                                                        pass
                                                except BaseException as value_128:
                                                    value_127 = value_128
                                            if value_127 is not None:
                                                raise value_127
                                        _stmt_stack.append([])
                                        try:
                                            value_134 = local_t2p_l1061_5e89641294_125.get()
                                            _stmt_stack[-1].append(value_134)
                                            raise _Thrown("_exception_1aae260824799b", value_134, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_96:
                            value_95 = value_96
                        if not isinstance(value_95, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_95):
                                    _stmt_stack.append([])
                                    try:
                                        value_135 = local_t2p_l1057_38a370793d_88.get()
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_136)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_96:
                                value_95 = value_96
                        if value_95 is not None:
                            raise value_95
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l1048_766e164b27_3.get()
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("frame")
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_139, value_140)
                        _stmt_stack[-1].append(value_141)
                        local_t2p_l1063_0832bcb60b_141 = value_141
                        _roots.scopes[-1].append(local_t2p_l1063_0832bcb60b_141)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l1063_0832bcb60b_141
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = "remove"
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_145,))
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_144, value_147)
                        _stmt_stack[-1].append(value_148)
                        local_t2p_l1064_86bb99a3f7_148 = value_148
                        _roots.scopes[-1].append(local_t2p_l1064_86bb99a3f7_148)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l1063_0832bcb60b_141
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = local_t2p_l1064_86bb99a3f7_148
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_151, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l1065_b6437e2bdf_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l1065_b6437e2bdf_154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_156 = local_t2p_l1065_b6437e2bdf_154
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = local_t2p_l1063_0832bcb60b_141
                    value_159 = _Cell(value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = local_t2p_l1064_86bb99a3f7_148
                    value_161 = _Cell(value_160)
                    _stmt_stack[-1].append(value_161)
                    with _roots.heap.scope_context:
                        try:
                            value_162 = _Vector([], 0)
                            local_t2p_l1066_a9cef2f0ee_162 = _roots.bind(_Cell(value_162))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_164 = _roots.keep(local_t2p_l1066_a9cef2f0ee_162)
                        value_165 = value_164
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_157, value_159, value_161, value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = value_167
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_169)
                raise _Return(value_169)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_4865____be89ce8fef = False
def fn_resource_0_mjs_t2p_call_4865____be89ce8fef(state, local_t2p_l1087_3316335c97_0, local_t2p_l1088_6ec90a5108_1, local_t2p_l1089_a8052eb324_2, local_t2p_l1090_04032e6ced_3, local_t2p_l1091_b2f5ec971b_4):
    "Generated function: fn_resource_0_mjs_t2p_call_4865____be89ce8fef"
    global _linked_fn_resource_0_mjs_t2p_call_4865____be89ce8fef, unit_2a4ff9200202, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_4865____be89ce8fef:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_4865____be89ce8fef = True
    with state._heap.frame(state, (local_t2p_l1087_3316335c97_0, local_t2p_l1088_6ec90a5108_1, local_t2p_l1089_a8052eb324_2, local_t2p_l1090_04032e6ced_3, local_t2p_l1091_b2f5ec971b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1087_3316335c97_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1088_6ec90a5108_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1089_a8052eb324_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1090_04032e6ced_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1091_b2f5ec971b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1091_b2f5ec971b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_method_4865____06fb904651(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_7014____c2e0804550 = False
def fn_resource_0_mjs_t2p_fn_7014____c2e0804550(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3, local_t2p_l1241_07ee27cf61_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_7014____c2e0804550"
    global _linked_fn_resource_0_mjs_t2p_fn_7014____c2e0804550, unit_3d0c4d3b503e, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_fn_7014____c2e0804550:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_fn_7014____c2e0804550 = True
    with state._heap.frame(state, (local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3, local_t2p_l1241_07ee27cf61_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1241_07ee27cf61_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "function"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_18)
                if value_19:
                    value_21 = local_t2p_l1241_07ee27cf61_4.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    with _roots.heap.scope_context:
                        try:
                            value_25 = _Vector([], 0)
                            local_t2p_l1242_d079ed5c2a_25 = _roots.bind(_Cell(value_25))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_27 = _roots.keep(local_t2p_l1242_d079ed5c2a_25)
                        value_28 = value_27
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell("label")
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(True)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_22, value_24, value_29, value_30, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_20 = value_32
                else:
                    value_33 = local_t2p_l1241_07ee27cf61_4.get()
                    _stmt_stack[-1].append(value_33)
                    value_20 = value_33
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
            try:
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_7014____76e7aa7e9a = False
def fn_resource_0_mjs_t2p_call_7014____76e7aa7e9a(state, local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1, local_t2p_l1245_da2743213b_2, local_t2p_l1246_5287da8115_3):
    "Generated function: fn_resource_0_mjs_t2p_call_7014____76e7aa7e9a"
    global _linked_fn_resource_0_mjs_t2p_call_7014____76e7aa7e9a, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_7014____76e7aa7e9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_7014____76e7aa7e9a = True
    with state._heap.frame(state, (local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1, local_t2p_l1245_da2743213b_2, local_t2p_l1246_5287da8115_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1246_5287da8115_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1243_5b54c06045_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1244_e0127f2446_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1245_da2743213b_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1246_5287da8115_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_resource_0_mjs_t2p_fn_7014____c2e0804550(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_resource_0_mjs_t2p_call_14565____597b3b5e01 = False
def fn_resource_0_mjs_t2p_call_14565____597b3b5e01(state, local_t2p_l1975_bfdb10d27a_0, local_t2p_l1976_c970d5e38d_1, local_t2p_l1977_65456ad143_2, local_t2p_l1978_833417d2ba_3, local_t2p_l1979_35e71cff7b_4):
    "Generated function: fn_resource_0_mjs_t2p_call_14565____597b3b5e01"
    global _linked_fn_resource_0_mjs_t2p_call_14565____597b3b5e01, unit_05b0e11c6767, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_14565____597b3b5e01:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_14565____597b3b5e01 = True
    with state._heap.frame(state, (local_t2p_l1975_bfdb10d27a_0, local_t2p_l1976_c970d5e38d_1, local_t2p_l1977_65456ad143_2, local_t2p_l1978_833417d2ba_3, local_t2p_l1979_35e71cff7b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1975_bfdb10d27a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1976_c970d5e38d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1977_65456ad143_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1978_833417d2ba_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1979_35e71cff7b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_method_14565____faea7b289e(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_15120____bd24c15629 = False
def fn_resource_0_mjs_t2p_call_15120____bd24c15629(state, local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1, local_t2p_l2051_e7ca4a2013_2, local_t2p_l2052_3fc2f58468_3, local_t2p_l2053_417bc2a860_4):
    "Generated function: fn_resource_0_mjs_t2p_call_15120____bd24c15629"
    global _linked_fn_resource_0_mjs_t2p_call_15120____bd24c15629, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_15120____bd24c15629:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_15120____bd24c15629 = True
    with state._heap.frame(state, (local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1, local_t2p_l2051_e7ca4a2013_2, local_t2p_l2052_3fc2f58468_3, local_t2p_l2053_417bc2a860_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2049_64bdd6372b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2050_4153e5699b_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2051_e7ca4a2013_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2052_3fc2f58468_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2053_417bc2a860_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_method_15120____ce93f46661(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_module_reference_reso_26bf1bf7d7 = False
def fn_resource_0_mjs_t2p_module_reference_reso_26bf1bf7d7(state):
    "Generated function: fn_resource_0_mjs_t2p_module_reference_reso_26bf1bf7d7"
    global _linked_fn_resource_0_mjs_t2p_module_reference_reso_26bf1bf7d7, unit_a129759e5133
    if not _linked_fn_resource_0_mjs_t2p_module_reference_reso_26bf1bf7d7:
        from harness._translated.units.apps.web.bootstrap import resource_0_db51a99638 as unit_a129759e5133
        _linked_fn_resource_0_mjs_t2p_module_reference_reso_26bf1bf7d7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
