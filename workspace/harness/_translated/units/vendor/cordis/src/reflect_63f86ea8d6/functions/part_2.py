# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516 = False
def fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516"
    global _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_b692c8740207, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516:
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
        _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516 = True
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
                                                        value_24 = state.global_vendor_cordis_src_reflect_ts_RESERVED_WO_67076d79f3.get()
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c, unit_1e10c5c55ee0, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_9 as unit_1e10c5c55ee0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c = True
    with state._heap.frame(state, (local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l160_dba3228c45_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l162_8080691cd2_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l159_6525af1b89_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l162_8080691cd2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_createAcces_0e56cd7028(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2(state, local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2, local_t2p_l240_b2de68daa3_3, local_t2p_l241_ea025e53d8_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2, unit_af5f5a333bcf, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2 = True
    with state._heap.frame(state, (local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2, local_t2p_l240_b2de68daa3_3, local_t2p_l241_ea025e53d8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l237_c486ecb3d7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l241_ea025e53d8_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l238_82cc8a8f4f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l239_4a1fc9c484_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l241_ea025e53d8_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l241_ea025e53d8_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l241_ea025e53d8_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006(state, local_t2p_l254_9eb1c5a67d_0, local_t2p_l255_f3b5395029_1, local_t2p_l256_f6bd75e590_2, local_t2p_l257_5f50f1db47_3, local_t2p_l258_e93f55970c_4, local_t2p_l259_a965fa378c_5, local_t2p_l260_14554628c3_6, local_t2p_l261_2cf8e99793_7, local_t2p_l262_1a84a42345_8):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006, unit_621a3ceec29a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006 = True
    with state._heap.frame(state, (local_t2p_l254_9eb1c5a67d_0, local_t2p_l255_f3b5395029_1, local_t2p_l256_f6bd75e590_2, local_t2p_l257_5f50f1db47_3, local_t2p_l258_e93f55970c_4, local_t2p_l259_a965fa378c_5, local_t2p_l260_14554628c3_6, local_t2p_l261_2cf8e99793_7, local_t2p_l262_1a84a42345_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l254_9eb1c5a67d_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l255_f3b5395029_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l256_f6bd75e590_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l257_5f50f1db47_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l258_e93f55970c_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l262_1a84a42345_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l259_a965fa378c_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l260_14554628c3_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_fn_1059_c0214a527b(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372(state, local_t2p_l418_86f5d81ddc_0, local_t2p_l419_2e543eb58d_1, local_t2p_l420_2323411c5e_2, local_t2p_l421_8683cd7679_3, local_t2p_l422_e0d8907585_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372, unit_73e301235121, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af5f5a333bcf, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372 = True
    with state._heap.frame(state, (local_t2p_l418_86f5d81ddc_0, local_t2p_l419_2e543eb58d_1, local_t2p_l420_2323411c5e_2, local_t2p_l421_8683cd7679_3, local_t2p_l422_e0d8907585_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_6 = local_t2p_l422_e0d8907585_4.get()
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
                                local_t2p_l423_fc274b76e1_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_11)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l423_fc274b76e1_11
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = "isolate"
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l424_7b20a309d4_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l424_7b20a309d4_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l423_fc274b76e1_11
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l424_7b20a309d4_18
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l425_ecf64a3b95_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = local_t2p_l425_ecf64a3b95_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l423_fc274b76e1_11
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l424_7b20a309d4_18
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l419_2e543eb58d_1.get()
                                    _stmt_stack[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l420_2323411c5e_2.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("isolate")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _roots.keep(_Vector([value_34, value_41], 2))
                                    local_t2p_l426_7af04a8f4d_42 = _roots.bind(_Cell(value_42))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = _roots.keep(local_t2p_l426_7af04a8f4d_42)
                                value_45 = value_44
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = value_47
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("reflect")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l427_7597dba74e_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l427_7597dba74e_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l427_7597dba74e_51
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = "notify"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_54, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l428_bb839307d8_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l428_bb839307d8_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l427_7597dba74e_51
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l428_bb839307d8_58
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_61, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l429_566fb868c4_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l429_566fb868c4_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = local_t2p_l429_566fb868c4_64
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l427_7597dba74e_51
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l428_bb839307d8_58
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_72 = local_t2p_l419_2e543eb58d_1.get()
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.get()
                                    value_74 = _Cell(value_73)
                                    value_75 = _Vector([value_74], 1)
                                    local_t2p_l430_688a88d892_75 = _roots.bind(_Cell(value_75))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_77 = _roots.keep(local_t2p_l430_688a88d892_75)
                                value_78 = value_77
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l431_a3c7a6ae7b_82 = _roots.bind(_Cell(value_82))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = _roots.keep(local_t2p_l431_a3c7a6ae7b_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_67, value_69, value_71, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l422_e0d8907585_4.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l418_86f5d81ddc_0.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l419_2e543eb58d_1.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l420_2323411c5e_2.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l421_8683cd7679_3.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                def value_99(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_100 = capture0.get()
                        value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                        value_102 = _Cell(value_101)
                        value_103 = capture1.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture2.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture3.get()
                        value_108 = _Cell(value_107)
                        return value_99(value_102, value_104, value_106, value_108)
                    return _Function(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf, invoke, clone, state._function_code(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf), (state, capture0, capture1, capture2, capture3,))
                value_109 = _roots.keep(value_99(value_92, value_94, value_96, value_98))
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_90, value_110)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4(state, local_t2p_l622_45ac3b43a3_0, local_t2p_l623_9ee99d117b_1, local_t2p_l624_a8286437f2_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4, unit_0318d9b8e7b9, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4 = True
    with state._heap.frame(state, (local_t2p_l622_45ac3b43a3_0, local_t2p_l623_9ee99d117b_1, local_t2p_l624_a8286437f2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l622_45ac3b43a3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l623_9ee99d117b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l624_a8286437f2_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l624_a8286437f2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77(state, local_t2p_l717_52e2ccf3b4_0, local_t2p_l718_7619bdef54_1, local_t2p_l719_923b901014_2, local_t2p_l720_5eb1284116_3, local_t2p_l721_7cc20d5e03_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77, unit_a28d0c353178, unit_bfeebae9a157
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77 = True
    with state._heap.frame(state, (local_t2p_l717_52e2ccf3b4_0, local_t2p_l718_7619bdef54_1, local_t2p_l719_923b901014_2, local_t2p_l720_5eb1284116_3, local_t2p_l721_7cc20d5e03_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l721_7cc20d5e03_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l721_7cc20d5e03_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l717_52e2ccf3b4_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l718_7619bdef54_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l719_923b901014_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l720_5eb1284116_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture3.get()
                        value_30 = _Cell(value_29)
                        return value_20(value_23, value_26, value_28, value_30)
                    return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a), (state, capture0, capture1, capture2, capture3,))
                value_31 = _roots.keep(value_20(value_13, value_15, value_17, value_19))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_7, value_11, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469(state, local_t2p_l865_9958778c42_0, local_t2p_l866_cb98f1d38d_1, local_t2p_l867_d5f4830ac0_2, local_t2p_l868_2819ecb2dc_3, local_t2p_l869_068c6b426f_4, local_t2p_l870_1c97df3b8c_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469, unit_486a33170457, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469 = True
    with state._heap.frame(state, (local_t2p_l865_9958778c42_0, local_t2p_l866_cb98f1d38d_1, local_t2p_l867_d5f4830ac0_2, local_t2p_l868_2819ecb2dc_3, local_t2p_l869_068c6b426f_4, local_t2p_l870_1c97df3b8c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l865_9958778c42_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l866_cb98f1d38d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l870_1c97df3b8c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l867_d5f4830ac0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l868_2819ecb2dc_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l870_1c97df3b8c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l870_1c97df3b8c_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193 = False
def fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193"
    global _linked_fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("NamespaceHandler")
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
