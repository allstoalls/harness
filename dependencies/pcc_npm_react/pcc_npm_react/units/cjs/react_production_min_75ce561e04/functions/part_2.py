# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_9f83e54422 = False
def fn____tagcompiler_target_npm_catalog_eviden_9f83e54422(state, local_t2p_l43761_35a447760e_0, local_t2p_l43762_da3e99602f_1, local_t2p_l43763_87cc234af8_2, local_t2p_l43764_f9e4786c6c_3, local_t2p_l43765_b6a3cc1cce_4, local_t2p_l43766_cc966ad596_5, local_t2p_l43767_43880c7227_6, local_t2p_l43768_c809957c93_7, local_t2p_l43769_01aefd7a3e_8):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_9f83e54422"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_9f83e54422, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_9f83e54422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_9f83e54422 = True
    with state._heap.frame(state, (local_t2p_l43761_35a447760e_0, local_t2p_l43762_da3e99602f_1, local_t2p_l43763_87cc234af8_2, local_t2p_l43764_f9e4786c6c_3, local_t2p_l43765_b6a3cc1cce_4, local_t2p_l43766_cc966ad596_5, local_t2p_l43767_43880c7227_6, local_t2p_l43768_c809957c93_7, local_t2p_l43769_01aefd7a3e_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = _Cell("a")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(True)
                _roots.operands[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l43770_b6337a43c4_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l43770_b6337a43c4_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_15, value_17)
            with _roots.heap.statement_context:
                value_19 = _Cell("b")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(True)
                _roots.operands[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                local_t2p_l43771_33f2bc3c3b_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l43771_33f2bc3c3b_21.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_24, value_26)
            with _roots.heap.statement_context:
                value_28 = _Cell("e")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_28, value_29)
                _roots.operands[-1].append(value_30)
                local_t2p_l43772_1e9f9bec49_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l43772_1e9f9bec49_30.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_33, value_35)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l43770_b6337a43c4_12.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l43767_43880c7227_6.get()
                _roots.operands[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_42, value_45)
            with _roots.heap.statement_context:
                value_47 = local_t2p_l43771_33f2bc3c3b_21.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l43768_c809957c93_7.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_48, value_51)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l43772_1e9f9bec49_30.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l43769_01aefd7a3e_8.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_54, value_57)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_81 = local_t2p_l43766_cc966ad596_5.get()
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        local_t2p_l43775_4d44a709ec_82 = _roots.bind(_Cell(value_82))
                    finally:
                        _roots.heap.poll()
                    try:
                        value_84 = "props"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_84,))
                        local_t2p_l43776_c1148fb6ac_85 = _roots.bind(_Cell(value_85))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_87 = local_t2p_l43770_b6337a43c4_12.get()
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell("a")
                            _roots.operands[-1].append(value_89)
                            value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_88, value_89)
                            _roots.operands[-1].append(value_90)
                            local_t2p_l43777_ced56baa82_90 = _roots.bind(_Cell(value_90))
                        with _roots.heap.statement_context:
                            value_92 = local_t2p_l43775_4d44a709ec_82.get()
                            _roots.operands[-1].append(value_92)
                            value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                            _roots.operands[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _roots.operands[-1].append(value_94)
                            value_95 = local_t2p_l43776_c1148fb6ac_85.get()
                            _roots.operands[-1].append(value_95)
                            value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _roots.operands[-1].append(value_97)
                            value_98 = local_t2p_l43777_ced56baa82_90.get()
                            _roots.operands[-1].append(value_98)
                            value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                            _roots.operands[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(True)
                            _roots.operands[-1].append(value_101)
                            value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_94, value_97, value_100, value_101)
                        value_103 = local_t2p_l43777_ced56baa82_90.get()
                        _roots.operands[-1].append(value_103)
                        value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                        _roots.operands[-1].append(value_104)
                        value_105 = _roots.keep(value_104)
                    value_106 = _roots.keep(value_105)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_107 = local_t2p_l43766_cc966ad596_5.get()
                        value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                        local_t2p_l43778_f243899e94_108 = _roots.bind(_Cell(value_108))
                    finally:
                        _roots.heap.poll()
                    try:
                        value_110 = "context"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_110,))
                        local_t2p_l43779_83be649939_111 = _roots.bind(_Cell(value_111))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_113 = local_t2p_l43771_33f2bc3c3b_21.get()
                            _roots.operands[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell("b")
                            _roots.operands[-1].append(value_115)
                            value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_114, value_115)
                            _roots.operands[-1].append(value_116)
                            local_t2p_l43780_db170bd16a_116 = _roots.bind(_Cell(value_116))
                        with _roots.heap.statement_context:
                            value_118 = local_t2p_l43778_f243899e94_108.get()
                            _roots.operands[-1].append(value_118)
                            value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                            _roots.operands[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _roots.operands[-1].append(value_120)
                            value_121 = local_t2p_l43779_83be649939_111.get()
                            _roots.operands[-1].append(value_121)
                            value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                            _roots.operands[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _roots.operands[-1].append(value_123)
                            value_124 = local_t2p_l43780_db170bd16a_116.get()
                            _roots.operands[-1].append(value_124)
                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                            _roots.operands[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _roots.operands[-1].append(value_126)
                            value_127 = _Cell(True)
                            _roots.operands[-1].append(value_127)
                            value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_120, value_123, value_126, value_127)
                        value_129 = local_t2p_l43780_db170bd16a_116.get()
                        _roots.operands[-1].append(value_129)
                        value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                        _roots.operands[-1].append(value_130)
                        value_131 = _roots.keep(value_130)
                    value_132 = _roots.keep(value_131)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_133 = local_t2p_l43766_cc966ad596_5.get()
                        value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                        local_t2p_l43781_5f2f52883f_134 = _roots.bind(_Cell(value_134))
                    finally:
                        _roots.heap.poll()
                    try:
                        value_136 = "refs"
                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_136,))
                        local_t2p_l43782_1a0fb4336b_137 = _roots.bind(_Cell(value_137))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_139 = local_t2p_l43761_35a447760e_0.get()
                            _roots.operands[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _roots.operands[-1].append(value_140)
                            value_141 = _Cell("D")
                            _roots.operands[-1].append(value_141)
                            value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_140, value_141)
                            _roots.operands[-1].append(value_142)
                            local_t2p_l43783_c8c4b10595_142 = _roots.bind(_Cell(value_142))
                        with _roots.heap.statement_context:
                            value_144 = local_t2p_l43781_5f2f52883f_134.get()
                            _roots.operands[-1].append(value_144)
                            value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                            _roots.operands[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _roots.operands[-1].append(value_146)
                            value_147 = local_t2p_l43782_1a0fb4336b_137.get()
                            _roots.operands[-1].append(value_147)
                            value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                            _roots.operands[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _roots.operands[-1].append(value_149)
                            value_150 = local_t2p_l43783_c8c4b10595_142.get()
                            _roots.operands[-1].append(value_150)
                            value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                            _roots.operands[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _roots.operands[-1].append(value_152)
                            value_153 = _Cell(True)
                            _roots.operands[-1].append(value_153)
                            value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_146, value_149, value_152, value_153)
                        value_155 = local_t2p_l43783_c8c4b10595_142.get()
                        _roots.operands[-1].append(value_155)
                        value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                        _roots.operands[-1].append(value_156)
                        value_157 = _roots.keep(value_156)
                    value_158 = _roots.keep(value_157)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_159 = local_t2p_l43766_cc966ad596_5.get()
                        value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                        local_t2p_l43784_2100fbb356_160 = _roots.bind(_Cell(value_160))
                    finally:
                        _roots.heap.poll()
                    try:
                        value_162 = "updater"
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_162,))
                        local_t2p_l43785_8f58114dd6_163 = _roots.bind(_Cell(value_163))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_165 = local_t2p_l43772_1e9f9bec49_30.get()
                                    _roots.operands[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _roots.operands[-1].append(value_166)
                                    value_167 = _Cell("e")
                                    _roots.operands[-1].append(value_167)
                                    value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_166, value_167)
                                    _roots.operands[-1].append(value_168)
                                    local_t2p_l43786_b558a2f8b1_168 = _roots.bind(_Cell(value_168))
                                value_170 = local_t2p_l43786_b558a2f8b1_168.get()
                                _roots.operands[-1].append(value_170)
                                value_171 = _storage._copy_37f69ecb266d05(value_170, False)
                                _roots.operands[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _roots.operands[-1].append(value_172)
                                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_172)
                                if value_173:
                                    value_175 = local_t2p_l43786_b558a2f8b1_168.get()
                                    _roots.operands[-1].append(value_175)
                                    value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                                    _roots.operands[-1].append(value_176)
                                    value_174 = value_176
                                else:
                                    value_177 = local_t2p_l43762_da3e99602f_1.get()
                                    _roots.operands[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _roots.operands[-1].append(value_178)
                                    value_179 = _Cell("B")
                                    _roots.operands[-1].append(value_179)
                                    value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_178, value_179)
                                    _roots.operands[-1].append(value_180)
                                    value_174 = value_180
                                value_181 = _roots.keep(value_174)
                            local_t2p_l43787_6ae0eb977c_181 = _roots.bind(_Cell(value_181))
                        with _roots.heap.statement_context:
                            value_183 = local_t2p_l43784_2100fbb356_160.get()
                            _roots.operands[-1].append(value_183)
                            value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                            _roots.operands[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _roots.operands[-1].append(value_185)
                            value_186 = local_t2p_l43785_8f58114dd6_163.get()
                            _roots.operands[-1].append(value_186)
                            value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                            _roots.operands[-1].append(value_187)
                            value_188 = _Cell(value_187)
                            _roots.operands[-1].append(value_188)
                            value_189 = local_t2p_l43787_6ae0eb977c_181.get()
                            _roots.operands[-1].append(value_189)
                            value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                            _roots.operands[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _roots.operands[-1].append(value_191)
                            value_192 = _Cell(True)
                            _roots.operands[-1].append(value_192)
                            value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_185, value_188, value_191, value_192)
                        value_194 = local_t2p_l43787_6ae0eb977c_181.get()
                        _roots.operands[-1].append(value_194)
                        value_195 = _storage._copy_37f69ecb266d05(value_194, False)
                        _roots.operands[-1].append(value_195)
                        value_196 = _roots.keep(value_195)
                    value_197 = _roots.keep(value_196)
            try:
                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_198)
                return value_198
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_b2e3f6aad3 = False
def fn____tagcompiler_target_npm_catalog_eviden_b2e3f6aad3(state, local_t2p_l44243_9297849b38_0, local_t2p_l44244_8026951a1c_1, local_t2p_l44245_f75007b0f6_2, local_t2p_l44246_939ce4d88c_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_b2e3f6aad3"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_b2e3f6aad3, unit_d79bc5f7d0bd
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_b2e3f6aad3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____tagcompiler_target_npm_catalog_eviden_b2e3f6aad3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l44243_9297849b38_0, local_t2p_l44244_8026951a1c_1, local_t2p_l44245_f75007b0f6_2, local_t2p_l44246_939ce4d88c_3, _leaf_result))

