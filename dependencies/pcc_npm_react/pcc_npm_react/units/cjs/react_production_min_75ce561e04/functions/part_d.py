# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_3c2c65ee00 = False
def fn____tagcompiler_target_npm_catalog_eviden_3c2c65ee00(state, local_t2p_l43699_95b1473784_0):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_3c2c65ee00"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_3c2c65ee00, unit_3702497a1b83, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_3c2c65ee00:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_4 as unit_3702497a1b83
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_3c2c65ee00 = True
    with state._heap.frame(state, (local_t2p_l43699_95b1473784_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_2():
                    def invoke(argument0):
                        return unit_3702497a1b83.fn____tagcompiler_target_npm_catalog_eviden_af883ea3b3(state, _Cell(argument0))
                    def clone():
                        return value_2()
                    return _Function(unit_3702497a1b83.fn____tagcompiler_target_npm_catalog_eviden_af883ea3b3, invoke, clone, state._function_code(unit_3702497a1b83.fn____tagcompiler_target_npm_catalog_eviden_af883ea3b3), (state, ))
                value_3 = _roots.keep(value_2())
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("function require(path) {\n    return mod.require(path);\n  }")
                _roots.operands[-1].append(value_5)
                value_6 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_eadb9a8e77(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_67943c12d4 = False
def fn____tagcompiler_target_npm_catalog_eviden_67943c12d4(state, local_t2p_l43718_96f286562f_0, local_t2p_l43719_fb6206c7d6_1, local_t2p_l43720_859ea2941b_2, local_t2p_l43721_dcc0e8a903_3, local_t2p_l43722_01dff96d61_4, local_t2p_l43723_e7a996f6d2_5, local_t2p_l43724_6c063261df_6, local_t2p_l43725_4aa5380c4d_7, local_t2p_l43726_6ea0dfb13c_8):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_67943c12d4"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_67943c12d4, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_67943c12d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_67943c12d4 = True
    with state._heap.frame(state, (local_t2p_l43718_96f286562f_0, local_t2p_l43719_fb6206c7d6_1, local_t2p_l43720_859ea2941b_2, local_t2p_l43721_dcc0e8a903_3, local_t2p_l43722_01dff96d61_4, local_t2p_l43723_e7a996f6d2_5, local_t2p_l43724_6c063261df_6, local_t2p_l43725_4aa5380c4d_7, local_t2p_l43726_6ea0dfb13c_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = _Cell("a")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(True)
                _roots.operands[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l43727_a79b210230_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l43727_a79b210230_12.get()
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
                local_t2p_l43728_90750b6bb6_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l43728_90750b6bb6_21.get()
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
                local_t2p_l43729_0e4f2d70c3_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l43729_0e4f2d70c3_30.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_33, value_35)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l43727_a79b210230_12.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l43724_6c063261df_6.get()
                _roots.operands[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_42, value_45)
            with _roots.heap.statement_context:
                value_47 = local_t2p_l43728_90750b6bb6_21.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l43725_4aa5380c4d_7.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_48, value_51)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l43729_0e4f2d70c3_30.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l43726_6ea0dfb13c_8.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_54, value_57)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_81 = local_t2p_l43723_e7a996f6d2_5.get()
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        local_t2p_l43732_248f90b5b8_82 = _roots.bind(_Cell(value_82))
                    finally:
                        _roots.heap.poll()
                    try:
                        value_84 = "props"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_84,))
                        local_t2p_l43733_001a5311e5_85 = _roots.bind(_Cell(value_85))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_87 = local_t2p_l43727_a79b210230_12.get()
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell("a")
                            _roots.operands[-1].append(value_89)
                            value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_88, value_89)
                            _roots.operands[-1].append(value_90)
                            local_t2p_l43734_ea3b772eba_90 = _roots.bind(_Cell(value_90))
                        with _roots.heap.statement_context:
                            value_92 = local_t2p_l43732_248f90b5b8_82.get()
                            _roots.operands[-1].append(value_92)
                            value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                            _roots.operands[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _roots.operands[-1].append(value_94)
                            value_95 = local_t2p_l43733_001a5311e5_85.get()
                            _roots.operands[-1].append(value_95)
                            value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _roots.operands[-1].append(value_97)
                            value_98 = local_t2p_l43734_ea3b772eba_90.get()
                            _roots.operands[-1].append(value_98)
                            value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                            _roots.operands[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(True)
                            _roots.operands[-1].append(value_101)
                            value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_94, value_97, value_100, value_101)
                        value_103 = local_t2p_l43734_ea3b772eba_90.get()
                        _roots.operands[-1].append(value_103)
                        value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                        _roots.operands[-1].append(value_104)
                        value_105 = _roots.keep(value_104)
                    value_106 = _roots.keep(value_105)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_107 = local_t2p_l43723_e7a996f6d2_5.get()
                        value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                        local_t2p_l43735_179b7adc8d_108 = _roots.bind(_Cell(value_108))
                    finally:
                        _roots.heap.poll()
                    try:
                        value_110 = "context"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_110,))
                        local_t2p_l43736_78a0669274_111 = _roots.bind(_Cell(value_111))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_113 = local_t2p_l43728_90750b6bb6_21.get()
                            _roots.operands[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell("b")
                            _roots.operands[-1].append(value_115)
                            value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_114, value_115)
                            _roots.operands[-1].append(value_116)
                            local_t2p_l43737_eaf460f4ec_116 = _roots.bind(_Cell(value_116))
                        with _roots.heap.statement_context:
                            value_118 = local_t2p_l43735_179b7adc8d_108.get()
                            _roots.operands[-1].append(value_118)
                            value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                            _roots.operands[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _roots.operands[-1].append(value_120)
                            value_121 = local_t2p_l43736_78a0669274_111.get()
                            _roots.operands[-1].append(value_121)
                            value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                            _roots.operands[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _roots.operands[-1].append(value_123)
                            value_124 = local_t2p_l43737_eaf460f4ec_116.get()
                            _roots.operands[-1].append(value_124)
                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                            _roots.operands[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _roots.operands[-1].append(value_126)
                            value_127 = _Cell(True)
                            _roots.operands[-1].append(value_127)
                            value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_120, value_123, value_126, value_127)
                        value_129 = local_t2p_l43737_eaf460f4ec_116.get()
                        _roots.operands[-1].append(value_129)
                        value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                        _roots.operands[-1].append(value_130)
                        value_131 = _roots.keep(value_130)
                    value_132 = _roots.keep(value_131)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_133 = local_t2p_l43723_e7a996f6d2_5.get()
                        value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                        local_t2p_l43738_a5815bb58e_134 = _roots.bind(_Cell(value_134))
                    finally:
                        _roots.heap.poll()
                    try:
                        value_136 = "refs"
                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_136,))
                        local_t2p_l43739_9a92885139_137 = _roots.bind(_Cell(value_137))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_139 = local_t2p_l43718_96f286562f_0.get()
                            _roots.operands[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _roots.operands[-1].append(value_140)
                            value_141 = _Cell("D")
                            _roots.operands[-1].append(value_141)
                            value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_140, value_141)
                            _roots.operands[-1].append(value_142)
                            local_t2p_l43740_72b4ea5a10_142 = _roots.bind(_Cell(value_142))
                        with _roots.heap.statement_context:
                            value_144 = local_t2p_l43738_a5815bb58e_134.get()
                            _roots.operands[-1].append(value_144)
                            value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                            _roots.operands[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _roots.operands[-1].append(value_146)
                            value_147 = local_t2p_l43739_9a92885139_137.get()
                            _roots.operands[-1].append(value_147)
                            value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                            _roots.operands[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _roots.operands[-1].append(value_149)
                            value_150 = local_t2p_l43740_72b4ea5a10_142.get()
                            _roots.operands[-1].append(value_150)
                            value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                            _roots.operands[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _roots.operands[-1].append(value_152)
                            value_153 = _Cell(True)
                            _roots.operands[-1].append(value_153)
                            value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_146, value_149, value_152, value_153)
                        value_155 = local_t2p_l43740_72b4ea5a10_142.get()
                        _roots.operands[-1].append(value_155)
                        value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                        _roots.operands[-1].append(value_156)
                        value_157 = _roots.keep(value_156)
                    value_158 = _roots.keep(value_157)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_159 = local_t2p_l43723_e7a996f6d2_5.get()
                        value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                        local_t2p_l43741_6660381528_160 = _roots.bind(_Cell(value_160))
                    finally:
                        _roots.heap.poll()
                    try:
                        value_162 = "updater"
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_162,))
                        local_t2p_l43742_323ac37ca6_163 = _roots.bind(_Cell(value_163))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_165 = local_t2p_l43729_0e4f2d70c3_30.get()
                                    _roots.operands[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _roots.operands[-1].append(value_166)
                                    value_167 = _Cell("e")
                                    _roots.operands[-1].append(value_167)
                                    value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_166, value_167)
                                    _roots.operands[-1].append(value_168)
                                    local_t2p_l43743_0110985466_168 = _roots.bind(_Cell(value_168))
                                value_170 = local_t2p_l43743_0110985466_168.get()
                                _roots.operands[-1].append(value_170)
                                value_171 = _storage._copy_37f69ecb266d05(value_170, False)
                                _roots.operands[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _roots.operands[-1].append(value_172)
                                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_172)
                                if value_173:
                                    value_175 = local_t2p_l43743_0110985466_168.get()
                                    _roots.operands[-1].append(value_175)
                                    value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                                    _roots.operands[-1].append(value_176)
                                    value_174 = value_176
                                else:
                                    value_177 = local_t2p_l43719_fb6206c7d6_1.get()
                                    _roots.operands[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _roots.operands[-1].append(value_178)
                                    value_179 = _Cell("B")
                                    _roots.operands[-1].append(value_179)
                                    value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_178, value_179)
                                    _roots.operands[-1].append(value_180)
                                    value_174 = value_180
                                value_181 = _roots.keep(value_174)
                            local_t2p_l43744_ceb178e5ca_181 = _roots.bind(_Cell(value_181))
                        with _roots.heap.statement_context:
                            value_183 = local_t2p_l43741_6660381528_160.get()
                            _roots.operands[-1].append(value_183)
                            value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                            _roots.operands[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _roots.operands[-1].append(value_185)
                            value_186 = local_t2p_l43742_323ac37ca6_163.get()
                            _roots.operands[-1].append(value_186)
                            value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                            _roots.operands[-1].append(value_187)
                            value_188 = _Cell(value_187)
                            _roots.operands[-1].append(value_188)
                            value_189 = local_t2p_l43744_ceb178e5ca_181.get()
                            _roots.operands[-1].append(value_189)
                            value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                            _roots.operands[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _roots.operands[-1].append(value_191)
                            value_192 = _Cell(True)
                            _roots.operands[-1].append(value_192)
                            value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_185, value_188, value_191, value_192)
                        value_194 = local_t2p_l43744_ceb178e5ca_181.get()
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

_linked_fn____tagcompiler_target_npm_catalog_eviden_42956f85b6 = False
def fn____tagcompiler_target_npm_catalog_eviden_42956f85b6(state, local_t2p_l43864_43a2135ef1_0, local_t2p_l43865_e2f487bee4_1, local_t2p_l43866_cd3267825e_2, local_t2p_l43867_fd09df03a1_3, local_t2p_l43868_24fe050dec_4, local_t2p_l43869_fd4035cca6_5, local_t2p_l43870_6cf8d26b9d_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_42956f85b6"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_42956f85b6, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_42956f85b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_42956f85b6 = True
    with state._heap.frame(state, (local_t2p_l43864_43a2135ef1_0, local_t2p_l43865_e2f487bee4_1, local_t2p_l43866_cd3267825e_2, local_t2p_l43867_fd09df03a1_3, local_t2p_l43868_24fe050dec_4, local_t2p_l43869_fd4035cca6_5, local_t2p_l43870_6cf8d26b9d_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l43871_5016820869_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l43871_5016820869_10.get()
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
                local_t2p_l43872_428e65e08a_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l43872_428e65e08a_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l43871_5016820869_10.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l43869_fd4035cca6_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l43872_428e65e08a_19.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l43870_6cf8d26b9d_6.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_37, value_40)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_62)
                        local_t2p_l43875_737b529056_62 = _roots.bind(_Cell(value_62))
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l43875_737b529056_62.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("$$typeof")
                        _roots.operands[-1].append(value_67)
                        value_68 = local_t2p_l43864_43a2135ef1_0.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell("l")
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_69, value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_66, value_67, value_72)
                    with _roots.heap.statement_context:
                        value_74 = local_t2p_l43875_737b529056_62.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell("type")
                        _roots.operands[-1].append(value_77)
                        value_78 = local_t2p_l43871_5016820869_10.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell("a")
                        _roots.operands[-1].append(value_80)
                        value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_79, value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell("type")
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_82, value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_76, value_77, value_85)
                    with _roots.heap.statement_context:
                        value_87 = local_t2p_l43875_737b529056_62.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell("key")
                        _roots.operands[-1].append(value_90)
                        value_91 = local_t2p_l43872_428e65e08a_19.get()
                        _roots.operands[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell("b")
                        _roots.operands[-1].append(value_93)
                        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_92, value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_89, value_90, value_95)
                    with _roots.heap.statement_context:
                        value_97 = local_t2p_l43875_737b529056_62.get()
                        _roots.operands[-1].append(value_97)
                        value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                        _roots.operands[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell("ref")
                        _roots.operands[-1].append(value_100)
                        value_101 = local_t2p_l43871_5016820869_10.get()
                        _roots.operands[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        value_103 = _Cell("a")
                        _roots.operands[-1].append(value_103)
                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_102, value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        value_106 = _Cell("ref")
                        _roots.operands[-1].append(value_106)
                        value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_105, value_106)
                        _roots.operands[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _roots.operands[-1].append(value_108)
                        value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_99, value_100, value_108)
                    with _roots.heap.statement_context:
                        value_110 = local_t2p_l43875_737b529056_62.get()
                        _roots.operands[-1].append(value_110)
                        value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                        _roots.operands[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _roots.operands[-1].append(value_112)
                        value_113 = _Cell("props")
                        _roots.operands[-1].append(value_113)
                        value_114 = local_t2p_l43871_5016820869_10.get()
                        _roots.operands[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        value_116 = _Cell("a")
                        _roots.operands[-1].append(value_116)
                        value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_115, value_116)
                        _roots.operands[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _roots.operands[-1].append(value_118)
                        value_119 = _Cell("props")
                        _roots.operands[-1].append(value_119)
                        value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_118, value_119)
                        _roots.operands[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _roots.operands[-1].append(value_121)
                        value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_112, value_113, value_121)
                    with _roots.heap.statement_context:
                        value_123 = local_t2p_l43875_737b529056_62.get()
                        _roots.operands[-1].append(value_123)
                        value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                        _roots.operands[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        value_126 = _Cell("_owner")
                        _roots.operands[-1].append(value_126)
                        value_127 = local_t2p_l43871_5016820869_10.get()
                        _roots.operands[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _roots.operands[-1].append(value_128)
                        value_129 = _Cell("a")
                        _roots.operands[-1].append(value_129)
                        value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_128, value_129)
                        _roots.operands[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _roots.operands[-1].append(value_131)
                        value_132 = _Cell("_owner")
                        _roots.operands[-1].append(value_132)
                        value_133 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_131, value_132)
                        _roots.operands[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _roots.operands[-1].append(value_134)
                        value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_125, value_126, value_134)
                    value_136 = local_t2p_l43875_737b529056_62.get()
                    _roots.operands[-1].append(value_136)
                    value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                    _roots.operands[-1].append(value_137)
                    value_138 = _roots.keep(value_137)
                _roots.operands[0].append(value_138)
                return value_138
            try:
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_139)
                return value_139
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_529a4a2a1f = False
def fn____tagcompiler_target_npm_catalog_eviden_529a4a2a1f(state, local_t2p_l44075_a9fc219ed1_0, local_t2p_l44076_a18246d4c0_1, local_t2p_l44077_670d0a9774_2, local_t2p_l44078_330adad0f7_3, local_t2p_l44079_4c8b053507_4, local_t2p_l44080_ae07c5ce9b_5, local_t2p_l44081_215b9b5572_6, local_t2p_l44082_0329d42e06_7, local_t2p_l44083_0ed55f661d_8, local_t2p_l44084_817d4c0ad7_9, local_t2p_l44085_9e84b1eeb5_10, local_t2p_l44086_7f32a38bf7_11, local_t2p_l44087_6755c75da7_12):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_529a4a2a1f"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_529a4a2a1f, unit_33546270c355, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_529a4a2a1f:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_9 as unit_33546270c355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_529a4a2a1f = True
    with state._heap.frame(state, (local_t2p_l44075_a9fc219ed1_0, local_t2p_l44076_a18246d4c0_1, local_t2p_l44077_670d0a9774_2, local_t2p_l44078_330adad0f7_3, local_t2p_l44079_4c8b053507_4, local_t2p_l44080_ae07c5ce9b_5, local_t2p_l44081_215b9b5572_6, local_t2p_l44082_0329d42e06_7, local_t2p_l44083_0ed55f661d_8, local_t2p_l44084_817d4c0ad7_9, local_t2p_l44085_9e84b1eeb5_10, local_t2p_l44086_7f32a38bf7_11, local_t2p_l44087_6755c75da7_12,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_14 = local_t2p_l44075_a9fc219ed1_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44076_a18246d4c0_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l44077_670d0a9774_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l44078_330adad0f7_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44079_4c8b053507_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44080_ae07c5ce9b_5.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l44081_215b9b5572_6.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l44082_0329d42e06_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l44083_0ed55f661d_8.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l44087_6755c75da7_12.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l44084_817d4c0ad7_9.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l44085_9e84b1eeb5_10.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l44086_7f32a38bf7_11.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l44087_6755c75da7_12.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(0.0)
                _roots.operands[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_44, value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l44087_6755c75da7_12.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(1.0)
                _roots.operands[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_49, value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l44087_6755c75da7_12.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(2.0)
                _roots.operands[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_54, value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l44087_6755c75da7_12.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(3.0)
                _roots.operands[-1].append(value_60)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_59, value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l44087_6755c75da7_12.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(4.0)
                _roots.operands[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_64, value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_33546270c355.fn____tagcompiler_target_npm_catalog_eviden_f2c1ed593f(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_36, value_39, value_42, value_47, value_52, value_57, value_62, value_67)
                _roots.operands[-1].append(value_68)
                _roots.operands[0].append(value_68)
                return value_68
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_ff2d764f7a = False
def fn____tagcompiler_target_npm_catalog_eviden_ff2d764f7a(state, local_t2p_l44213_bf6b521d64_0, local_t2p_l44214_3e3638709e_1, local_t2p_l44215_f32cde16d0_2, local_t2p_l44216_17d84e246d_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_ff2d764f7a"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_ff2d764f7a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_ff2d764f7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____tagcompiler_target_npm_catalog_eviden_ff2d764f7a = True
    with state._heap.frame(state, (local_t2p_l44213_bf6b521d64_0, local_t2p_l44214_3e3638709e_1, local_t2p_l44215_f32cde16d0_2, local_t2p_l44216_17d84e246d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_25 = 1.0
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_25,))
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_27)
                value_29 = _roots.keep(not (value_28))
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_30,))
                _roots.operands[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            try:
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_32)
                return value_32
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_b7345e2c53 = False
def fn____tagcompiler_target_npm_catalog_eviden_b7345e2c53(state, local_t2p_l44580_1f103734b0_0, local_t2p_l44581_424fe13d85_1, local_t2p_l44582_2257ce409b_2, local_t2p_l44583_9da9cdd1ec_3, local_t2p_l44584_89f7cfdaec_4, local_t2p_l44585_8c16d79e65_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_b7345e2c53"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_b7345e2c53, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_b7345e2c53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_b7345e2c53 = True
    with state._heap.frame(state, (local_t2p_l44580_1f103734b0_0, local_t2p_l44581_424fe13d85_1, local_t2p_l44582_2257ce409b_2, local_t2p_l44583_9da9cdd1ec_3, local_t2p_l44584_89f7cfdaec_4, local_t2p_l44585_8c16d79e65_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44586_ae53db1349_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44586_ae53db1349_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_16 = _Cell("b")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(True)
                _roots.operands[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l44587_5bf36a74f8_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44587_5bf36a74f8_18.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_21, value_23)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l44586_ae53db1349_9.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l44585_8c16d79e65_5.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_30, value_33)
            with _roots.heap.statement_context:
                value_53 = local_t2p_l44587_5bf36a74f8_18.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l44580_1f103734b0_0.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("V")
                _roots.operands[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_56, value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell("transition")
                _roots.operands[-1].append(value_60)
                value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_59, value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_54, value_62)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l44580_1f103734b0_0.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell("V")
                        _roots.operands[-1].append(value_66)
                        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_65, value_66)
                        _roots.operands[-1].append(value_67)
                        local_t2p_l44590_c6dcb17c55_67 = _roots.bind(_Cell(value_67))
                    try:
                        value_69 = "transition"
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_69,))
                        local_t2p_l44591_bb888ac708_70 = _roots.bind(_Cell(value_70))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_72)
                                    local_t2p_l44592_5a724804db_72 = _roots.bind(_Cell(value_72))
                                value_74 = local_t2p_l44592_5a724804db_72.get()
                                _roots.operands[-1].append(value_74)
                                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                _roots.operands[-1].append(value_75)
                                value_76 = _roots.keep(value_75)
                            local_t2p_l44593_800d1440a1_76 = _roots.bind(_Cell(value_76))
                        with _roots.heap.statement_context:
                            value_78 = local_t2p_l44590_c6dcb17c55_67.get()
                            _roots.operands[-1].append(value_78)
                            value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = local_t2p_l44591_bb888ac708_70.get()
                            _roots.operands[-1].append(value_81)
                            value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                            _roots.operands[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _roots.operands[-1].append(value_83)
                            value_84 = local_t2p_l44593_800d1440a1_76.get()
                            _roots.operands[-1].append(value_84)
                            value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = _Cell(True)
                            _roots.operands[-1].append(value_87)
                            value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_80, value_83, value_86, value_87)
                        value_89 = local_t2p_l44593_800d1440a1_76.get()
                        _roots.operands[-1].append(value_89)
                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                        _roots.operands[-1].append(value_90)
                        value_91 = _roots.keep(value_90)
                    value_92 = _roots.keep(value_91)
            with _roots.heap.statement_context:
                value_93 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_95 = local_t2p_l44586_ae53db1349_9.get()
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell("a")
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_96, value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _roots.operands[-1].append(value_101)
                            with _roots.heap.scope_context:
                                try:
                                    value_102 = _Vector([], 0)
                                    local_t2p_l44594_13e3b76ace_102 = _roots.bind(_Cell(value_102))
                                finally:
                                    _roots.heap.poll()
                                value_104 = _roots.keep(local_t2p_l44594_13e3b76ace_102)
                                value_105 = _roots.keep(value_104)
                            value_106 = _Cell(value_105)
                            _roots.operands[-1].append(value_106)
                            value_107 = _Cell("a")
                            _roots.operands[-1].append(value_107)
                            value_108 = _Cell(True)
                            _roots.operands[-1].append(value_108)
                            value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_99, value_101, value_106, value_107, value_108)
                            _roots.operands[-1].append(value_109)
                    except _Thrown as value_94:
                        raise
                except BaseException as value_94:
                    value_93 = value_94
                if not isinstance(value_93, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_93):
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_110 = local_t2p_l44580_1f103734b0_0.get()
                                        _roots.operands[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _roots.operands[-1].append(value_111)
                                        value_112 = _Cell("V")
                                        _roots.operands[-1].append(value_112)
                                        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_111, value_112)
                                        _roots.operands[-1].append(value_113)
                                        local_t2p_l44595_5211785fe8_113 = _roots.bind(_Cell(value_113))
                                    try:
                                        value_115 = "transition"
                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_115,))
                                        local_t2p_l44596_ddafed5f4d_116 = _roots.bind(_Cell(value_116))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_118 = local_t2p_l44587_5bf36a74f8_18.get()
                                            _roots.operands[-1].append(value_118)
                                            value_119 = _Cell(value_118)
                                            _roots.operands[-1].append(value_119)
                                            value_120 = _Cell("b")
                                            _roots.operands[-1].append(value_120)
                                            value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_119, value_120)
                                            _roots.operands[-1].append(value_121)
                                            local_t2p_l44597_4cad53b96d_121 = _roots.bind(_Cell(value_121))
                                        with _roots.heap.statement_context:
                                            value_123 = local_t2p_l44595_5211785fe8_113.get()
                                            _roots.operands[-1].append(value_123)
                                            value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                                            _roots.operands[-1].append(value_124)
                                            value_125 = _Cell(value_124)
                                            _roots.operands[-1].append(value_125)
                                            value_126 = local_t2p_l44596_ddafed5f4d_116.get()
                                            _roots.operands[-1].append(value_126)
                                            value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                            _roots.operands[-1].append(value_127)
                                            value_128 = _Cell(value_127)
                                            _roots.operands[-1].append(value_128)
                                            value_129 = local_t2p_l44597_4cad53b96d_121.get()
                                            _roots.operands[-1].append(value_129)
                                            value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                                            _roots.operands[-1].append(value_130)
                                            value_131 = _Cell(value_130)
                                            _roots.operands[-1].append(value_131)
                                            value_132 = _Cell(True)
                                            _roots.operands[-1].append(value_132)
                                            value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_125, value_128, value_131, value_132)
                                        value_134 = local_t2p_l44597_4cad53b96d_121.get()
                                        _roots.operands[-1].append(value_134)
                                        value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _roots.keep(value_135)
                                    value_137 = _roots.keep(value_136)
                    except BaseException as value_94:
                        value_93 = value_94
                if value_93 is not None:
                    raise value_93
            with _roots.heap.statement_context:
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_138)
                raise _Return(value_138)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_d21bde4e48 = False
