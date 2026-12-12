# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_c57be08f28 = False
def fn____tagcompiler_target_npm_catalog_eviden_c57be08f28(state, local_t2p_l43929_701ffddca9_0, local_t2p_l43930_dd91159f99_1, local_t2p_l43931_44b3d57ff6_2, local_t2p_l43932_fd0329178d_3, local_t2p_l43933_d2ccb5980b_4, local_t2p_l43934_dadac16c55_5, local_t2p_l43935_71e1e75c7d_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_c57be08f28"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_c57be08f28, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_c57be08f28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_c57be08f28 = True
    with state._heap.frame(state, (local_t2p_l43929_701ffddca9_0, local_t2p_l43930_dd91159f99_1, local_t2p_l43931_44b3d57ff6_2, local_t2p_l43932_fd0329178d_3, local_t2p_l43933_d2ccb5980b_4, local_t2p_l43934_dadac16c55_5, local_t2p_l43935_71e1e75c7d_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l43936_e1b844667f_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l43936_e1b844667f_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_13, value_15)
            with _roots.heap.statement_context:
                value_17 = _Cell("b")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l43937_29b7d186bc_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l43937_29b7d186bc_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l43936_e1b844667f_10.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l43934_dadac16c55_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l43937_29b7d186bc_19.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l43935_71e1e75c7d_6.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_37, value_40)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_62 = "object"
                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_62,))
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = local_t2p_l43936_e1b844667f_10.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell("a")
                                _roots.operands[-1].append(value_67)
                                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_66, value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_69)
                                value_71 = value_70
                                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_71,))
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_64, value_73)
                                value_75 = value_74
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_75,))
                                _roots.operands[-1].append(value_76)
                                local_t2p_l43940_ff9016d6df_76 = _roots.bind(_Cell(value_76))
                            value_78 = local_t2p_l43940_ff9016d6df_76.get()
                            _roots.operands[-1].append(value_78)
                            value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_80)
                            if value_81:
                                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                _roots.operands[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = local_t2p_l43936_e1b844667f_10.get()
                                _roots.operands[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _roots.operands[-1].append(value_86)
                                value_87 = _Cell("a")
                                _roots.operands[-1].append(value_87)
                                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_86, value_87)
                                _roots.operands[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _roots.operands[-1].append(value_89)
                                value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_84, value_89)
                                value_91 = _roots.keep(not (value_90))
                                value_92 = value_91
                                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_92,))
                                _roots.operands[-1].append(value_93)
                                value_82 = value_93
                            else:
                                value_94 = local_t2p_l43940_ff9016d6df_76.get()
                                _roots.operands[-1].append(value_94)
                                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                _roots.operands[-1].append(value_95)
                                value_82 = value_95
                            value_96 = _roots.keep(value_82)
                        local_t2p_l43941_f1ce6db83b_96 = _roots.bind(_Cell(value_96))
                    value_98 = local_t2p_l43941_f1ce6db83b_96.get()
                    _roots.operands[-1].append(value_98)
                    value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                    _roots.operands[-1].append(value_99)
                    value_100 = _Cell(value_99)
                    _roots.operands[-1].append(value_100)
                    value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_100)
                    if value_101:
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = local_t2p_l43936_e1b844667f_10.get()
                        _roots.operands[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _roots.operands[-1].append(value_106)
                        value_107 = _Cell("a")
                        _roots.operands[-1].append(value_107)
                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_106, value_107)
                        _roots.operands[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _roots.operands[-1].append(value_109)
                        value_110 = _Cell("key")
                        _roots.operands[-1].append(value_110)
                        value_111 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_109, value_110)
                        _roots.operands[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _roots.operands[-1].append(value_112)
                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472(state, value_104, value_112)
                        value_114 = _roots.keep(not (value_113))
                        value_115 = value_114
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_115,))
                        _roots.operands[-1].append(value_116)
                        value_102 = value_116
                    else:
                        value_117 = local_t2p_l43941_f1ce6db83b_96.get()
                        _roots.operands[-1].append(value_117)
                        value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                        _roots.operands[-1].append(value_118)
                        value_102 = value_118
                    value_119 = _roots.keep(value_102)
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_120)
                if value_121:
                    value_123 = local_t2p_l43929_701ffddca9_0.get()
                    _roots.operands[-1].append(value_123)
                    value_124 = _Cell(value_123)
                    _roots.operands[-1].append(value_124)
                    value_125 = _Cell("escape")
                    _roots.operands[-1].append(value_125)
                    value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_124, value_125)
                    _roots.operands[-1].append(value_126)
                    value_127 = _Cell(value_126)
                    _roots.operands[-1].append(value_127)
                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_128)
                    value_129 = _Cell(value_128)
                    _roots.operands[-1].append(value_129)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_130 = ""
                            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_130,))
                            _roots.operands[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _roots.operands[-1].append(value_132)
                            value_133 = local_t2p_l43936_e1b844667f_10.get()
                            _roots.operands[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _roots.operands[-1].append(value_134)
                            value_135 = _Cell("a")
                            _roots.operands[-1].append(value_135)
                            value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_134, value_135)
                            _roots.operands[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _roots.operands[-1].append(value_137)
                            value_138 = _Cell("key")
                            _roots.operands[-1].append(value_138)
                            value_139 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_137, value_138)
                            _roots.operands[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _roots.operands[-1].append(value_140)
                            value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_132, value_140)
                            _roots.operands[-1].append(value_141)
                            value_142 = _Cell(value_141)
                            _roots.operands[-1].append(value_142)
                            value_143 = _roots.keep(_Vector([value_142], 1))
                            local_t2p_l43942_ef068891f6_143 = _roots.bind(_Cell(value_143))
                        value_145 = _roots.keep(local_t2p_l43942_ef068891f6_143)
                        value_146 = _roots.keep(value_145)
                    value_147 = _Cell(value_146)
                    _roots.operands[-1].append(value_147)
                    value_148 = _Cell("escape")
                    _roots.operands[-1].append(value_148)
                    value_149 = _Cell(True)
                    _roots.operands[-1].append(value_149)
                    value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_127, value_129, value_147, value_148, value_149)
                    _roots.operands[-1].append(value_150)
                    value_122 = value_150
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_151 = local_t2p_l43937_29b7d186bc_19.get()
                            _roots.operands[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _roots.operands[-1].append(value_152)
                            value_153 = _Cell("b")
                            _roots.operands[-1].append(value_153)
                            value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_152, value_153)
                            _roots.operands[-1].append(value_154)
                            local_t2p_l43943_8d96097569_154 = _roots.bind(_Cell(value_154))
                        with _roots.heap.statement_context:
                            value_156 = local_t2p_l43943_8d96097569_154.get()
                            _roots.operands[-1].append(value_156)
                            value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                            _roots.operands[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _roots.operands[-1].append(value_158)
                            value_159 = "toString"
                            value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_159,))
                            _roots.operands[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _roots.operands[-1].append(value_161)
                            value_162 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_158, value_161)
                            _roots.operands[-1].append(value_162)
                            local_t2p_l43944_5109e8ea6f_162 = _roots.bind(_Cell(value_162))
                        with _roots.heap.statement_context:
                            value_164 = local_t2p_l43943_8d96097569_154.get()
                            _roots.operands[-1].append(value_164)
                            value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                            _roots.operands[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _roots.operands[-1].append(value_166)
                            value_167 = local_t2p_l43944_5109e8ea6f_162.get()
                            _roots.operands[-1].append(value_167)
                            value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                            _roots.operands[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _roots.operands[-1].append(value_169)
                            value_170 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_166, value_169)
                            _roots.operands[-1].append(value_170)
                            local_t2p_l43945_2447ab2c14_170 = _roots.bind(_Cell(value_170))
                        value_172 = local_t2p_l43945_2447ab2c14_170.get()
                        _roots.operands[-1].append(value_172)
                        value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                        _roots.operands[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _roots.operands[-1].append(value_174)
                        value_175 = local_t2p_l43943_8d96097569_154.get()
                        _roots.operands[-1].append(value_175)
                        value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                        _roots.operands[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _roots.operands[-1].append(value_177)
                        value_178 = local_t2p_l43944_5109e8ea6f_162.get()
                        _roots.operands[-1].append(value_178)
                        value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                        _roots.operands[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = 36.0
                                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_181,))
                                value_183 = _Cell(value_182)
                                value_184 = _Vector([value_183], 1)
                                local_t2p_l43946_c2db377d74_184 = _roots.bind(_Cell(value_184))
                            finally:
                                _roots.heap.poll()
                            value_186 = _roots.keep(local_t2p_l43946_c2db377d74_184)
                            value_187 = _roots.keep(value_186)
                        value_188 = _Cell(value_187)
                        _roots.operands[-1].append(value_188)
                        value_189 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_174, value_177, value_180, value_188)
                        _roots.operands[-1].append(value_189)
                        value_190 = _roots.keep(value_189)
                    value_122 = value_190
                _roots.operands[0].append(value_122)
                return value_122
            try:
                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_191)
                return value_191
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_103c48e737 = False
def fn____tagcompiler_target_npm_catalog_eviden_103c48e737(state, local_t2p_l43952_f1ecf3c502_0, local_t2p_l43953_62fa07d6d6_1, local_t2p_l43954_0e82032e0d_2, local_t2p_l43955_fdf2c1ff5d_3, local_t2p_l43956_e617c10ceb_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_103c48e737"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_103c48e737, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_103c48e737:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_103c48e737 = True
    with state._heap.frame(state, (local_t2p_l43952_f1ecf3c502_0, local_t2p_l43953_62fa07d6d6_1, local_t2p_l43954_0e82032e0d_2, local_t2p_l43955_fdf2c1ff5d_3, local_t2p_l43956_e617c10ceb_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("a")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l43957_da563ff036_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l43957_da563ff036_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_11, value_13)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l43957_da563ff036_8.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l43956_e617c10ceb_4.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_20, value_23)
            with _roots.heap.statement_context:
                value_43 = local_t2p_l43957_da563ff036_8.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("a")
                _roots.operands[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_44, value_45)
                _roots.operands[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            try:
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_3c38f32d47 = False
def fn____tagcompiler_target_npm_catalog_eviden_3c38f32d47(state, local_t2p_l44088_4a7cb830b3_0, local_t2p_l44089_dc974844bb_1, local_t2p_l44090_840650e933_2, local_t2p_l44091_7cedbf3e93_3, local_t2p_l44092_15ff2ae400_4, local_t2p_l44093_37fe830c52_5, local_t2p_l44094_685aceff49_6, local_t2p_l44095_bd34ed4923_7):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_3c38f32d47"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_3c38f32d47, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_3c38f32d47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_3c38f32d47 = True
    with state._heap.frame(state, (local_t2p_l44088_4a7cb830b3_0, local_t2p_l44089_dc974844bb_1, local_t2p_l44090_840650e933_2, local_t2p_l44091_7cedbf3e93_3, local_t2p_l44092_15ff2ae400_4, local_t2p_l44093_37fe830c52_5, local_t2p_l44094_685aceff49_6, local_t2p_l44095_bd34ed4923_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = _Cell("a")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l44096_db3a5f0c64_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l44096_db3a5f0c64_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_14, value_16)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l44096_db3a5f0c64_11.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44095_bd34ed4923_7.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_23, value_26)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_46 = local_t2p_l44088_4a7cb830b3_0.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("b")
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_47, value_48)
                        _roots.operands[-1].append(value_49)
                        local_t2p_l44099_d8a0e4788d_49 = _roots.bind(_Cell(value_49))
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l44099_d8a0e4788d_49.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = "call"
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_54,))
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_53, value_56)
                        _roots.operands[-1].append(value_57)
                        local_t2p_l44100_c31a8c9f12_57 = _roots.bind(_Cell(value_57))
                    with _roots.heap.statement_context:
                        value_59 = local_t2p_l44099_d8a0e4788d_49.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l44100_c31a8c9f12_57.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_61, value_64)
                        _roots.operands[-1].append(value_65)
                        local_t2p_l44101_1c8ec3cec6_65 = _roots.bind(_Cell(value_65))
                    value_67 = local_t2p_l44101_1c8ec3cec6_65.get()
                    _roots.operands[-1].append(value_67)
                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                    _roots.operands[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _roots.operands[-1].append(value_69)
                    value_70 = local_t2p_l44099_d8a0e4788d_49.get()
                    _roots.operands[-1].append(value_70)
                    value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                    _roots.operands[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _roots.operands[-1].append(value_72)
                    value_73 = local_t2p_l44100_c31a8c9f12_57.get()
                    _roots.operands[-1].append(value_73)
                    value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                    _roots.operands[-1].append(value_74)
                    value_75 = _Cell(value_74)
                    _roots.operands[-1].append(value_75)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_76 = local_t2p_l44089_dc974844bb_1.get()
                            _roots.operands[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _roots.operands[-1].append(value_77)
                            value_78 = _Cell("e")
                            _roots.operands[-1].append(value_78)
                            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_77, value_78)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = local_t2p_l44096_db3a5f0c64_11.get()
                            _roots.operands[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _roots.operands[-1].append(value_82)
                            value_83 = _Cell("a")
                            _roots.operands[-1].append(value_83)
                            value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_82, value_83)
                            _roots.operands[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _roots.operands[-1].append(value_85)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_86 = local_t2p_l44090_840650e933_2.get()
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _Cell("c")
                                    _roots.operands[-1].append(value_88)
                                    value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_87, value_88)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_90)
                                    local_t2p_l44102_22bdde723f_91 = value_91
                                try:
                                    value_93 = local_t2p_l44102_22bdde723f_91
                                    value_94 = value_93 + 1.0
                                    value_95 = value_94
                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_95,))
                                    local_t2p_l44103_08e64a6b26_96 = _roots.bind(_Cell(value_96))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_98 = local_t2p_l44090_840650e933_2.get()
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = local_t2p_l44103_08e64a6b26_96.get()
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                    _roots.operands[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _roots.operands[-1].append(value_102)
                                    value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_99, value_102)
                                value_104 = local_t2p_l44102_22bdde723f_91
                                value_105 = value_104
                                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_105,))
                                _roots.operands[-1].append(value_106)
                                value_107 = _roots.keep(value_106)
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = _roots.keep(_Vector([value_80, value_85, value_108], 3))
                            local_t2p_l44104_bf0791b3d7_109 = _roots.bind(_Cell(value_109))
                        value_111 = _roots.keep(local_t2p_l44104_bf0791b3d7_109)
                        value_112 = _roots.keep(value_111)
                    value_113 = _Cell(value_112)
                    _roots.operands[-1].append(value_113)
                    value_114 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_69, value_72, value_75, value_113)
                    _roots.operands[-1].append(value_114)
                    value_115 = _roots.keep(value_114)
                _roots.operands[0].append(value_115)
                return value_115
            try:
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_678b562aa8 = False
def fn____tagcompiler_target_npm_catalog_eviden_678b562aa8(state, local_t2p_l44129_4a9aa50aba_0, local_t2p_l44130_6e5444a21b_1, local_t2p_l44131_6a94243489_2, local_t2p_l44132_cdc6bc42b3_3, local_t2p_l44133_4ace3d1017_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_678b562aa8"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_678b562aa8, unit_09eb61e0a42c, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_678b562aa8:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_b as unit_09eb61e0a42c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_678b562aa8 = True
    with state._heap.frame(state, (local_t2p_l44129_4a9aa50aba_0, local_t2p_l44130_6e5444a21b_1, local_t2p_l44131_6a94243489_2, local_t2p_l44132_cdc6bc42b3_3, local_t2p_l44133_4ace3d1017_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44129_4a9aa50aba_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44133_4ace3d1017_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44130_6e5444a21b_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44131_6a94243489_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44132_cdc6bc42b3_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44133_4ace3d1017_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44133_4ace3d1017_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l44133_4ace3d1017_4.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(2.0)
                _roots.operands[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_30, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_a0aaacb776(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
                _roots.operands[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_a6d8cfd821 = False
def fn____tagcompiler_target_npm_catalog_eviden_a6d8cfd821(state, local_t2p_l44209_e6f04730ab_0, local_t2p_l44210_72b18b4be0_1, local_t2p_l44211_4d231d7aaf_2, local_t2p_l44212_2d6e24c087_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_a6d8cfd821"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_a6d8cfd821, unit_1d87337c8e7c
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_a6d8cfd821:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_6 as unit_1d87337c8e7c
        _linked_fn____tagcompiler_target_npm_catalog_eviden_a6d8cfd821 = True
    with state._heap.frame(state, (local_t2p_l44209_e6f04730ab_0, local_t2p_l44210_72b18b4be0_1, local_t2p_l44211_4d231d7aaf_2, local_t2p_l44212_2d6e24c087_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44212_2d6e24c087_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44209_e6f04730ab_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44210_72b18b4be0_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44211_4d231d7aaf_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_1d87337c8e7c.fn____tagcompiler_target_npm_catalog_eviden_1fcf7d485c(state, value_6, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_b406d2181b = False
def fn____tagcompiler_target_npm_catalog_eviden_b406d2181b(state, local_t2p_l44325_ad94946649_0, local_t2p_l44326_d02b7d799a_1, local_t2p_l44327_9a173a695a_2, local_t2p_l44328_7118f9eeff_3, local_t2p_l44329_c0e40e74a2_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_b406d2181b"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_b406d2181b, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_b406d2181b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_b406d2181b = True
    with state._heap.frame(state, (local_t2p_l44325_ad94946649_0, local_t2p_l44326_d02b7d799a_1, local_t2p_l44327_9a173a695a_2, local_t2p_l44328_7118f9eeff_3, local_t2p_l44329_c0e40e74a2_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l44325_ad94946649_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("b")
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_27, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_30)
                        local_t2p_l44332_db7a20dc15_31 = value_31
                    try:
                        value_33 = local_t2p_l44332_db7a20dc15_31
                        value_34 = value_33 + 1.0
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_35,))
                        local_t2p_l44333_2495534234_36 = _roots.bind(_Cell(value_36))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l44325_ad94946649_0.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l44333_2495534234_36.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_39, value_42)
                    value_44 = local_t2p_l44332_db7a20dc15_31
                    value_45 = value_44
                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_45,))
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
            try:
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_706014ea8e = False
def fn____tagcompiler_target_npm_catalog_eviden_706014ea8e(state, local_t2p_l44350_d8d53f980d_0, local_t2p_l44351_7d76570419_1, local_t2p_l44352_df522868d4_2, local_t2p_l44353_0e9977dff3_3, local_t2p_l44354_02c1e08696_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_706014ea8e"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_706014ea8e, unit_80ec6f87fd76, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_706014ea8e:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_5 as unit_80ec6f87fd76
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_706014ea8e = True
    with state._heap.frame(state, (local_t2p_l44350_d8d53f980d_0, local_t2p_l44351_7d76570419_1, local_t2p_l44352_df522868d4_2, local_t2p_l44353_0e9977dff3_3, local_t2p_l44354_02c1e08696_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44350_d8d53f980d_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44354_02c1e08696_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44351_7d76570419_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44352_df522868d4_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44353_0e9977dff3_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44354_02c1e08696_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_80ec6f87fd76.fn____tagcompiler_target_npm_catalog_eviden_6d495f14f3(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_06dc34c903 = False
def fn____tagcompiler_target_npm_catalog_eviden_06dc34c903(state, local_t2p_l44395_c05777e98d_0, local_t2p_l44396_49e2cc77c9_1, local_t2p_l44397_ce539c9b12_2, local_t2p_l44398_c7d26e7839_3, local_t2p_l44399_e35bbe4bef_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_06dc34c903"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_06dc34c903, unit_09eb61e0a42c, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_06dc34c903:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_b as unit_09eb61e0a42c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_06dc34c903 = True
    with state._heap.frame(state, (local_t2p_l44395_c05777e98d_0, local_t2p_l44396_49e2cc77c9_1, local_t2p_l44397_ce539c9b12_2, local_t2p_l44398_c7d26e7839_3, local_t2p_l44399_e35bbe4bef_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44395_c05777e98d_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44399_e35bbe4bef_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44396_49e2cc77c9_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44397_ce539c9b12_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44398_c7d26e7839_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44399_e35bbe4bef_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_411ed2b5f7(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_f57f214eaa = False
def fn____tagcompiler_target_npm_catalog_eviden_f57f214eaa(state, local_t2p_l44603_c467e26f37_0, local_t2p_l44604_453fefa703_1, local_t2p_l44605_0f946079b7_2, local_t2p_l44606_d41acc7fc5_3, local_t2p_l44607_696f60fea4_4, local_t2p_l44608_e2902a35ff_5, local_t2p_l44609_878a8ccd68_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_f57f214eaa"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_f57f214eaa, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_f57f214eaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_f57f214eaa = True
    with state._heap.frame(state, (local_t2p_l44603_c467e26f37_0, local_t2p_l44604_453fefa703_1, local_t2p_l44605_0f946079b7_2, local_t2p_l44606_d41acc7fc5_3, local_t2p_l44607_696f60fea4_4, local_t2p_l44608_e2902a35ff_5, local_t2p_l44609_878a8ccd68_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l44610_75eb690c5e_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l44610_75eb690c5e_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_13, value_15)
            with _roots.heap.statement_context:
                value_17 = _Cell("b")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l44611_774f2ad84e_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l44611_774f2ad84e_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l44610_75eb690c5e_10.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l44608_e2902a35ff_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l44611_774f2ad84e_19.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l44609_878a8ccd68_6.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_37, value_40)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l44603_c467e26f37_0.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell("U")
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_63, value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("current")
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_66, value_67)
                        _roots.operands[-1].append(value_68)
                        local_t2p_l44614_09a2e83fb1_68 = _roots.bind(_Cell(value_68))
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l44614_09a2e83fb1_68.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = "useCallback"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_73,))
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_72, value_75)
                        _roots.operands[-1].append(value_76)
                        local_t2p_l44615_4250470370_76 = _roots.bind(_Cell(value_76))
                    with _roots.heap.statement_context:
                        value_78 = local_t2p_l44614_09a2e83fb1_68.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = local_t2p_l44615_4250470370_76.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_80, value_83)
                        _roots.operands[-1].append(value_84)
                        local_t2p_l44616_7743f8c297_84 = _roots.bind(_Cell(value_84))
                    value_86 = local_t2p_l44616_7743f8c297_84.get()
                    _roots.operands[-1].append(value_86)
                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                    _roots.operands[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _roots.operands[-1].append(value_88)
                    value_89 = local_t2p_l44614_09a2e83fb1_68.get()
                    _roots.operands[-1].append(value_89)
                    value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                    _roots.operands[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _roots.operands[-1].append(value_91)
                    value_92 = local_t2p_l44615_4250470370_76.get()
                    _roots.operands[-1].append(value_92)
                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                    _roots.operands[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _roots.operands[-1].append(value_94)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_95 = local_t2p_l44610_75eb690c5e_10.get()
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell("a")
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_96, value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = local_t2p_l44611_774f2ad84e_19.get()
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell("b")
                            _roots.operands[-1].append(value_102)
                            value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_101, value_102)
                            _roots.operands[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _roots.operands[-1].append(value_104)
                            value_105 = _roots.keep(_Vector([value_99, value_104], 2))
                            local_t2p_l44617_703019afa1_105 = _roots.bind(_Cell(value_105))
                        value_107 = _roots.keep(local_t2p_l44617_703019afa1_105)
                        value_108 = _roots.keep(value_107)
                    value_109 = _Cell(value_108)
                    _roots.operands[-1].append(value_109)
                    value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_88, value_91, value_94, value_109)
                    _roots.operands[-1].append(value_110)
                    value_111 = _roots.keep(value_110)
                _roots.operands[0].append(value_111)
                return value_111
            try:
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_112)
                return value_112
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