_linked_fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b = False
def fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b(state, local_t2p_l44301_c3b306d0a4_0, local_t2p_l44302_db2f8d8e86_1, local_t2p_l44303_aeb7000043_2, local_t2p_l44304_53366ac4ec_3, local_t2p_l44305_f97b5fe48b_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b, unit_a476e6428dc0
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_e as unit_a476e6428dc0
        _linked_fn____tagcompiler_target_npm_catalog_eviden_9d6a98638b = True
    with state._heap.frame(state, (local_t2p_l44301_c3b306d0a4_0, local_t2p_l44302_db2f8d8e86_1, local_t2p_l44303_aeb7000043_2, local_t2p_l44304_53366ac4ec_3, local_t2p_l44305_f97b5fe48b_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44301_c3b306d0a4_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44305_f97b5fe48b_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44302_db2f8d8e86_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44303_aeb7000043_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44304_53366ac4ec_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a476e6428dc0.fn____tagcompiler_target_npm_catalog_eviden_2c9720cdd5(state, value_7, value_9, value_12, value_15, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_da24bdae23 = False
def fn____tagcompiler_target_npm_catalog_eviden_da24bdae23(state, local_t2p_l44519_72adb70169_0, local_t2p_l44520_0017204053_1, local_t2p_l44521_8bf6c1cfb2_2, local_t2p_l44522_2123fece6f_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_da24bdae23"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_da24bdae23, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_da24bdae23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____tagcompiler_target_npm_catalog_eviden_da24bdae23 = True
    with state._heap.frame(state, (local_t2p_l44519_72adb70169_0, local_t2p_l44520_0017204053_1, local_t2p_l44521_8bf6c1cfb2_2, local_t2p_l44522_2123fece6f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_25)
                        local_t2p_l44525_2bebd13db8_25 = _roots.bind(_Cell(value_25))
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l44525_2bebd13db8_25.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell("current")
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_29, value_30, value_32)
                    value_34 = local_t2p_l44525_2bebd13db8_25.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _roots.keep(value_35)
                _roots.operands[0].append(value_36)
                return value_36
            try:
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_37)
                return value_37
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_14090610e5 = False
def fn____tagcompiler_target_npm_catalog_eviden_14090610e5(state, local_t2p_l44636_46200fc2b1_0, local_t2p_l44637_4367da43b0_1, local_t2p_l44638_2332c34fcb_2, local_t2p_l44639_b92db6b644_3, local_t2p_l44640_5391cf36fd_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_14090610e5"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_14090610e5, unit_80ec6f87fd76, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_14090610e5:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_5 as unit_80ec6f87fd76
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_14090610e5 = True
    with state._heap.frame(state, (local_t2p_l44636_46200fc2b1_0, local_t2p_l44637_4367da43b0_1, local_t2p_l44638_2332c34fcb_2, local_t2p_l44639_b92db6b644_3, local_t2p_l44640_5391cf36fd_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44636_46200fc2b1_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44640_5391cf36fd_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44637_4367da43b0_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44638_2332c34fcb_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44639_b92db6b644_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44640_5391cf36fd_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_80ec6f87fd76.fn____tagcompiler_target_npm_catalog_eviden_ea0c4d16dd(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_f775e90f24 = False
def fn____tagcompiler_target_npm_catalog_eviden_f775e90f24(state, local_t2p_l44827_30a20e60f2_0, local_t2p_l44828_b822f97570_1, local_t2p_l44829_6493174997_2, local_t2p_l44830_9217385404_3, local_t2p_l44831_2dcfe3def2_4, local_t2p_l44832_1da6c3ed0c_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_f775e90f24"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_f775e90f24, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_f775e90f24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_f775e90f24 = True
    with state._heap.frame(state, (local_t2p_l44827_30a20e60f2_0, local_t2p_l44828_b822f97570_1, local_t2p_l44829_6493174997_2, local_t2p_l44830_9217385404_3, local_t2p_l44831_2dcfe3def2_4, local_t2p_l44832_1da6c3ed0c_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44833_a2982fcbc7_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44833_a2982fcbc7_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44833_a2982fcbc7_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44832_1da6c3ed0c_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l44827_30a20e60f2_0.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell("U")
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_45, value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("current")
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_48, value_49)
                        _roots.operands[-1].append(value_50)
                        local_t2p_l44836_6834d5365e_50 = _roots.bind(_Cell(value_50))
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l44836_6834d5365e_50.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = "useState"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_55,))
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_54, value_57)
                        _roots.operands[-1].append(value_58)
                        local_t2p_l44837_0a95bc8e87_58 = _roots.bind(_Cell(value_58))
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l44836_6834d5365e_50.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l44837_0a95bc8e87_58.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_62, value_65)
                        _roots.operands[-1].append(value_66)
                        local_t2p_l44838_62594c429d_66 = _roots.bind(_Cell(value_66))
                    value_68 = local_t2p_l44838_62594c429d_66.get()
                    _roots.operands[-1].append(value_68)
                    value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                    _roots.operands[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _roots.operands[-1].append(value_70)
                    value_71 = local_t2p_l44836_6834d5365e_50.get()
                    _roots.operands[-1].append(value_71)
                    value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                    _roots.operands[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _roots.operands[-1].append(value_73)
                    value_74 = local_t2p_l44837_0a95bc8e87_58.get()
                    _roots.operands[-1].append(value_74)
                    value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                    _roots.operands[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _roots.operands[-1].append(value_76)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_77 = local_t2p_l44833_a2982fcbc7_9.get()
                            _roots.operands[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = _Cell("a")
                            _roots.operands[-1].append(value_79)
                            value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_78, value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _roots.operands[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l44839_958721c52f_82 = _roots.bind(_Cell(value_82))
                        value_84 = _roots.keep(local_t2p_l44839_958721c52f_82)
                        value_85 = _roots.keep(value_84)
                    value_86 = _Cell(value_85)
                    _roots.operands[-1].append(value_86)
                    value_87 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_70, value_73, value_76, value_86)
                    _roots.operands[-1].append(value_87)
                    value_88 = _roots.keep(value_87)
                _roots.operands[0].append(value_88)
                return value_88
            try:
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_89)
                return value_89
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
