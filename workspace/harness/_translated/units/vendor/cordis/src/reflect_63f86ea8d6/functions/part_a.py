# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_811b1f2fec = False
def fn_vendor_cordis_src_reflect_ts_isSpecialPr_811b1f2fec(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_isSpecialPr_811b1f2fec"
    global _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_811b1f2fec, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_b692c8740207, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_811b1f2fec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_811b1f2fec = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l38_1ba6fabe56_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                        value_8 = value_7
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "symbol"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l39_f5e4bdac94_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_18 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_18:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_19 = local_t2p_l39_f5e4bdac94_16.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                                    value_22 = not (value_21)
                                    if value_22:
                                        def value_23():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_24 = state.global_vendor_cordis_src_reflect_ts_RESERVED_WO_67b63d6a03.get()
                                                        _stmt_stack[-1].append(value_24)
                                                        value_25 = _Cell(value_24)
                                                        _stmt_stack[-1].append(value_25)
                                                        value_26 = _Cell("RESERVED_WORDS")
                                                        _stmt_stack[-1].append(value_26)
                                                        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_25, value_26)
                                                        _stmt_stack[-1].append(value_27)
                                                        local_t2p_l40_8779ef86a9_27 = value_27
                                                        _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_27)
                                                    with _roots.heap.statement_context:
                                                        value_29 = local_t2p_l40_8779ef86a9_27
                                                        value_30 = _Cell(value_29)
                                                        _stmt_stack[-1].append(value_30)
                                                        value_31 = "includes"
                                                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                                                        _stmt_stack[-1].append(value_34)
                                                        local_t2p_l41_2e65edf862_34 = value_34
                                                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_34)
                                                    with _roots.heap.statement_context:
                                                        value_36 = local_t2p_l40_8779ef86a9_27
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = local_t2p_l41_2e65edf862_34
                                                        value_39 = _Cell(value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                                                        _stmt_stack[-1].append(value_40)
                                                        local_t2p_l42_cf6373f4d7_40 = value_40
                                                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_40)
                                                    value_42 = local_t2p_l42_cf6373f4d7_40
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = local_t2p_l40_8779ef86a9_27
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = local_t2p_l41_2e65edf862_34
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_48 = local_t2p_l38_1ba6fabe56_3.get()
                                                            value_49 = _Cell(value_48)
                                                            value_50 = _Vector([value_49], 1)
                                                            local_t2p_l43_afdf41e8b9_50 = _roots.bind(_Cell(value_50))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_52 = _roots.keep(local_t2p_l43_afdf41e8b9_50)
                                                        value_53 = value_52
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = value_55
                                                local_t2p_l39_f5e4bdac94_16.value = value_56
                                        value_23()
                                    else:
                                        def value_57():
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
                                        value_57()
                                with _roots.heap.statement_context:
                                    value_58 = local_t2p_l39_f5e4bdac94_16.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                                    value_61 = not (value_60)
                                    if value_61:
                                        def value_62():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_63 = _Cell("parseInt")
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = _Cell(True)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_63, value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_69 = local_t2p_l38_1ba6fabe56_3.get()
                                                                value_70 = _Cell(value_69)
                                                                value_71 = _Vector([value_70], 1)
                                                                local_t2p_l44_98e87f3811_71 = _roots.bind(_Cell(value_71))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_73 = _roots.keep(local_t2p_l44_98e87f3811_71)
                                                            value_74 = value_73
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell("parseInt")
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(True)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_66, value_68, value_75, value_76, value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        local_t2p_l45_43479e4ff3_78 = value_78
                                                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_78)
                                                    with _roots.heap.statement_context:
                                                        value_80 = local_t2p_l45_43479e4ff3_78
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = "toString"
                                                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_81, value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        local_t2p_l46_1d7e83e9bb_85 = value_85
                                                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_85)
                                                    with _roots.heap.statement_context:
                                                        value_87 = local_t2p_l45_43479e4ff3_78
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = local_t2p_l46_1d7e83e9bb_85
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_88, value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        local_t2p_l47_e24738c294_91 = value_91
                                                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_91)
                                                    value_93 = local_t2p_l47_e24738c294_91
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = local_t2p_l45_43479e4ff3_78
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = local_t2p_l46_1d7e83e9bb_85
                                                    value_98 = _Cell(value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_99 = _Vector([], 0)
                                                            local_t2p_l48_6e13c3f6c3_99 = _roots.bind(_Cell(value_99))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_101 = _roots.keep(local_t2p_l48_6e13c3f6c3_99)
                                                        value_102 = value_101
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_94, value_96, value_98, value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = value_104
                                                value_106 = _Cell(value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = local_t2p_l38_1ba6fabe56_3.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_106, value_108)
                                                value_110 = value_109
                                                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                                                _stmt_stack[-1].append(value_111)
                                                local_t2p_l39_f5e4bdac94_16.value = value_111
                                        value_62()
                                    else:
                                        def value_112():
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
                                        value_112()
                                with _roots.heap.statement_context:
                                    value_113 = local_t2p_l39_f5e4bdac94_16.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_114)
                                    value_116 = not (value_115)
                                    if value_116:
                                        def value_117():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_118 = local_t2p_l38_1ba6fabe56_3.get()
                                                        local_t2p_l49_dfa465f779_118 = value_118
                                                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_118)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_120 = local_t2p_l49_dfa465f779_118
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = "startsWith"
                                                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = _Cell(value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_121, value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        local_t2p_l50_a93244f920_125 = value_125
                                                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_125)
                                                    with _roots.heap.statement_context:
                                                        value_127 = local_t2p_l49_dfa465f779_118
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = local_t2p_l50_a93244f920_125
                                                        value_130 = _Cell(value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_128, value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        local_t2p_l51_495981ac44_131 = value_131
                                                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_131)
                                                    value_133 = local_t2p_l51_495981ac44_131
                                                    value_134 = _Cell(value_133)
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = local_t2p_l49_dfa465f779_118
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = local_t2p_l50_a93244f920_125
                                                    value_138 = _Cell(value_137)
                                                    _stmt_stack[-1].append(value_138)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_139 = "_"
                                                            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                                                            value_141 = _Cell(value_140)
                                                            value_142 = _Vector([value_141], 1)
                                                            local_t2p_l52_4223434bf1_142 = _roots.bind(_Cell(value_142))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_144 = _roots.keep(local_t2p_l52_4223434bf1_142)
                                                        value_145 = value_144
                                                    value_146 = _Cell(value_145)
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_134, value_136, value_138, value_146)
                                                    _stmt_stack[-1].append(value_147)
                                                    value_148 = value_147
                                                local_t2p_l39_f5e4bdac94_16.value = value_148
                                        value_117()
                                    else:
                                        def value_149():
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
                                        value_149()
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
                    value_150 = local_t2p_l39_f5e4bdac94_16.get()
                    _stmt_stack[-1].append(value_150)
                    value_151 = value_150
                _roots.operands[0].append(value_151)
                return value_151
            try:
                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_152)
                return value_152
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_78_cbbbbfb5df = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_78_cbbbbfb5df(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_78_cbbbbfb5df"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_78_cbbbbfb5df, unit_1e1d5992a89a, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_78_cbbbbfb5df:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_78_cbbbbfb5df = True
    with state._heap.frame(state, (local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l174_40543aba3e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l178_3fae759af4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l175_9a4619eb6b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l176_e12fe5541c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l178_3fae759af4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l178_3fae759af4_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l178_3fae759af4_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_fn_7806_288fa5df69(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9012_c03c4066b8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_9012_c03c4066b8(state, local_t2p_l200_41909c15b8_0, local_t2p_l201_6cec617665_1, local_t2p_l202_29620d5fd4_2, local_t2p_l203_4e0e49947a_3, local_t2p_l204_5d2babe075_4, local_t2p_l205_1523613f66_5, local_t2p_l206_5d7f623191_6, local_t2p_l207_f203ca8f52_7):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_9012_c03c4066b8"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9012_c03c4066b8, unit_17c2fe8cd71e, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_633a2436f9b6, unit_7e146a847f0c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c99dae8318a7, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9012_c03c4066b8:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9012_c03c4066b8 = True
    with state._heap.frame(state, (local_t2p_l200_41909c15b8_0, local_t2p_l201_6cec617665_1, local_t2p_l202_29620d5fd4_2, local_t2p_l203_4e0e49947a_3, local_t2p_l204_5d2babe075_4, local_t2p_l205_1523613f66_5, local_t2p_l206_5d7f623191_6, local_t2p_l207_f203ca8f52_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("error")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l208_22c452a454_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("def")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l209_724b6680cc_15 = value_15
                _roots.scopes[-1].append(local_t2p_l209_724b6680cc_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("vendor_cordis_src_reflect_ts:4108")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_23()
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_46873302c2), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_17, value_18, value_19, value_20, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l205_1523613f66_5.get()
                        value_31 = _Cell(value_30)
                        value_32 = _Vector([value_31], 1)
                        local_t2p_l210_0f00f135c2_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l210_0f00f135c2_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                if value_41:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_42 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(True)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                local_t2p_l211_804722c2e7_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l211_804722c2e7_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l211_804722c2e7_44
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = "set"
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_47, value_50)
                                _stmt_stack[-1].append(value_51)
                                local_t2p_l212_c44a312e45_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l212_c44a312e45_51)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l211_804722c2e7_44
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l212_c44a312e45_51
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_54, value_56)
                                _stmt_stack[-1].append(value_57)
                                local_t2p_l213_82c75efeee_57 = value_57
                                _roots.scopes[-1].append(local_t2p_l213_82c75efeee_57)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_59 = local_t2p_l213_82c75efeee_57
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l211_804722c2e7_44
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l212_c44a312e45_51
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            with _roots.heap.scope_context:
                                try:
                                    value_65 = local_t2p_l204_5d2babe075_4.get()
                                    value_66 = _Cell(value_65)
                                    value_67 = local_t2p_l205_1523613f66_5.get()
                                    value_68 = _Cell(value_67)
                                    value_69 = local_t2p_l206_5d7f623191_6.get()
                                    value_70 = _Cell(value_69)
                                    value_71 = local_t2p_l207_f203ca8f52_7.get()
                                    value_72 = _Cell(value_71)
                                    value_73 = _Vector([value_66, value_68, value_70, value_72], 4)
                                    local_t2p_l214_0cab2ba1c0_73 = _roots.bind(_Cell(value_73))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_75 = _roots.keep(local_t2p_l214_0cab2ba1c0_73)
                                value_76 = value_75
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_60, value_62, value_64, value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = value_78
                        raise _Return(value_79)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l208_22c452a454_11.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("vendor_cordis_src_reflect_ts:3799")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("createAccessError")
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(1.0)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                def value_88():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_88()
                    return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_26edfaca4e), (state, ))
                value_89 = _roots.keep(value_88())
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_82, value_83, value_84, value_85, value_86, value_87, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_95 = "cannot set property \""
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l205_1523613f66_5.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = "\" without provide"
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_101, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_97, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _roots.keep(_Vector([value_108], 1))
                        local_t2p_l215_d22d0faa12_109 = _roots.bind(_Cell(value_109))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_111 = _roots.keep(local_t2p_l215_d22d0faa12_109)
                    value_112 = value_111
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("createAccessError")
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(True)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_92, value_94, value_113, value_114, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l209_724b6680cc_15
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l204_5d2babe075_4.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("reflect")
                _stmt_stack[-1].append(value_123)
                value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell("props")
                _stmt_stack[-1].append(value_126)
                value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_125, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l205_1523613f66_5.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_128, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_132)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = local_t2p_l209_724b6680cc_15
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                value_139 = not (value_138)
                value_140 = value_139
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_140,))
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_142)
                if value_143:
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l207_f203ca8f52_7.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell("fiber")
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("runtime")
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_148, value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_151)
                        value_153 = not (value_152)
                        value_154 = value_153
                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_156)
                        if value_157:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_158 = _Cell("Reflect")
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _Cell(True)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_158, value_159)
                                        _stmt_stack[-1].append(value_160)
                                        local_t2p_l216_8c17a7d239_160 = value_160
                                        _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_160)
                                    with _roots.heap.statement_context:
                                        value_162 = local_t2p_l216_8c17a7d239_160
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = "set"
                                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_163, value_166)
                                        _stmt_stack[-1].append(value_167)
                                        local_t2p_l217_b4ca42f6f8_167 = value_167
                                        _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_167)
                                    with _roots.heap.statement_context:
                                        value_169 = local_t2p_l216_8c17a7d239_160
                                        value_170 = _Cell(value_169)
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = local_t2p_l217_b4ca42f6f8_167
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_170, value_172)
                                        _stmt_stack[-1].append(value_173)
                                        local_t2p_l218_d0778f7314_173 = value_173
                                        _roots.scopes[-1].append(local_t2p_l218_d0778f7314_173)
                                    value_175 = local_t2p_l218_d0778f7314_173
                                    value_176 = _Cell(value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = local_t2p_l216_8c17a7d239_160
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = local_t2p_l217_b4ca42f6f8_167
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_181 = local_t2p_l204_5d2babe075_4.get()
                                            value_182 = _Cell(value_181)
                                            value_183 = local_t2p_l205_1523613f66_5.get()
                                            value_184 = _Cell(value_183)
                                            value_185 = local_t2p_l206_5d7f623191_6.get()
                                            value_186 = _Cell(value_185)
                                            value_187 = local_t2p_l207_f203ca8f52_7.get()
                                            value_188 = _Cell(value_187)
                                            value_189 = _Vector([value_182, value_184, value_186, value_188], 4)
                                            local_t2p_l219_02df5149c4_189 = _roots.bind(_Cell(value_189))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_191 = _roots.keep(local_t2p_l219_02df5149c4_189)
                                        value_192 = value_191
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_176, value_178, value_180, value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = value_194
                                raise _Return(value_195)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_196 = _Cell("vendor_cordis_src_reflect_ts:3460")
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("enhanceAccessError")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(1.0)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("")
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(True)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(True)
                        _stmt_stack[-1].append(value_201)
                        def value_202():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_202()
                            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b), (state, ))
                        value_203 = _roots.keep(value_202())
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_196, value_197, value_198, value_199, value_200, value_201, value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_209 = local_t2p_l208_22c452a454_11.get()
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = _roots.keep(_Vector([value_212], 1))
                                local_t2p_l220_e44eb8cb0e_213 = _roots.bind(_Cell(value_213))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_215 = _roots.keep(local_t2p_l220_e44eb8cb0e_213)
                            value_216 = value_215
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell("enhanceAccessError")
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(True)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_206, value_208, value_217, value_218, value_219)
                        _stmt_stack[-1].append(value_220)
                        raise _Thrown("_exception_e18b50ad06c684", value_220, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_221 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_223 = local_t2p_l209_724b6680cc_15
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell("type")
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_226, value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = "accessor"
                            value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_229, value_232)
                            value_234 = value_233
                            value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_234,))
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_236)
                            if value_237:
                                _stmt_stack.append([])
                                try:
                                    value_238 = local_t2p_l209_724b6680cc_15
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell("set")
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_241, value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell(value_243)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_244)
                                    value_246 = not (value_245)
                                    value_247 = value_246
                                    value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_249)
                                    if value_250:
                                        def value_251():
                                            with _roots.heap.statement_context:
                                                value_252 = False
                                                value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_252,))
                                                _stmt_stack[-1].append(value_253)
                                                raise _Return(value_253)
                                        value_251()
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
                                        with _roots.heap.statement_context:
                                            value_254 = local_t2p_l209_724b6680cc_15
                                            value_255 = _Cell(value_254)
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                                            _stmt_stack[-1].append(value_256)
                                            value_257 = _Cell(value_256)
                                            _stmt_stack[-1].append(value_257)
                                            value_258 = _Cell("set")
                                            _stmt_stack[-1].append(value_258)
                                            value_259 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_257, value_258)
                                            _stmt_stack[-1].append(value_259)
                                            local_t2p_l221_d6c300ab65_259 = value_259
                                            _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_259)
                                        with _roots.heap.statement_context:
                                            value_261 = local_t2p_l221_d6c300ab65_259
                                            value_262 = _Cell(value_261)
                                            _stmt_stack[-1].append(value_262)
                                            value_263 = "call"
                                            value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                                            _stmt_stack[-1].append(value_264)
                                            value_265 = _Cell(value_264)
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_262, value_265)
                                            _stmt_stack[-1].append(value_266)
                                            local_t2p_l222_6f0d581dde_266 = value_266
                                            _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_266)
                                        with _roots.heap.statement_context:
                                            value_268 = local_t2p_l221_d6c300ab65_259
                                            value_269 = _Cell(value_268)
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = local_t2p_l222_6f0d581dde_266
                                            value_271 = _Cell(value_270)
                                            _stmt_stack[-1].append(value_271)
                                            value_272 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_269, value_271)
                                            _stmt_stack[-1].append(value_272)
                                            local_t2p_l223_5ab93ccfa9_272 = value_272
                                            _roots.scopes[-1].append(local_t2p_l223_5ab93ccfa9_272)
                                        value_274 = local_t2p_l223_5ab93ccfa9_272
                                        value_275 = _Cell(value_274)
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = local_t2p_l221_d6c300ab65_259
                                        value_277 = _Cell(value_276)
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = local_t2p_l222_6f0d581dde_266
                                        value_279 = _Cell(value_278)
                                        _stmt_stack[-1].append(value_279)
                                        def value_280():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_281 = local_t2p_l207_f203ca8f52_7.get()
                                                    _stmt_stack[-1].append(value_281)
                                                    value_282 = _Cell(value_281)
                                                    _stmt_stack[-1].append(value_282)
                                                    value_283 = local_t2p_l206_5d7f623191_6.get()
                                                    _stmt_stack[-1].append(value_283)
                                                    value_284 = _Cell(value_283)
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = local_t2p_l207_f203ca8f52_7.get()
                                                    _stmt_stack[-1].append(value_285)
                                                    value_286 = _Cell(value_285)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = _Cell(value_287)
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = _Cell("symbols")
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = _Cell("symbols")
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_288, value_289, value_290)
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = _Cell(value_291)
                                                    _stmt_stack[-1].append(value_292)
                                                    value_293 = _Cell("receiver")
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_292, value_293)
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = _Cell(value_294)
                                                    _stmt_stack[-1].append(value_295)
                                                    value_296 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_286, value_295)
                                                    _stmt_stack[-1].append(value_296)
                                                    value_297 = _Cell(value_296)
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = local_t2p_l208_22c452a454_11.get()
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = _Cell(value_298)
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299)
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = _Cell(value_300)
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = _roots.keep(_Vector([value_282, value_284, value_297, value_301], 4))
                                                    local_t2p_l224_cf6aece5de_302 = _roots.bind(_Cell(value_302))
                                                value_304 = _roots.keep(local_t2p_l224_cf6aece5de_302)
                                                value_305 = value_304
                                            return value_305
                                        value_306 = _roots.keep(value_280())
                                        value_307 = _Cell(value_306)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_275, value_277, value_279, value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = value_308
                                    raise _Return(value_309)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_310 = local_t2p_l207_f203ca8f52_7.get()
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = _Cell(value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = _Cell("events")
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_311, value_312)
                                    _stmt_stack[-1].append(value_313)
                                    local_t2p_l225_a8efe57cb0_313 = value_313
                                    _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_313)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_315 = local_t2p_l225_a8efe57cb0_313
                                    value_316 = _Cell(value_315)
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = "waterfall"
                                    value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_317,))
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_316, value_319)
                                    _stmt_stack[-1].append(value_320)
                                    local_t2p_l226_6c9e9c148d_320 = value_320
                                    _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_320)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_322 = local_t2p_l225_a8efe57cb0_313
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = local_t2p_l226_6c9e9c148d_320
                                    value_325 = _Cell(value_324)
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_323, value_325)
                                    _stmt_stack[-1].append(value_326)
                                    local_t2p_l227_2d4d13c241_326 = value_326
                                    _roots.scopes[-1].append(local_t2p_l227_2d4d13c241_326)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_328 = local_t2p_l227_2d4d13c241_326
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = local_t2p_l225_a8efe57cb0_313
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = local_t2p_l226_6c9e9c148d_320
                                value_333 = _Cell(value_332)
                                _stmt_stack[-1].append(value_333)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_334 = "internal/set"
                                        value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = _Cell(value_335)
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = local_t2p_l207_f203ca8f52_7.get()
                                        _stmt_stack[-1].append(value_337)
                                        value_338 = _Cell(value_337)
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = local_t2p_l205_1523613f66_5.get()
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = _Cell(value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = local_t2p_l206_5d7f623191_6.get()
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = _Cell(value_341)
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = local_t2p_l208_22c452a454_11.get()
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = _Cell(value_343)
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344)
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = _Cell(value_345)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = _Cell("")
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = _Cell("")
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = _Cell(False)
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _Cell(True)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = local_t2p_l200_41909c15b8_0.get()
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _Cell(value_352)
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = local_t2p_l205_1523613f66_5.get()
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _Cell(value_354)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = local_t2p_l206_5d7f623191_6.get()
                                        _stmt_stack[-1].append(value_356)
                                        value_357 = _Cell(value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = local_t2p_l207_f203ca8f52_7.get()
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = _Cell(value_358)
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = local_t2p_l208_22c452a454_11.get()
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = _Cell(value_360)
                                        _stmt_stack[-1].append(value_361)
                                        def value_362(capture0, capture1, capture2, capture3, capture4):
                                            def invoke(argument5, argument6, argument7, argument8):
                                                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                            def clone():
                                                value_363 = capture0.get()
                                                value_364 = _Cell(value_363)
                                                value_365 = capture1.get()
                                                value_366 = _storage._copy_e18b50ad06c684(value_365, True)
                                                value_367 = _Cell(value_366)
                                                value_368 = capture2.get()
                                                value_369 = _storage._copy_e18b50ad06c684(value_368, True)
                                                value_370 = _Cell(value_369)
                                                value_371 = capture3.get()
                                                value_372 = _storage._copy_e18b50ad06c684(value_371, True)
                                                value_373 = _Cell(value_372)
                                                value_374 = capture4.get()
                                                value_375 = _Cell(value_374)
                                                return value_362(value_364, value_367, value_370, value_373, value_375)
                                            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_96_fa13e0d6f4), (state, capture0, capture1, capture2, capture3, capture4,))
                                        value_376 = _roots.keep(value_362(value_353, value_355, value_357, value_359, value_361))
                                        value_377 = _Cell(value_376)
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_347, value_348, value_349, value_350, value_351, value_377)
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = _Cell(value_378)
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = _roots.keep(_Vector([value_336, value_338, value_340, value_342, value_346, value_379], 6))
                                        local_t2p_l228_6a7fb1bc94_380 = _roots.bind(_Cell(value_380))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_382 = _roots.keep(local_t2p_l228_6a7fb1bc94_380)
                                    value_383 = value_382
                                value_384 = _Cell(value_383)
                                _stmt_stack[-1].append(value_384)
                                value_385 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_329, value_331, value_333, value_384)
                                _stmt_stack[-1].append(value_385)
                                value_386 = value_385
                            raise _Return(value_386)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_222:
                        if value_222.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l229_5aaa784563_386 = _roots.bind(_Cell(value_222.value))
                                _stmt_stack.append([])
                                try:
                                    value_388 = local_t2p_l229_5aaa784563_386.get()
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = _Cell(value_388)
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = local_t2p_l208_22c452a454_11.get()
                                    _stmt_stack[-1].append(value_390)
                                    value_391 = _Cell(value_390)
                                    _stmt_stack[-1].append(value_391)
                                    value_392 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_391)
                                    _stmt_stack[-1].append(value_392)
                                    value_393 = _Cell(value_392)
                                    _stmt_stack[-1].append(value_393)
                                    value_394 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_389, value_393)
                                    value_395 = value_394
                                    value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_395,))
                                    _stmt_stack[-1].append(value_396)
                                    value_397 = _Cell(value_396)
                                    _stmt_stack[-1].append(value_397)
                                    value_398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_397)
                                    if value_398:
                                        value_400 = _Cell("vendor_cordis_src_reflect_ts:3460")
                                        _stmt_stack[-1].append(value_400)
                                        value_401 = _Cell("enhanceAccessError")
                                        _stmt_stack[-1].append(value_401)
                                        value_402 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_402)
                                        value_403 = _Cell("")
                                        _stmt_stack[-1].append(value_403)
                                        value_404 = _Cell(True)
                                        _stmt_stack[-1].append(value_404)
                                        value_405 = _Cell(True)
                                        _stmt_stack[-1].append(value_405)
                                        def value_406():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_406()
                                            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_777c6e9d6b), (state, ))
                                        value_407 = _roots.keep(value_406())
                                        value_408 = _Cell(value_407)
                                        _stmt_stack[-1].append(value_408)
                                        value_409 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_400, value_401, value_402, value_403, value_404, value_405, value_408)
                                        _stmt_stack[-1].append(value_409)
                                        value_410 = _Cell(value_409)
                                        _stmt_stack[-1].append(value_410)
                                        value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = _Cell(value_411)
                                        _stmt_stack[-1].append(value_412)
                                        def value_413():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_414 = local_t2p_l229_5aaa784563_386.get()
                                                    value_415 = _Cell(value_414)
                                                    value_416 = _Vector([value_415], 1)
                                                    local_t2p_l230_8e22a7c75d_416 = _roots.bind(_Cell(value_416))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_418 = _roots.keep(local_t2p_l230_8e22a7c75d_416)
                                                value_419 = value_418
                                            return value_419
                                        value_420 = _roots.keep(value_413())
                                        value_421 = _Cell(value_420)
                                        _stmt_stack[-1].append(value_421)
                                        value_422 = _Cell("enhanceAccessError")
                                        _stmt_stack[-1].append(value_422)
                                        value_423 = _Cell(True)
                                        _stmt_stack[-1].append(value_423)
                                        value_424 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_410, value_412, value_421, value_422, value_423)
                                        _stmt_stack[-1].append(value_424)
                                        value_399 = value_424
                                    else:
                                        value_425 = local_t2p_l229_5aaa784563_386.get()
                                        _stmt_stack[-1].append(value_425)
                                        value_399 = value_425
                                    raise _Thrown("_exception_e18b50ad06c684", value_399, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_222:
                    value_221 = value_222
                if not isinstance(value_221, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_221):
                            pass
                    except BaseException as value_222:
                        value_221 = value_222
                if value_221 is not None:
                    raise value_221
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_426)
                raise _Return(value_426)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_bfcb39ce9e = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_11_bfcb39ce9e(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_11_bfcb39ce9e"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_bfcb39ce9e, unit_17c2fe8cd71e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_bfcb39ce9e:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_bfcb39ce9e = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l268_7121389634_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l269_2fffba3d24_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l270_e75ef8568a_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l270_e75ef8568a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_method__f53b951f50(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a3d0911ae = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a3d0911ae(state, local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, local_t2p_l380_2a14d53fa9_3, local_t2p_l381_1f63369ed3_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a3d0911ae"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a3d0911ae, unit_22cf4059b657, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a3d0911ae:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a3d0911ae = True
    with state._heap.frame(state, (local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, local_t2p_l380_2a14d53fa9_3, local_t2p_l381_1f63369ed3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l381_1f63369ed3_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l377_3c3776ac74_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l378_4cbf8bf8ea_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l379_bc5cb47596_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l380_2a14d53fa9_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3d16419b28(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture3.get()
                        value_26 = _Cell(value_25)
                        return value_16(value_19, value_22, value_24, value_26)
                    return _Function(unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3d16419b28, invoke, clone, state._function_code(unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3d16419b28), (state, capture0, capture1, capture2, capture3,))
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1258_ec07aa5568 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1258_ec07aa5568(state, local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, local_t2p_l392_0156687b58_2, local_t2p_l393_684f42a4bb_3, local_t2p_l394_ee865972b1_4, local_t2p_l395_a63f6b0a08_5, local_t2p_l396_9ca710b6bd_6, local_t2p_l397_42544d1d8d_7):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1258_ec07aa5568"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1258_ec07aa5568, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c99dae8318a7, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1258_ec07aa5568:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1258_ec07aa5568 = True
    with state._heap.frame(state, (local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, local_t2p_l392_0156687b58_2, local_t2p_l393_684f42a4bb_3, local_t2p_l394_ee865972b1_4, local_t2p_l395_a63f6b0a08_5, local_t2p_l396_9ca710b6bd_6, local_t2p_l397_42544d1d8d_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("key")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l398_6356d2a8f4_11 = value_11
                _roots.scopes[-1].append(local_t2p_l398_6356d2a8f4_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("impl")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l399_3667e9a70a_15 = value_15
                _roots.scopes[-1].append(local_t2p_l399_3667e9a70a_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l391_0a6d4143c5_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("props")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l392_0156687b58_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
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
                if value_31:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l391_0a6d4143c5_1.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("props")
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l400_502dc902b0_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l400_502dc902b0_35)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_37 = local_t2p_l392_0156687b58_2.get()
                                local_t2p_l401_708029a851_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l401_708029a851_37)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l400_502dc902b0_35
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l401_708029a851_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_40, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l402_f15f260e94_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l402_f15f260e94_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l402_f15f260e94_43
                                value_46 = value_45.tag
                                value_47 = value_46 == 0
                                value_48 = value_47
                                if not value_47:
                                    value_49 = local_t2p_l402_f15f260e94_43
                                    value_50 = value_49.tag
                                    value_51 = value_50 == 1
                                    value_48 = value_51
                                if value_48:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_53():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_54)
                                                        local_t2p_l403_6b35d8057f_54 = value_54
                                                        _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_54)
                                                    with _roots.heap.statement_context:
                                                        value_56 = local_t2p_l403_6b35d8057f_54
                                                        value_57 = _Cell(value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _Cell("type")
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = "service"
                                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_57, value_58, value_61)
                                                    value_63 = local_t2p_l403_6b35d8057f_54
                                                    value_64 = value_63
                                                return value_64
                                            value_65 = _roots.keep(value_53())
                                            local_t2p_l404_5f22ac6c13_65 = value_65
                                            _roots.scopes[-1].append(local_t2p_l404_5f22ac6c13_65)
                                        _stmt_stack.append([])
                                        try:
                                            value_67 = local_t2p_l400_502dc902b0_35
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = local_t2p_l401_708029a851_37
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = local_t2p_l404_5f22ac6c13_65
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell(True)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_68, value_70, value_72, value_73)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_75 = local_t2p_l404_5f22ac6c13_65
                                        value_76 = value_75
                                    value_52 = value_76
                                else:
                                    value_77 = local_t2p_l402_f15f260e94_43
                                    value_52 = value_77
                                value_78 = _roots.keep(value_52)
                            value_79 = _roots.keep(value_78)
                else:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l391_0a6d4143c5_1.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("props")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l392_0156687b58_2.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_84, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("type")
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = "service"
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_91, value_94)
                        value_96 = not (value_95)
                        value_97 = value_96
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_99)
                        if value_100:
                            _stmt_stack.append([])
                            try:
                                value_101 = _Cell("Error")
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(True)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_101, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_105 = "property \""
                                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = local_t2p_l392_0156687b58_2.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_107, value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _Cell(value_112)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = "\" is already declared as "
                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = local_t2p_l391_0a6d4143c5_1.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell("props")
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l392_0156687b58_2.get()
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_121, value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = _Cell("type")
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_125, value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = ""
                                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = _Cell(value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_130, value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_116, value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_113, value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _roots.keep(_Vector([value_139], 1))
                                        local_t2p_l405_1e5446f27f_140 = _roots.bind(_Cell(value_140))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_142 = _roots.keep(local_t2p_l405_1e5446f27f_140)
                                    value_143 = value_142
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_104, value_144)
                                _stmt_stack[-1].append(value_145)
                                raise _Thrown("_exception_e18b50ad06c684", value_145, True)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_146 = local_t2p_l391_0a6d4143c5_1.get()
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("props")
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l406_d8306e591d_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l406_d8306e591d_149)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_151 = local_t2p_l392_0156687b58_2.get()
                        local_t2p_l407_abe4c55afc_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_151)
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
                                    value_153 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_153)
                                    local_t2p_l408_0278637f05_153 = value_153
                                    _roots.scopes[-1].append(local_t2p_l408_0278637f05_153)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_155 = local_t2p_l408_0278637f05_153
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell("type")
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = "service"
                                    value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_156, value_157, value_160)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_162 = local_t2p_l408_0278637f05_153
                                value_163 = value_162
                            local_t2p_l409_9f61996219_163 = value_163
                            _roots.scopes[-1].append(local_t2p_l409_9f61996219_163)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_165 = local_t2p_l406_d8306e591d_149
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = local_t2p_l407_abe4c55afc_151
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l409_9f61996219_163
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(True)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_166, value_168, value_170, value_171)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_173 = local_t2p_l409_9f61996219_163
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
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l391_0a6d4143c5_1.get()
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("ctx")
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_177, value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell("symbols")
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("symbols")
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_182, value_183, value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell("root")
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_186, value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_180, value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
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
                        value_201 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_191, value_200)
                        _stmt_stack[-1].append(value_201)
                        local_t2p_l410_988862de5b_201 = value_201
                        _roots.scopes[-1].append(local_t2p_l410_988862de5b_201)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = local_t2p_l392_0156687b58_2.get()
                        local_t2p_l411_d1da75cbbd_203 = value_203
                        _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_203)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_205 = local_t2p_l410_988862de5b_201
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = local_t2p_l411_d1da75cbbd_203
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_206, value_208)
                            _stmt_stack[-1].append(value_209)
                            local_t2p_l412_d6f2a82f83_209 = value_209
                            _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_209)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_211 = local_t2p_l412_d6f2a82f83_209
                        value_212 = value_211.tag
                        value_213 = value_212 == 0
                        value_214 = value_213
                        if not value_213:
                            value_215 = local_t2p_l412_d6f2a82f83_209
                            value_216 = value_215.tag
                            value_217 = value_216 == 1
                            value_214 = value_217
                        if value_214:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_219 = _Cell("Symbol")
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(True)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_219, value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_225 = local_t2p_l392_0156687b58_2.get()
                                            value_226 = _Cell(value_225)
                                            value_227 = _Vector([value_226], 1)
                                            local_t2p_l413_db0194291d_227 = _roots.bind(_Cell(value_227))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_229 = _roots.keep(local_t2p_l413_db0194291d_227)
                                        value_230 = value_229
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _Cell("Symbol")
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = _Cell(True)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_222, value_224, value_231, value_232, value_233)
                                    _stmt_stack[-1].append(value_234)
                                    local_t2p_l414_2e85eb511f_234 = value_234
                                    _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_234)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_236 = local_t2p_l410_988862de5b_201
                                    value_237 = _Cell(value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = local_t2p_l411_d1da75cbbd_203
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = local_t2p_l414_2e85eb511f_234
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell(True)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_237, value_239, value_241, value_242)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_244 = local_t2p_l414_2e85eb511f_234
                                value_245 = value_244
                            value_218 = value_245
                        else:
                            value_246 = local_t2p_l412_d6f2a82f83_209
                            value_218 = value_246
                        value_247 = _roots.keep(value_218)
                    value_248 = _roots.keep(value_247)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_249 = local_t2p_l398_6356d2a8f4_11
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = local_t2p_l391_0a6d4143c5_1.get()
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell("ctx")
                _stmt_stack[-1].append(value_253)
                value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_252, value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell("symbols")
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell("symbols")
                _stmt_stack[-1].append(value_259)
                value_260 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_257, value_258, value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("isolate")
                _stmt_stack[-1].append(value_262)
                value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_261, value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_255, value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = local_t2p_l392_0156687b58_2.get()
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_266, value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_250, value_270)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_272 = local_t2p_l399_3667e9a70a_15
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_274 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_274)
                        local_t2p_l415_301f0c8f2d_274 = value_274
                        _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_274)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_276 = local_t2p_l415_301f0c8f2d_274
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell("uid")
                        _stmt_stack[-1].append(value_278)
                        with _roots.heap.scope_context:
                            try:
                                value_279 = local_t2p_l391_0a6d4143c5_1.get()
                                local_t2p_l416_80449e707c_279 = value_279
                                _roots.scopes[-1].append(local_t2p_l416_80449e707c_279)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_281 = "_implCounter"
                                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
                                local_t2p_l417_d86c330bbb_282 = value_282
                                _roots.scopes[-1].append(local_t2p_l417_d86c330bbb_282)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_284 = local_t2p_l416_80449e707c_279
                                value_285 = _Cell(value_284)
                                _stmt_stack[-1].append(value_285)
                                value_286 = local_t2p_l417_d86c330bbb_282
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_285, value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = _Cell(value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_289)
                                _stmt_stack[-1].append(value_290)
                                local_t2p_l418_86f5d81ddc_290 = value_290
                                _roots.scopes[-1].append(local_t2p_l418_86f5d81ddc_290)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_292 = local_t2p_l418_86f5d81ddc_290
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = _Cell(1.0)
                                _stmt_stack[-1].append(value_294)
                                value_295 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_293, value_294)
                                _stmt_stack[-1].append(value_295)
                                local_t2p_l419_2e543eb58d_295 = value_295
                                _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_295)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_297 = local_t2p_l416_80449e707c_279
                                value_298 = _Cell(value_297)
                                _stmt_stack[-1].append(value_298)
                                value_299 = local_t2p_l417_d86c330bbb_282
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = local_t2p_l419_2e543eb58d_295
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = _Cell(True)
                                _stmt_stack[-1].append(value_303)
                                value_304 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_298, value_300, value_302, value_303)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_305 = local_t2p_l419_2e543eb58d_295
                            value_306 = value_305
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_277, value_278, value_307)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_309 = local_t2p_l415_301f0c8f2d_274
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("name")
                        _stmt_stack[-1].append(value_311)
                        value_312 = local_t2p_l392_0156687b58_2.get()
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_310, value_311, value_313)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_315 = local_t2p_l415_301f0c8f2d_274
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell("value")
                        _stmt_stack[-1].append(value_317)
                        value_318 = local_t2p_l393_684f42a4bb_3.get()
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_316, value_317, value_319)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_321 = local_t2p_l415_301f0c8f2d_274
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell("ctx")
                        _stmt_stack[-1].append(value_323)
                        value_324 = local_t2p_l391_0a6d4143c5_1.get()
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell("ctx")
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_325, value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_322, value_323, value_328)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_330 = local_t2p_l415_301f0c8f2d_274
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell("check")
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l394_ee865972b1_4.get()
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_331, value_332, value_334)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_336 = local_t2p_l415_301f0c8f2d_274
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell("isolate")
                        _stmt_stack[-1].append(value_338)
                        value_339 = local_t2p_l398_6356d2a8f4_11
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_337, value_338, value_342)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_344 = local_t2p_l415_301f0c8f2d_274
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("dependents")
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell("Set")
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell(True)
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_347, value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        with _roots.heap.scope_context:
                            try:
                                value_351 = _Vector([], 0)
                                local_t2p_l420_2323411c5e_351 = _roots.bind(_Cell(value_351))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_353 = _roots.keep(local_t2p_l420_2323411c5e_351)
                            value_354 = value_353
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_350, value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_345, value_346, value_357)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_359 = local_t2p_l415_301f0c8f2d_274
                    value_360 = value_359
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_273, value_361)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_363 = local_t2p_l391_0a6d4143c5_1.get()
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = _Cell("store")
                _stmt_stack[-1].append(value_365)
                value_366 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_364, value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = local_t2p_l398_6356d2a8f4_11
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                value_372 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_367, value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell(value_372)
                _stmt_stack[-1].append(value_373)
                value_374 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_373)
                if value_374:
                    _stmt_stack.append([])
                    try:
                        value_375 = _Cell("Error")
                        _stmt_stack[-1].append(value_375)
                        value_376 = _Cell(True)
                        _stmt_stack[-1].append(value_376)
                        value_377 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_375, value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_379 = "service \""
                                value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_379,))
                                _stmt_stack[-1].append(value_380)
                                value_381 = _Cell(value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = local_t2p_l392_0156687b58_2.get()
                                _stmt_stack[-1].append(value_382)
                                value_383 = _Cell(value_382)
                                _stmt_stack[-1].append(value_383)
                                value_384 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_383)
                                _stmt_stack[-1].append(value_384)
                                value_385 = _Cell(value_384)
                                _stmt_stack[-1].append(value_385)
                                value_386 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_381, value_385)
                                _stmt_stack[-1].append(value_386)
                                value_387 = _Cell(value_386)
                                _stmt_stack[-1].append(value_387)
                                value_388 = "\" has been registered at <"
                                value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
                                _stmt_stack[-1].append(value_389)
                                value_390 = _Cell(value_389)
                                _stmt_stack[-1].append(value_390)
                                value_391 = local_t2p_l391_0a6d4143c5_1.get()
                                _stmt_stack[-1].append(value_391)
                                value_392 = _Cell(value_391)
                                _stmt_stack[-1].append(value_392)
                                value_393 = _Cell("store")
                                _stmt_stack[-1].append(value_393)
                                value_394 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_392, value_393)
                                _stmt_stack[-1].append(value_394)
                                value_395 = _Cell(value_394)
                                _stmt_stack[-1].append(value_395)
                                value_396 = local_t2p_l398_6356d2a8f4_11
                                value_397 = _Cell(value_396)
                                _stmt_stack[-1].append(value_397)
                                value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_397)
                                _stmt_stack[-1].append(value_398)
                                value_399 = _Cell(value_398)
                                _stmt_stack[-1].append(value_399)
                                value_400 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_395, value_399)
                                _stmt_stack[-1].append(value_400)
                                value_401 = _Cell(value_400)
                                _stmt_stack[-1].append(value_401)
                                value_402 = _Cell("ctx")
                                _stmt_stack[-1].append(value_402)
                                value_403 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_401, value_402)
                                _stmt_stack[-1].append(value_403)
                                value_404 = _Cell(value_403)
                                _stmt_stack[-1].append(value_404)
                                value_405 = _Cell("fiber")
                                _stmt_stack[-1].append(value_405)
                                value_406 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_404, value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = _Cell(value_406)
                                _stmt_stack[-1].append(value_407)
                                value_408 = _Cell("name")
                                _stmt_stack[-1].append(value_408)
                                value_409 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_407, value_408)
                                _stmt_stack[-1].append(value_409)
                                value_410 = _Cell(value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_410)
                                _stmt_stack[-1].append(value_411)
                                value_412 = _Cell(value_411)
                                _stmt_stack[-1].append(value_412)
                                value_413 = ">"
                                value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                                _stmt_stack[-1].append(value_414)
                                value_415 = _Cell(value_414)
                                _stmt_stack[-1].append(value_415)
                                value_416 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_412, value_415)
                                _stmt_stack[-1].append(value_416)
                                value_417 = _Cell(value_416)
                                _stmt_stack[-1].append(value_417)
                                value_418 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_390, value_417)
                                _stmt_stack[-1].append(value_418)
                                value_419 = _Cell(value_418)
                                _stmt_stack[-1].append(value_419)
                                value_420 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_387, value_419)
                                _stmt_stack[-1].append(value_420)
                                value_421 = _Cell(value_420)
                                _stmt_stack[-1].append(value_421)
                                value_422 = _roots.keep(_Vector([value_421], 1))
                                local_t2p_l421_8683cd7679_422 = _roots.bind(_Cell(value_422))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_424 = _roots.keep(local_t2p_l421_8683cd7679_422)
                            value_425 = value_424
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        value_427 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_378, value_426)
                        _stmt_stack[-1].append(value_427)
                        raise _Thrown("_exception_e18b50ad06c684", value_427, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_428 = local_t2p_l391_0a6d4143c5_1.get()
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = _Cell("store")
                        _stmt_stack[-1].append(value_430)
                        value_431 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_429, value_430)
                        _stmt_stack[-1].append(value_431)
                        local_t2p_l422_e0d8907585_431 = value_431
                        _roots.scopes[-1].append(local_t2p_l422_e0d8907585_431)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_433 = local_t2p_l398_6356d2a8f4_11
                        value_434 = _Cell(value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_434)
                        _stmt_stack[-1].append(value_435)
                        local_t2p_l423_fc274b76e1_435 = value_435
                        _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_435)
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_437 = local_t2p_l399_3667e9a70a_15
                            value_438 = _Cell(value_437)
                            _stmt_stack[-1].append(value_438)
                            value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                            _stmt_stack[-1].append(value_439)
                            local_t2p_l424_7b20a309d4_439 = value_439
                            _roots.scopes[-1].append(local_t2p_l424_7b20a309d4_439)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_441 = local_t2p_l422_e0d8907585_431
                            value_442 = _Cell(value_441)
                            _stmt_stack[-1].append(value_442)
                            value_443 = local_t2p_l423_fc274b76e1_435
                            value_444 = _Cell(value_443)
                            _stmt_stack[-1].append(value_444)
                            value_445 = local_t2p_l424_7b20a309d4_439
                            value_446 = _Cell(value_445)
                            _stmt_stack[-1].append(value_446)
                            value_447 = _Cell(True)
                            _stmt_stack[-1].append(value_447)
                            value_448 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_442, value_444, value_446, value_447)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_449 = local_t2p_l424_7b20a309d4_439
                        value_450 = value_449
                    value_451 = _roots.keep(value_450)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_452 = local_t2p_l391_0a6d4143c5_1.get()
                        _stmt_stack[-1].append(value_452)
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        value_454 = _Cell("ctx")
                        _stmt_stack[-1].append(value_454)
                        value_455 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_453, value_454)
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = _Cell("fiber")
                        _stmt_stack[-1].append(value_457)
                        value_458 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_456, value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = _Cell(value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell("provisions")
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_459, value_460)
                        _stmt_stack[-1].append(value_461)
                        local_t2p_l425_ecf64a3b95_461 = value_461
                        _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_461)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_463 = local_t2p_l425_ecf64a3b95_461
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = "add"
                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_464, value_467)
                        _stmt_stack[-1].append(value_468)
                        local_t2p_l426_7af04a8f4d_468 = value_468
                        _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_468)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_470 = local_t2p_l425_ecf64a3b95_461
                        value_471 = _Cell(value_470)
                        _stmt_stack[-1].append(value_471)
                        value_472 = local_t2p_l426_7af04a8f4d_468
                        value_473 = _Cell(value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_471, value_473)
                        _stmt_stack[-1].append(value_474)
                        local_t2p_l427_7597dba74e_474 = value_474
                        _roots.scopes[-1].append(local_t2p_l427_7597dba74e_474)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_476 = local_t2p_l427_7597dba74e_474
                    value_477 = _Cell(value_476)
                    _stmt_stack[-1].append(value_477)
                    value_478 = local_t2p_l425_ecf64a3b95_461
                    value_479 = _Cell(value_478)
                    _stmt_stack[-1].append(value_479)
                    value_480 = local_t2p_l426_7af04a8f4d_468
                    value_481 = _Cell(value_480)
                    _stmt_stack[-1].append(value_481)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_482 = local_t2p_l399_3667e9a70a_15
                            value_483 = _Cell(value_482)
                            _stmt_stack[-1].append(value_483)
                            value_484 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_483)
                            _stmt_stack[-1].append(value_484)
                            value_485 = _Cell(value_484)
                            _stmt_stack[-1].append(value_485)
                            value_486 = _roots.keep(_Vector([value_485], 1))
                            local_t2p_l428_bb839307d8_486 = _roots.bind(_Cell(value_486))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_488 = _roots.keep(local_t2p_l428_bb839307d8_486)
                        value_489 = value_488
                    value_490 = _Cell(value_489)
                    _stmt_stack[-1].append(value_490)
                    value_491 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_477, value_479, value_481, value_490)
                    _stmt_stack[-1].append(value_491)
                    value_492 = value_491
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_493 = local_t2p_l391_0a6d4143c5_1.get()
                _stmt_stack[-1].append(value_493)
                value_494 = _Cell(value_493)
                _stmt_stack[-1].append(value_494)
                value_495 = _Cell("ctx")
                _stmt_stack[-1].append(value_495)
                value_496 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_494, value_495)
                _stmt_stack[-1].append(value_496)
                value_497 = _Cell(value_496)
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell("fiber")
                _stmt_stack[-1].append(value_498)
                value_499 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_497, value_498)
                _stmt_stack[-1].append(value_499)
                value_500 = _Cell(value_499)
                _stmt_stack[-1].append(value_500)
                value_501 = _Cell("state")
                _stmt_stack[-1].append(value_501)
                value_502 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_500, value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell(value_502)
                _stmt_stack[-1].append(value_503)
                value_504 = 2.0
                value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_504,))
                _stmt_stack[-1].append(value_505)
                value_506 = _Cell(value_505)
                _stmt_stack[-1].append(value_506)
                value_507 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_503, value_506)
                value_508 = value_507
                value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_508,))
                _stmt_stack[-1].append(value_509)
                value_510 = _Cell(value_509)
                _stmt_stack[-1].append(value_510)
                value_511 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_510)
                if value_511:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_512 = local_t2p_l391_0a6d4143c5_1.get()
                                local_t2p_l429_566fb868c4_512 = value_512
                                _roots.scopes[-1].append(local_t2p_l429_566fb868c4_512)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_514 = local_t2p_l429_566fb868c4_512
                                value_515 = _Cell(value_514)
                                _stmt_stack[-1].append(value_515)
                                value_516 = "notify"
                                value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_516,))
                                _stmt_stack[-1].append(value_517)
                                value_518 = _Cell(value_517)
                                _stmt_stack[-1].append(value_518)
                                value_519 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_515, value_518)
                                _stmt_stack[-1].append(value_519)
                                local_t2p_l430_688a88d892_519 = value_519
                                _roots.scopes[-1].append(local_t2p_l430_688a88d892_519)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_521 = local_t2p_l429_566fb868c4_512
                                value_522 = _Cell(value_521)
                                _stmt_stack[-1].append(value_522)
                                value_523 = local_t2p_l430_688a88d892_519
                                value_524 = _Cell(value_523)
                                _stmt_stack[-1].append(value_524)
                                value_525 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_522, value_524)
                                _stmt_stack[-1].append(value_525)
                                local_t2p_l431_a3c7a6ae7b_525 = value_525
                                _roots.scopes[-1].append(local_t2p_l431_a3c7a6ae7b_525)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_527 = local_t2p_l431_a3c7a6ae7b_525
                            value_528 = _Cell(value_527)
                            _stmt_stack[-1].append(value_528)
                            value_529 = local_t2p_l429_566fb868c4_512
                            value_530 = _Cell(value_529)
                            _stmt_stack[-1].append(value_530)
                            value_531 = local_t2p_l430_688a88d892_519
                            value_532 = _Cell(value_531)
                            _stmt_stack[-1].append(value_532)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_533 = local_t2p_l392_0156687b58_2.get()
                                            value_534 = _Cell(value_533)
                                            value_535 = _Vector([value_534], 1)
                                            local_t2p_l432_a407c87dff_535 = _roots.bind(_Cell(value_535))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_537 = _roots.keep(local_t2p_l432_a407c87dff_535)
                                        value_538 = value_537
                                    value_539 = _Cell(value_538)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_539)
                                    _stmt_stack[-1].append(value_540)
                                    value_541 = _Cell(value_540)
                                    _stmt_stack[-1].append(value_541)
                                    value_542 = _roots.keep(_Vector([value_541], 1))
                                    local_t2p_l433_9754cc4ce1_542 = _roots.bind(_Cell(value_542))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_544 = _roots.keep(local_t2p_l433_9754cc4ce1_542)
                                value_545 = value_544
                            value_546 = _Cell(value_545)
                            _stmt_stack[-1].append(value_546)
                            value_547 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_528, value_530, value_532, value_546)
                            _stmt_stack[-1].append(value_547)
                            value_548 = value_547
                    except (_Return, _Thrown) as _stmt_error:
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
                value_549 = _Cell("")
                _stmt_stack[-1].append(value_549)
                value_550 = _Cell(0.0)
                _stmt_stack[-1].append(value_550)
                value_551 = local_t2p_l391_0a6d4143c5_1.get()
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell(value_551)
                _stmt_stack[-1].append(value_552)
                value_553 = local_t2p_l392_0156687b58_2.get()
                _stmt_stack[-1].append(value_553)
                value_554 = _Cell(value_553)
                _stmt_stack[-1].append(value_554)
                value_555 = local_t2p_l399_3667e9a70a_15
                value_556 = _Cell(value_555)
                _stmt_stack[-1].append(value_556)
                value_557 = local_t2p_l390_a7b6cdc305_0.get()
                _stmt_stack[-1].append(value_557)
                value_558 = _Cell(value_557)
                _stmt_stack[-1].append(value_558)
                def value_559(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_a_f2cd4554bf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_560 = capture0.get()
                        value_561 = _storage._copy_e18b50ad06c684(value_560, True)
                        value_562 = _Cell(value_561)
                        value_563 = capture1.get()
                        value_564 = _storage._copy_e18b50ad06c684(value_563, True)
                        value_565 = _Cell(value_564)
                        value_566 = capture2.get()
                        value_567 = _Cell(value_566)
                        value_568 = capture3.get()
                        value_569 = _Cell(value_568)
                        return value_559(value_562, value_565, value_567, value_569)
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_a_f2cd4554bf, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_async_a_f2cd4554bf), (state, capture0, capture1, capture2, capture3,))
                value_570 = _roots.keep(value_559(value_552, value_554, value_556, value_558))
                value_571 = _Cell(value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_549, value_550, value_571)
                _stmt_stack[-1].append(value_572)
                raise _Return(value_572)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_573)
                raise _Return(value_573)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_ddc4795334 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_ddc4795334(state, local_t2p_l662_a458eb8ed8_0, local_t2p_l663_97fcd78a94_1, local_t2p_l664_0e5f0726fa_2, local_t2p_l665_f03452befc_3, local_t2p_l666_e16dd55cc3_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_ddc4795334"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_ddc4795334, unit_0318d9b8e7b9, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_bfeebae9a157, unit_c99dae8318a7, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_ddc4795334:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_ddc4795334 = True
    with state._heap.frame(state, (local_t2p_l662_a458eb8ed8_0, local_t2p_l663_97fcd78a94_1, local_t2p_l664_0e5f0726fa_2, local_t2p_l665_f03452befc_3, local_t2p_l666_e16dd55cc3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l666_e16dd55cc3_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l664_0e5f0726fa_2.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l667_78a377b956_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l667_78a377b956_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l667_78a377b956_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "accessor"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l668_105b601752_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l668_105b601752_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l667_78a377b956_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l668_105b601752_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l669_b5eb9cb06d_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l669_b5eb9cb06d_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l669_b5eb9cb06d_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l667_78a377b956_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l668_105b601752_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l666_e16dd55cc3_4.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("value_16632")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l670_82db0306ec_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l670_82db0306ec_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l670_82db0306ec_36
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell("get")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell("get")
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(True)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l665_f03452befc_3.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l666_e16dd55cc3_4.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell("getTarget_16490")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_49, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l666_e16dd55cc3_4.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell("key_16627")
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_54, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    def value_58(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_398c1e5c12(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_59 = capture0.get()
                                            value_60 = _Cell(value_59)
                                            value_61 = capture1.get()
                                            value_62 = _Cell(value_61)
                                            value_63 = capture2.get()
                                            value_64 = _Cell(value_63)
                                            return value_58(value_60, value_62, value_64)
                                        return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_398c1e5c12, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_398c1e5c12), (state, capture0, capture1, capture2,))
                                    value_65 = _roots.keep(value_58(value_47, value_52, value_57))
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_41, value_42, value_43, value_44, value_45, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_39, value_40, value_68)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l670_82db0306ec_36
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell("set")
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell("set")
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(True)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l665_f03452befc_3.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l666_e16dd55cc3_4.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell("getTarget_16490")
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_81, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l666_e16dd55cc3_4.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("key_16627")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    def value_90(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_91 = capture0.get()
                                            value_92 = _Cell(value_91)
                                            value_93 = capture1.get()
                                            value_94 = _Cell(value_93)
                                            value_95 = capture2.get()
                                            value_96 = _Cell(value_95)
                                            return value_90(value_92, value_94, value_96)
                                        return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_155884ef7d), (state, capture0, capture1, capture2,))
                                    value_97 = _roots.keep(value_90(value_79, value_84, value_89))
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_73, value_74, value_75, value_76, value_77, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_71, value_72, value_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_102 = local_t2p_l670_82db0306ec_36
                                value_103 = value_102
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _roots.keep(_Vector([value_35, value_104], 2))
                            local_t2p_l671_de96e09137_105 = _roots.bind(_Cell(value_105))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_107 = _roots.keep(local_t2p_l671_de96e09137_105)
                        value_108 = value_107
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_112)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l666_e16dd55cc3_4.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l662_a458eb8ed8_0.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l663_97fcd78a94_1.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l664_0e5f0726fa_2.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l665_f03452befc_3.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                def value_124(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_58184793e6(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_125 = capture0.get()
                        value_126 = _storage._copy_e18b50ad06c684(value_125, True)
                        value_127 = _Cell(value_126)
                        value_128 = capture1.get()
                        value_129 = _storage._copy_e18b50ad06c684(value_128, True)
                        value_130 = _Cell(value_129)
                        value_131 = capture2.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture3.get()
                        value_134 = _Cell(value_133)
                        return value_124(value_127, value_130, value_132, value_134)
                    return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_58184793e6, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_58184793e6), (state, capture0, capture1, capture2, capture3,))
                value_135 = _roots.keep(value_124(value_117, value_119, value_121, value_123))
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_115, value_136)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42(state, local_t2p_l687_bc56bf406b_0, local_t2p_l688_493fa9e565_1, local_t2p_l689_b1b645e8d3_2, local_t2p_l690_e5fb00f723_3, local_t2p_l691_23161ab220_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42, unit_22cf4059b657, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_836bebef42 = True
    with state._heap.frame(state, (local_t2p_l687_bc56bf406b_0, local_t2p_l688_493fa9e565_1, local_t2p_l689_b1b645e8d3_2, local_t2p_l690_e5fb00f723_3, local_t2p_l691_23161ab220_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l691_23161ab220_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("key_16627")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l691_23161ab220_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l691_23161ab220_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l687_bc56bf406b_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l688_493fa9e565_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l689_b1b645e8d3_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l690_e5fb00f723_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_generat_3eecd629b3(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_generat_3eecd629b3, invoke, clone, state._function_code(unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_generat_3eecd629b3), (state, capture0, capture1, capture2, capture3,))
                value_35 = _roots.keep(value_24(value_17, value_19, value_21, value_23))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_db4a5cdb96 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_db4a5cdb96(state, local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2, local_t2p_l763_8a8c0ae1d2_3, local_t2p_l764_cc48d4c60a_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_db4a5cdb96"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_db4a5cdb96, unit_17c2fe8cd71e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_db4a5cdb96:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_db4a5cdb96 = True
    with state._heap.frame(state, (local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2, local_t2p_l763_8a8c0ae1d2_3, local_t2p_l764_cc48d4c60a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l764_cc48d4c60a_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("entries_16389")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l764_cc48d4c60a_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l764_cc48d4c60a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l760_affd952862_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l761_f1fa3d661f_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l762_958dc011ef_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l763_8a8c0ae1d2_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_29b3d1836f), (state, capture0, capture1, capture2, capture3,))
                value_35 = _roots.keep(value_24(value_17, value_19, value_21, value_23))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_3d6854b151 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_3d6854b151(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_3d6854b151"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_3d6854b151, unit_1e10c5c55ee0, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_3d6854b151:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_9 as unit_1e10c5c55ee0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_3d6854b151 = True
    with state._heap.frame(state, (local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l818_9c61db4393_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l819_ac1b72ef0e_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l820_155c17c366_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l820_155c17c366_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_method__fc3ba81c29(state, value_5, value_7, value_12, value_17)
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