def fn____tagcompiler_target_npm_catalog_eviden_d21bde4e48(state, local_t2p_l44647_48e8961222_0, local_t2p_l44648_73b3e7d163_1, local_t2p_l44649_6f23100202_2, local_t2p_l44650_3c3d6aaa1c_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_d21bde4e48"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_d21bde4e48, unit_a476e6428dc0
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_d21bde4e48:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_e as unit_a476e6428dc0
        _linked_fn____tagcompiler_target_npm_catalog_eviden_d21bde4e48 = True
    with state._heap.frame(state, (local_t2p_l44647_48e8961222_0, local_t2p_l44648_73b3e7d163_1, local_t2p_l44649_6f23100202_2, local_t2p_l44650_3c3d6aaa1c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44650_3c3d6aaa1c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44647_48e8961222_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44648_73b3e7d163_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44649_6f23100202_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a476e6428dc0.fn____tagcompiler_target_npm_catalog_eviden_179ce255ba(state, value_6, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_1957f14694 = False
def fn____tagcompiler_target_npm_catalog_eviden_1957f14694(state, local_t2p_l44700_727a4e7e86_0, local_t2p_l44701_242a429aa4_1, local_t2p_l44702_7cb92c7f1e_2, local_t2p_l44703_6a162e5323_3, local_t2p_l44704_3ee6fdd8fb_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_1957f14694"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_1957f14694, unit_075e3de9b61f
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_1957f14694:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_7 as unit_075e3de9b61f
        _linked_fn____tagcompiler_target_npm_catalog_eviden_1957f14694 = True
    with state._heap.frame(state, (local_t2p_l44700_727a4e7e86_0, local_t2p_l44701_242a429aa4_1, local_t2p_l44702_7cb92c7f1e_2, local_t2p_l44703_6a162e5323_3, local_t2p_l44704_3ee6fdd8fb_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44700_727a4e7e86_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44704_3ee6fdd8fb_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44701_242a429aa4_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44702_7cb92c7f1e_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44703_6a162e5323_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_075e3de9b61f.fn____tagcompiler_target_npm_catalog_eviden_0413f1a67a(state, value_7, value_9, value_12, value_15, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_8d616456ac = False
def fn____tagcompiler_target_npm_catalog_eviden_8d616456ac(state, local_t2p_l44727_70372a27e3_0, local_t2p_l44728_8d02071f22_1, local_t2p_l44729_c6a6cc909d_2, local_t2p_l44730_5b5221289c_3, local_t2p_l44731_2ca8343141_4, local_t2p_l44732_b96f37f9f2_5, local_t2p_l44733_b49f88959d_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_8d616456ac"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_8d616456ac, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_8d616456ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_8d616456ac = True
    with state._heap.frame(state, (local_t2p_l44727_70372a27e3_0, local_t2p_l44728_8d02071f22_1, local_t2p_l44729_c6a6cc909d_2, local_t2p_l44730_5b5221289c_3, local_t2p_l44731_2ca8343141_4, local_t2p_l44732_b96f37f9f2_5, local_t2p_l44733_b49f88959d_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l44734_28716eebeb_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l44734_28716eebeb_10.get()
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
                local_t2p_l44735_09c9b028ef_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l44735_09c9b028ef_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l44734_28716eebeb_10.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l44732_b96f37f9f2_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l44735_09c9b028ef_19.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l44733_b49f88959d_6.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_37, value_40)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l44727_70372a27e3_0.get()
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
                        local_t2p_l44738_7ce26a9f12_68 = _roots.bind(_Cell(value_68))
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l44738_7ce26a9f12_68.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = "useInsertionEffect"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_73,))
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_72, value_75)
                        _roots.operands[-1].append(value_76)
                        local_t2p_l44739_27e8a479c9_76 = _roots.bind(_Cell(value_76))
                    with _roots.heap.statement_context:
                        value_78 = local_t2p_l44738_7ce26a9f12_68.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = local_t2p_l44739_27e8a479c9_76.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_80, value_83)
                        _roots.operands[-1].append(value_84)
                        local_t2p_l44740_b730348740_84 = _roots.bind(_Cell(value_84))
                    value_86 = local_t2p_l44740_b730348740_84.get()
                    _roots.operands[-1].append(value_86)
                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                    _roots.operands[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _roots.operands[-1].append(value_88)
                    value_89 = local_t2p_l44738_7ce26a9f12_68.get()
                    _roots.operands[-1].append(value_89)
                    value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                    _roots.operands[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _roots.operands[-1].append(value_91)
                    value_92 = local_t2p_l44739_27e8a479c9_76.get()
                    _roots.operands[-1].append(value_92)
                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                    _roots.operands[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _roots.operands[-1].append(value_94)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_95 = local_t2p_l44734_28716eebeb_10.get()
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell("a")
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_96, value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = local_t2p_l44735_09c9b028ef_19.get()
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
                            local_t2p_l44741_42da0e7790_105 = _roots.bind(_Cell(value_105))
                        value_107 = _roots.keep(local_t2p_l44741_42da0e7790_105)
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

_linked_fn____tagcompiler_target_npm_catalog_eviden_3b73eb2645 = False
def fn____tagcompiler_target_npm_catalog_eviden_3b73eb2645(state, local_t2p_l44867_b427cd2393_0, local_t2p_l44868_75155f766f_1, local_t2p_l44869_866c13f0ce_2, local_t2p_l44870_26f02495a3_3, local_t2p_l44871_2bfe2fe82b_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_3b73eb2645"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_3b73eb2645, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_3b73eb2645:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_3b73eb2645 = True
    with state._heap.frame(state, (local_t2p_l44867_b427cd2393_0, local_t2p_l44868_75155f766f_1, local_t2p_l44869_866c13f0ce_2, local_t2p_l44870_26f02495a3_3, local_t2p_l44871_2bfe2fe82b_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l44867_b427cd2393_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("U")
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_27, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("current")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_30, value_31)
                        _roots.operands[-1].append(value_32)
                        local_t2p_l44874_a048c1c5a3_32 = _roots.bind(_Cell(value_32))
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l44874_a048c1c5a3_32.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = "useTransition"
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_37,))
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_36, value_39)
                        _roots.operands[-1].append(value_40)
                        local_t2p_l44875_025716b2da_40 = _roots.bind(_Cell(value_40))
                    with _roots.heap.statement_context:
                        value_42 = local_t2p_l44874_a048c1c5a3_32.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = local_t2p_l44875_025716b2da_40.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_44, value_47)
                        _roots.operands[-1].append(value_48)
                        local_t2p_l44876_53e2bc60e0_48 = _roots.bind(_Cell(value_48))
                    value_50 = local_t2p_l44876_53e2bc60e0_48.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = local_t2p_l44874_a048c1c5a3_32.get()
                    _roots.operands[-1].append(value_53)
                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = local_t2p_l44875_025716b2da_40.get()
                    _roots.operands[-1].append(value_56)
                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                    _roots.operands[-1].append(value_57)
                    value_58 = _Cell(value_57)
                    _roots.operands[-1].append(value_58)
                    with _roots.heap.scope_context:
                        try:
                            value_59 = _Vector([], 0)
                            local_t2p_l44877_ee7ef8adcd_59 = _roots.bind(_Cell(value_59))
                        finally:
                            _roots.heap.poll()
                        value_61 = _roots.keep(local_t2p_l44877_ee7ef8adcd_59)
                        value_62 = _roots.keep(value_61)
                    value_63 = _Cell(value_62)
                    _roots.operands[-1].append(value_63)
                    value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_52, value_55, value_58, value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = _roots.keep(value_64)
                _roots.operands[0].append(value_65)
                return value_65
            try:
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_66)
                return value_66
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
