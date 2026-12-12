# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_clsx._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_clsx import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_e225eaee33 = False
def fn____tagcompiler_target_npm_catalog_eviden_e225eaee33(state, local_t2p_l17089_2898dd7793_0, local_t2p_l17090_3ddb5c5b50_1, local_t2p_l17091_cdaf2f6dec_2, local_t2p_l17092_cf20f309da_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_e225eaee33"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_e225eaee33, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_e225eaee33:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_e225eaee33 = True
    with state._heap.frame(state, (local_t2p_l17089_2898dd7793_0, local_t2p_l17090_3ddb5c5b50_1, local_t2p_l17091_cdaf2f6dec_2, local_t2p_l17092_cf20f309da_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("t")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l17093_2f63bcd545_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l17093_2f63bcd545_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_10, value_12)
            with _roots.heap.statement_context:
                value_14 = _Cell("f")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(True)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l17094_958008b33e_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l17094_958008b33e_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_19, value_21)
            with _roots.heap.statement_context:
                value_23 = _Cell("n")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l17095_92a4cc25ee_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l17095_92a4cc25ee_25.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_28, value_30)
            with _roots.heap.statement_context:
                value_32 = _Cell("o")
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(True)
                _roots.operands[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_32, value_33)
                _roots.operands[-1].append(value_34)
                local_t2p_l17096_1322da82b6_34 = _roots.bind(_Cell(value_34))
            with _roots.heap.statement_context:
                value_36 = local_t2p_l17096_1322da82b6_34.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_37, value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l17095_92a4cc25ee_25.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = ""
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_43,))
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_42, value_45)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_47 = "string"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_47,))
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = local_t2p_l17092_cf20f309da_3.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_52)
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_54,))
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472(state, value_49, value_56)
                        value_58 = value_57
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_58,))
                        _roots.operands[-1].append(value_59)
                        local_t2p_l17097_3d4c1a7653_59 = _roots.bind(_Cell(value_59))
                    value_61 = local_t2p_l17097_3d4c1a7653_59.get()
                    _roots.operands[-1].append(value_61)
                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                    _roots.operands[-1].append(value_62)
                    value_63 = _Cell(value_62)
                    _roots.operands[-1].append(value_63)
                    value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_63)
                    if value_64:
                        value_66 = local_t2p_l17097_3d4c1a7653_59.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                        _roots.operands[-1].append(value_67)
                        value_65 = value_67
                    else:
                        value_68 = "number"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_68,))
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l17092_cf20f309da_3.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_73)
                        value_75 = value_74
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_75,))
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472(state, value_70, value_77)
                        value_79 = value_78
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_79,))
                        _roots.operands[-1].append(value_80)
                        value_65 = value_80
                    value_81 = _roots.keep(value_65)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_82)
                if value_83:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_84 = local_t2p_l17095_92a4cc25ee_25.get()
                                    _roots.operands[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _Cell("n")
                                    _roots.operands[-1].append(value_86)
                                    value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_85, value_86)
                                    _roots.operands[-1].append(value_87)
                                    local_t2p_l17098_d2b55b8bd5_87 = _roots.bind(_Cell(value_87))
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_89 = local_t2p_l17098_d2b55b8bd5_87.get()
                                        _roots.operands[-1].append(value_89)
                                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                        _roots.operands[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _roots.operands[-1].append(value_91)
                                        value_92 = local_t2p_l17092_cf20f309da_3.get()
                                        _roots.operands[-1].append(value_92)
                                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                        _roots.operands[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _roots.operands[-1].append(value_94)
                                        value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_91, value_94)
                                        _roots.operands[-1].append(value_95)
                                        local_t2p_l17099_ccfcae6584_95 = _roots.bind(_Cell(value_95))
                                    with _roots.heap.statement_context:
                                        value_97 = local_t2p_l17095_92a4cc25ee_25.get()
                                        _roots.operands[-1].append(value_97)
                                        value_98 = _Cell(value_97)
                                        _roots.operands[-1].append(value_98)
                                        value_99 = local_t2p_l17099_ccfcae6584_95.get()
                                        _roots.operands[-1].append(value_99)
                                        value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                        _roots.operands[-1].append(value_100)
                                        value_101 = _Cell(value_100)
                                        _roots.operands[-1].append(value_101)
                                        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_98, value_101)
                                    value_103 = local_t2p_l17099_ccfcae6584_95.get()
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _roots.keep(value_104)
                                value_106 = _roots.keep(value_105)
                            value_107 = _roots.keep(value_106)
                else:
                    with _roots.heap.statement_context:
                        value_108 = "object"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_108,))
                        _roots.operands[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        value_111 = local_t2p_l17092_cf20f309da_3.get()
                        _roots.operands[-1].append(value_111)
                        value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                        _roots.operands[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _roots.operands[-1].append(value_113)
                        value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_113)
                        value_115 = value_114
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_115,))
                        _roots.operands[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _roots.operands[-1].append(value_117)
                        value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472(state, value_110, value_117)
                        value_119 = value_118
                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_119,))
                        _roots.operands[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _roots.operands[-1].append(value_121)
                        value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_121)
                        if value_122:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_123 = _Cell("Array")
                                        _roots.operands[-1].append(value_123)
                                        value_124 = _Cell(True)
                                        _roots.operands[-1].append(value_124)
                                        value_125 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_123, value_124)
                                        _roots.operands[-1].append(value_125)
                                        local_t2p_l17100_480853f279_125 = _roots.bind(_Cell(value_125))
                                    with _roots.heap.statement_context:
                                        value_127 = local_t2p_l17100_480853f279_125.get()
                                        _roots.operands[-1].append(value_127)
                                        value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                        _roots.operands[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _roots.operands[-1].append(value_129)
                                        value_130 = "isArray"
                                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_130,))
                                        _roots.operands[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _roots.operands[-1].append(value_132)
                                        value_133 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_129, value_132)
                                        _roots.operands[-1].append(value_133)
                                        local_t2p_l17101_5d4af45692_133 = _roots.bind(_Cell(value_133))
                                    with _roots.heap.statement_context:
                                        value_135 = local_t2p_l17100_480853f279_125.get()
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                        _roots.operands[-1].append(value_136)
                                        value_137 = _Cell(value_136)
                                        _roots.operands[-1].append(value_137)
                                        value_138 = local_t2p_l17101_5d4af45692_133.get()
                                        _roots.operands[-1].append(value_138)
                                        value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                                        _roots.operands[-1].append(value_139)
                                        value_140 = _Cell(value_139)
                                        _roots.operands[-1].append(value_140)
                                        value_141 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_137, value_140)
                                        _roots.operands[-1].append(value_141)
                                        local_t2p_l17102_3e30d4863f_141 = _roots.bind(_Cell(value_141))
                                    value_143 = local_t2p_l17102_3e30d4863f_141.get()
                                    _roots.operands[-1].append(value_143)
                                    value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                    _roots.operands[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _roots.operands[-1].append(value_145)
                                    value_146 = local_t2p_l17100_480853f279_125.get()
                                    _roots.operands[-1].append(value_146)
                                    value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                                    _roots.operands[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _roots.operands[-1].append(value_148)
                                    value_149 = local_t2p_l17101_5d4af45692_133.get()
                                    _roots.operands[-1].append(value_149)
                                    value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                                    _roots.operands[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _roots.operands[-1].append(value_151)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_152 = local_t2p_l17092_cf20f309da_3.get()
                                            value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                            value_154 = _Cell(value_153)
                                            value_155 = _Vector([value_154], 1)
                                            local_t2p_l17103_e9e468af58_155 = _roots.bind(_Cell(value_155))
                                        finally:
                                            _roots.heap.poll()
                                        value_157 = _roots.keep(local_t2p_l17103_e9e468af58_155)
                                        value_158 = _roots.keep(value_157)
                                    value_159 = _Cell(value_158)
                                    _roots.operands[-1].append(value_159)
                                    value_160 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_145, value_148, value_151, value_159)
                                    _roots.operands[-1].append(value_160)
                                    value_161 = _roots.keep(value_160)
                                value_162 = _Cell(value_161)
                                _roots.operands[-1].append(value_162)
                                value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_162)
                                if value_163:
                                    with _roots.heap.statement_context:
                                        value_164 = local_t2p_l17096_1322da82b6_34.get()
                                        _roots.operands[-1].append(value_164)
                                        value_165 = _Cell(value_164)
                                        _roots.operands[-1].append(value_165)
                                        value_166 = local_t2p_l17092_cf20f309da_3.get()
                                        _roots.operands[-1].append(value_166)
                                        value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                                        _roots.operands[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _roots.operands[-1].append(value_168)
                                        value_169 = _Cell("length")
                                        _roots.operands[-1].append(value_169)
                                        value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_168, value_169)
                                        _roots.operands[-1].append(value_170)
                                        value_171 = _Cell(value_170)
                                        _roots.operands[-1].append(value_171)
                                        value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_165, value_171)
                                    with _roots.heap.statement_context:
                                        def value_173():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_174 = 0.0
                                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_174,))
                                                            local_t2p_l17104_50728f41f4_175 = _roots.bind(_Cell(value_175))
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            value_177 = local_t2p_l17093_2f63bcd545_7.get()
                                                            _roots.operands[-1].append(value_177)
                                                            value_178 = _Cell(value_177)
                                                            _roots.operands[-1].append(value_178)
                                                            value_179 = local_t2p_l17104_50728f41f4_175.get()
                                                            _roots.operands[-1].append(value_179)
                                                            value_180 = _storage._copy_37f69ecb266d05(value_179, False)
                                                            _roots.operands[-1].append(value_180)
                                                            value_181 = _Cell(value_180)
                                                            _roots.operands[-1].append(value_181)
                                                            value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_178, value_181)
                                                        value_183 = local_t2p_l17104_50728f41f4_175.get()
                                                        _roots.operands[-1].append(value_183)
                                                        value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                                                        _roots.operands[-1].append(value_184)
                                                        value_185 = _roots.keep(value_184)
                                                    value_186 = _roots.keep(value_185)
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_187 = local_t2p_l17093_2f63bcd545_7.get()
                                                        _roots.operands[-1].append(value_187)
                                                        value_188 = _Cell(value_187)
                                                        _roots.operands[-1].append(value_188)
                                                        value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_188)
                                                        _roots.operands[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _roots.operands[-1].append(value_190)
                                                        value_191 = local_t2p_l17096_1322da82b6_34.get()
                                                        _roots.operands[-1].append(value_191)
                                                        value_192 = _Cell(value_191)
                                                        _roots.operands[-1].append(value_192)
                                                        value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_192)
                                                        _roots.operands[-1].append(value_193)
                                                        value_194 = _Cell(value_193)
                                                        _roots.operands[-1].append(value_194)
                                                        value_195 = _Cell("Lt")
                                                        _roots.operands[-1].append(value_195)
                                                        value_196 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_190, value_194, value_195)
                                                        value_197 = value_196
                                                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_197,))
                                                        _roots.operands[-1].append(value_198)
                                                        value_199 = _Cell(value_198)
                                                        _roots.operands[-1].append(value_199)
                                                        value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_199)
                                                        value_201 = value_200
                                                    if not value_201:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_202 = local_t2p_l17092_cf20f309da_3.get()
                                                                            _roots.operands[-1].append(value_202)
                                                                            value_203 = _storage._copy_37f69ecb266d05(value_202, False)
                                                                            _roots.operands[-1].append(value_203)
                                                                            value_204 = _Cell(value_203)
                                                                            _roots.operands[-1].append(value_204)
                                                                            value_205 = local_t2p_l17093_2f63bcd545_7.get()
                                                                            _roots.operands[-1].append(value_205)
                                                                            value_206 = _Cell(value_205)
                                                                            _roots.operands[-1].append(value_206)
                                                                            value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_206)
                                                                            _roots.operands[-1].append(value_207)
                                                                            value_208 = _Cell(value_207)
                                                                            _roots.operands[-1].append(value_208)
                                                                            value_209 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_204, value_208)
                                                                            _roots.operands[-1].append(value_209)
                                                                            local_t2p_l17105_fa6f609572_209 = _roots.bind(_Cell(value_209))
                                                                        value_211 = local_t2p_l17105_fa6f609572_209.get()
                                                                        _roots.operands[-1].append(value_211)
                                                                        value_212 = _storage._copy_37f69ecb266d05(value_211, False)
                                                                        _roots.operands[-1].append(value_212)
                                                                        value_213 = _Cell(value_212)
                                                                        _roots.operands[-1].append(value_213)
                                                                        value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_213)
                                                                        if value_214:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_216 = _Cell("___tagcompiler_target_npm_catalog_evidence_20261017_cache_packages_7989b441606d52b0566561b4777f3a386030d7a67df793e2395a3607b6e35926c779d1a5e5ed1959aabae6438681448d7ac1080e407d2126d383f24af5d84264_package_dist_clsx_mjs:9")
                                                                                        _roots.operands[-1].append(value_216)
                                                                                        value_217 = _Cell("r")
                                                                                        _roots.operands[-1].append(value_217)
                                                                                        value_218 = _Cell(1.0)
                                                                                        _roots.operands[-1].append(value_218)
                                                                                        value_219 = _Cell("function r(e){var t,f,n=\"\";if(\"string\"==typeof e||\"number\"==typeof e)n+=e;else if(\"object\"==typeof e)if(Array.isArray(e)){var o=e.length;for(t=0;t<o;t++)e[t]&&(f=r(e[t]))&&(n&&(n+=\" \"),n+=f)}else for(f in e)e[f]&&(n&&(n+=\" \"),n+=f);return n}")
                                                                                        _roots.operands[-1].append(value_219)
                                                                                        value_220 = _Cell(True)
                                                                                        _roots.operands[-1].append(value_220)
                                                                                        value_221 = _Cell(True)
                                                                                        _roots.operands[-1].append(value_221)
                                                                                        def value_222():
                                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                                return fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                            def clone():
                                                                                                return value_222()
                                                                                            return _Function(fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8), (state, ))
                                                                                        value_223 = _roots.keep(value_222())
                                                                                        value_224 = _Cell(value_223)
                                                                                        _roots.operands[-1].append(value_224)
                                                                                        value_225 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_216, value_217, value_218, value_219, value_220, value_221, value_224)
                                                                                        _roots.operands[-1].append(value_225)
                                                                                        value_226 = _Cell(value_225)
                                                                                        _roots.operands[-1].append(value_226)
                                                                                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                                                        _roots.operands[-1].append(value_227)
                                                                                        value_228 = _Cell(value_227)
                                                                                        _roots.operands[-1].append(value_228)
                                                                                        def value_229():
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_230 = local_t2p_l17092_cf20f309da_3.get()
                                                                                                    _roots.operands[-1].append(value_230)
                                                                                                    value_231 = _storage._copy_37f69ecb266d05(value_230, False)
                                                                                                    _roots.operands[-1].append(value_231)
                                                                                                    value_232 = _Cell(value_231)
                                                                                                    _roots.operands[-1].append(value_232)
                                                                                                    value_233 = local_t2p_l17093_2f63bcd545_7.get()
                                                                                                    _roots.operands[-1].append(value_233)
                                                                                                    value_234 = _Cell(value_233)
                                                                                                    _roots.operands[-1].append(value_234)
                                                                                                    value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_234)
                                                                                                    _roots.operands[-1].append(value_235)
                                                                                                    value_236 = _Cell(value_235)
                                                                                                    _roots.operands[-1].append(value_236)
                                                                                                    value_237 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_232, value_236)
                                                                                                    _roots.operands[-1].append(value_237)
                                                                                                    value_238 = _Cell(value_237)
                                                                                                    _roots.operands[-1].append(value_238)
                                                                                                    value_239 = _roots.keep(_Vector([value_238], 1))
                                                                                                    local_t2p_l17106_fcde54caa1_239 = _roots.bind(_Cell(value_239))
                                                                                                value_241 = _roots.keep(local_t2p_l17106_fcde54caa1_239)
                                                                                                value_242 = _roots.keep(value_241)
                                                                                            return value_242
                                                                                        value_243 = _roots.keep(value_229())
                                                                                        value_244 = _Cell(value_243)
                                                                                        _roots.operands[-1].append(value_244)
                                                                                        value_245 = _Cell("r")
                                                                                        _roots.operands[-1].append(value_245)
                                                                                        value_246 = _Cell(True)
                                                                                        _roots.operands[-1].append(value_246)
                                                                                        value_247 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_226, value_228, value_244, value_245, value_246)
                                                                                        _roots.operands[-1].append(value_247)
                                                                                        local_t2p_l17107_8b54829faf_247 = _roots.bind(_Cell(value_247))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_249 = local_t2p_l17094_958008b33e_16.get()
                                                                                        _roots.operands[-1].append(value_249)
                                                                                        value_250 = _Cell(value_249)
                                                                                        _roots.operands[-1].append(value_250)
                                                                                        value_251 = local_t2p_l17107_8b54829faf_247.get()
                                                                                        _roots.operands[-1].append(value_251)
                                                                                        value_252 = _storage._copy_37f69ecb266d05(value_251, False)
                                                                                        _roots.operands[-1].append(value_252)
                                                                                        value_253 = _Cell(value_252)
                                                                                        _roots.operands[-1].append(value_253)
                                                                                        value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_250, value_253)
                                                                                    value_255 = local_t2p_l17107_8b54829faf_247.get()
                                                                                    _roots.operands[-1].append(value_255)
                                                                                    value_256 = _storage._copy_37f69ecb266d05(value_255, False)
                                                                                    _roots.operands[-1].append(value_256)
                                                                                    value_257 = _roots.keep(value_256)
                                                                                value_258 = _roots.keep(value_257)
                                                                            value_215 = value_258
                                                                        else:
                                                                            value_259 = local_t2p_l17105_fa6f609572_209.get()
                                                                            _roots.operands[-1].append(value_259)
                                                                            value_260 = _storage._copy_37f69ecb266d05(value_259, False)
                                                                            _roots.operands[-1].append(value_260)
                                                                            value_215 = value_260
                                                                        value_261 = _roots.keep(value_215)
                                                                    local_t2p_l17108_a3548a03f3_261 = _roots.bind(_Cell(value_261))
                                                                value_263 = local_t2p_l17108_a3548a03f3_261.get()
                                                                _roots.operands[-1].append(value_263)
                                                                value_264 = _storage._copy_37f69ecb266d05(value_263, False)
                                                                _roots.operands[-1].append(value_264)
                                                                value_265 = _Cell(value_264)
                                                                _roots.operands[-1].append(value_265)
                                                                value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_265)
                                                                if value_266:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_268 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                    _roots.operands[-1].append(value_268)
                                                                                    value_269 = _Cell(value_268)
                                                                                    _roots.operands[-1].append(value_269)
                                                                                    value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_269)
                                                                                    _roots.operands[-1].append(value_270)
                                                                                    local_t2p_l17109_e5e1b6ac82_270 = _roots.bind(_Cell(value_270))
                                                                                value_272 = local_t2p_l17109_e5e1b6ac82_270.get()
                                                                                _roots.operands[-1].append(value_272)
                                                                                value_273 = _storage._copy_37f69ecb266d05(value_272, False)
                                                                                _roots.operands[-1].append(value_273)
                                                                                value_274 = _Cell(value_273)
                                                                                _roots.operands[-1].append(value_274)
                                                                                value_275 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_274)
                                                                                if value_275:
                                                                                    def value_277():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_278 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                                    _roots.operands[-1].append(value_278)
                                                                                                    value_279 = _Cell(value_278)
                                                                                                    _roots.operands[-1].append(value_279)
                                                                                                    value_280 = _Cell("n")
                                                                                                    _roots.operands[-1].append(value_280)
                                                                                                    value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_279, value_280)
                                                                                                    _roots.operands[-1].append(value_281)
                                                                                                    local_t2p_l17110_d779e2fc84_281 = _roots.bind(_Cell(value_281))
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_283 = local_t2p_l17110_d779e2fc84_281.get()
                                                                                                        _roots.operands[-1].append(value_283)
                                                                                                        value_284 = _storage._copy_37f69ecb266d05(value_283, False)
                                                                                                        _roots.operands[-1].append(value_284)
                                                                                                        value_285 = _Cell(value_284)
                                                                                                        _roots.operands[-1].append(value_285)
                                                                                                        value_286 = " "
                                                                                                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_286,))
                                                                                                        _roots.operands[-1].append(value_287)
                                                                                                        value_288 = _Cell(value_287)
                                                                                                        _roots.operands[-1].append(value_288)
                                                                                                        value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_285, value_288)
                                                                                                        _roots.operands[-1].append(value_289)
                                                                                                        local_t2p_l17111_12f28ce36a_289 = _roots.bind(_Cell(value_289))
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_291 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                                        _roots.operands[-1].append(value_291)
                                                                                                        value_292 = _Cell(value_291)
                                                                                                        _roots.operands[-1].append(value_292)
                                                                                                        value_293 = local_t2p_l17111_12f28ce36a_289.get()
                                                                                                        _roots.operands[-1].append(value_293)
                                                                                                        value_294 = _storage._copy_37f69ecb266d05(value_293, False)
                                                                                                        _roots.operands[-1].append(value_294)
                                                                                                        value_295 = _Cell(value_294)
                                                                                                        _roots.operands[-1].append(value_295)
                                                                                                        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_292, value_295)
                                                                                                    value_297 = local_t2p_l17111_12f28ce36a_289.get()
                                                                                                    _roots.operands[-1].append(value_297)
                                                                                                    value_298 = _storage._copy_37f69ecb266d05(value_297, False)
                                                                                                    _roots.operands[-1].append(value_298)
                                                                                                    value_299 = _roots.keep(value_298)
                                                                                                value_300 = _roots.keep(value_299)
                                                                                            value_301 = _roots.keep(value_300)
                                                                                        return value_301
                                                                                    value_302 = _roots.keep(value_277())
                                                                                    value_276 = value_302
                                                                                else:
                                                                                    value_303 = local_t2p_l17109_e5e1b6ac82_270.get()
                                                                                    _roots.operands[-1].append(value_303)
                                                                                    value_304 = _storage._copy_37f69ecb266d05(value_303, False)
                                                                                    _roots.operands[-1].append(value_304)
                                                                                    value_276 = value_304
                                                                                value_305 = _roots.keep(value_276)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_306 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                    _roots.operands[-1].append(value_306)
                                                                                    value_307 = _Cell(value_306)
                                                                                    _roots.operands[-1].append(value_307)
                                                                                    value_308 = _Cell("n")
                                                                                    _roots.operands[-1].append(value_308)
                                                                                    value_309 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_307, value_308)
                                                                                    _roots.operands[-1].append(value_309)
                                                                                    local_t2p_l17112_f0a63b5b30_309 = _roots.bind(_Cell(value_309))
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_311 = local_t2p_l17112_f0a63b5b30_309.get()
                                                                                        _roots.operands[-1].append(value_311)
                                                                                        value_312 = _storage._copy_37f69ecb266d05(value_311, False)
                                                                                        _roots.operands[-1].append(value_312)
                                                                                        value_313 = _Cell(value_312)
                                                                                        _roots.operands[-1].append(value_313)
                                                                                        value_314 = local_t2p_l17094_958008b33e_16.get()
                                                                                        _roots.operands[-1].append(value_314)
                                                                                        value_315 = _Cell(value_314)
                                                                                        _roots.operands[-1].append(value_315)
                                                                                        value_316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_315)
                                                                                        _roots.operands[-1].append(value_316)
                                                                                        value_317 = _Cell(value_316)
                                                                                        _roots.operands[-1].append(value_317)
                                                                                        value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_313, value_317)
                                                                                        _roots.operands[-1].append(value_318)
                                                                                        local_t2p_l17113_25e4d737e2_318 = _roots.bind(_Cell(value_318))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_320 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                        _roots.operands[-1].append(value_320)
                                                                                        value_321 = _Cell(value_320)
                                                                                        _roots.operands[-1].append(value_321)
                                                                                        value_322 = local_t2p_l17113_25e4d737e2_318.get()
                                                                                        _roots.operands[-1].append(value_322)
                                                                                        value_323 = _storage._copy_37f69ecb266d05(value_322, False)
                                                                                        _roots.operands[-1].append(value_323)
                                                                                        value_324 = _Cell(value_323)
                                                                                        _roots.operands[-1].append(value_324)
                                                                                        value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_321, value_324)
                                                                                    value_326 = local_t2p_l17113_25e4d737e2_318.get()
                                                                                    _roots.operands[-1].append(value_326)
                                                                                    value_327 = _storage._copy_37f69ecb266d05(value_326, False)
                                                                                    _roots.operands[-1].append(value_327)
                                                                                    value_328 = _roots.keep(value_327)
                                                                                value_329 = _roots.keep(value_328)
                                                                            value_330 = _roots.keep(value_329)
                                                                        value_331 = _roots.keep(value_330)
                                                                    value_267 = value_331
                                                                else:
                                                                    value_332 = local_t2p_l17108_a3548a03f3_261.get()
                                                                    _roots.operands[-1].append(value_332)
                                                                    value_333 = _storage._copy_37f69ecb266d05(value_332, False)
                                                                    _roots.operands[-1].append(value_333)
                                                                    value_267 = value_333
                                                                value_334 = _roots.keep(value_267)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_335 = local_t2p_l17093_2f63bcd545_7.get()
                                                                    _roots.operands[-1].append(value_335)
                                                                    value_336 = _Cell(value_335)
                                                                    _roots.operands[-1].append(value_336)
                                                                    value_337 = _Cell("t")
                                                                    _roots.operands[-1].append(value_337)
                                                                    value_338 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_336, value_337)
                                                                    _roots.operands[-1].append(value_338)
                                                                    value_339 = _Cell(value_338)
                                                                    _roots.operands[-1].append(value_339)
                                                                    value_340 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_339)
                                                                    local_t2p_l17114_e921296485_340 = value_340
                                                                try:
                                                                    value_342 = local_t2p_l17114_e921296485_340
                                                                    value_343 = value_342 + 1.0
                                                                    value_344 = value_343
                                                                    value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_344,))
                                                                    local_t2p_l17115_668255c9e1_345 = _roots.bind(_Cell(value_345))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    value_347 = local_t2p_l17093_2f63bcd545_7.get()
                                                                    _roots.operands[-1].append(value_347)
                                                                    value_348 = _Cell(value_347)
                                                                    _roots.operands[-1].append(value_348)
                                                                    value_349 = local_t2p_l17115_668255c9e1_345.get()
                                                                    _roots.operands[-1].append(value_349)
                                                                    value_350 = _storage._copy_37f69ecb266d05(value_349, False)
                                                                    _roots.operands[-1].append(value_350)
                                                                    value_351 = _Cell(value_350)
                                                                    _roots.operands[-1].append(value_351)
                                                                    value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_348, value_351)
                                                                value_353 = local_t2p_l17114_e921296485_340
                                                                value_354 = value_353
                                                                value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_354,))
                                                                _roots.operands[-1].append(value_355)
                                                                value_356 = _roots.keep(value_355)
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_173()
                                else:
                                    with _roots.heap.statement_context:
                                        def value_357():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_358 = local_t2p_l17092_cf20f309da_3.get()
                                                    _roots.operands[-1].append(value_358)
                                                    value_359 = _storage._copy_37f69ecb266d05(value_358, False)
                                                    _roots.operands[-1].append(value_359)
                                                    value_360 = _Cell(value_359)
                                                    _roots.operands[-1].append(value_360)
                                                    value_361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInStart_221770____f9bde8282e(state, value_360)
                                                    _roots.operands[-1].append(value_361)
                                                    local_t2p_l17116_dbb927dfe4_361 = _roots.bind(_Cell(value_361))
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        with _roots.heap.statement_context:
                                                            value_363 = local_t2p_l17116_dbb927dfe4_361.get()
                                                            _roots.operands[-1].append(value_363)
                                                            value_364 = _storage._copy_37f69ecb266d05(value_363, False)
                                                            _roots.operands[-1].append(value_364)
                                                            value_365 = _Cell(value_364)
                                                            _roots.operands[-1].append(value_365)
                                                            value_366 = unit_232313f05355.fn_t2p_rt_core_ts_jsForInNext_225572____5f7225dcd0(state, value_365)
                                                            value_367 = value_366
                                                        if not value_367:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_368 = local_t2p_l17094_958008b33e_16.get()
                                                                _roots.operands[-1].append(value_368)
                                                                value_369 = _Cell(value_368)
                                                                _roots.operands[-1].append(value_369)
                                                                value_370 = local_t2p_l17116_dbb927dfe4_361.get()
                                                                _roots.operands[-1].append(value_370)
                                                                value_371 = _storage._copy_37f69ecb266d05(value_370, False)
                                                                _roots.operands[-1].append(value_371)
                                                                value_372 = _Cell(value_371)
                                                                _roots.operands[-1].append(value_372)
                                                                value_373 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForInValue_226148____6dce54d554(state, value_372)
                                                                _roots.operands[-1].append(value_373)
                                                                value_374 = _Cell(value_373)
                                                                _roots.operands[-1].append(value_374)
                                                                value_375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_369, value_374)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_376 = local_t2p_l17092_cf20f309da_3.get()
                                                                        _roots.operands[-1].append(value_376)
                                                                        value_377 = _storage._copy_37f69ecb266d05(value_376, False)
                                                                        _roots.operands[-1].append(value_377)
                                                                        value_378 = _Cell(value_377)
                                                                        _roots.operands[-1].append(value_378)
                                                                        value_379 = local_t2p_l17094_958008b33e_16.get()
                                                                        _roots.operands[-1].append(value_379)
                                                                        value_380 = _Cell(value_379)
                                                                        _roots.operands[-1].append(value_380)
                                                                        value_381 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_380)
                                                                        _roots.operands[-1].append(value_381)
                                                                        value_382 = _Cell(value_381)
                                                                        _roots.operands[-1].append(value_382)
                                                                        value_383 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_378, value_382)
                                                                        _roots.operands[-1].append(value_383)
                                                                        local_t2p_l17117_e69663bc56_383 = _roots.bind(_Cell(value_383))
                                                                    value_385 = local_t2p_l17117_e69663bc56_383.get()
                                                                    _roots.operands[-1].append(value_385)
                                                                    value_386 = _storage._copy_37f69ecb266d05(value_385, False)
                                                                    _roots.operands[-1].append(value_386)
                                                                    value_387 = _Cell(value_386)
                                                                    _roots.operands[-1].append(value_387)
                                                                    value_388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_387)
                                                                    if value_388:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_390 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                        _roots.operands[-1].append(value_390)
                                                                                        value_391 = _Cell(value_390)
                                                                                        _roots.operands[-1].append(value_391)
                                                                                        value_392 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_391)
                                                                                        _roots.operands[-1].append(value_392)
                                                                                        local_t2p_l17118_b52ce36a3d_392 = _roots.bind(_Cell(value_392))
                                                                                    value_394 = local_t2p_l17118_b52ce36a3d_392.get()
                                                                                    _roots.operands[-1].append(value_394)
                                                                                    value_395 = _storage._copy_37f69ecb266d05(value_394, False)
                                                                                    _roots.operands[-1].append(value_395)
                                                                                    value_396 = _Cell(value_395)
                                                                                    _roots.operands[-1].append(value_396)
                                                                                    value_397 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_396)
                                                                                    if value_397:
                                                                                        def value_399():
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_400 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                                        _roots.operands[-1].append(value_400)
                                                                                                        value_401 = _Cell(value_400)
                                                                                                        _roots.operands[-1].append(value_401)
                                                                                                        value_402 = _Cell("n")
                                                                                                        _roots.operands[-1].append(value_402)
                                                                                                        value_403 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_401, value_402)
                                                                                                        _roots.operands[-1].append(value_403)
                                                                                                        local_t2p_l17119_3234806e26_403 = _roots.bind(_Cell(value_403))
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_405 = local_t2p_l17119_3234806e26_403.get()
                                                                                                            _roots.operands[-1].append(value_405)
                                                                                                            value_406 = _storage._copy_37f69ecb266d05(value_405, False)
                                                                                                            _roots.operands[-1].append(value_406)
                                                                                                            value_407 = _Cell(value_406)
                                                                                                            _roots.operands[-1].append(value_407)
                                                                                                            value_408 = " "
                                                                                                            value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_408,))
                                                                                                            _roots.operands[-1].append(value_409)
                                                                                                            value_410 = _Cell(value_409)
                                                                                                            _roots.operands[-1].append(value_410)
                                                                                                            value_411 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_407, value_410)
                                                                                                            _roots.operands[-1].append(value_411)
                                                                                                            local_t2p_l17120_ac208c3b94_411 = _roots.bind(_Cell(value_411))
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_413 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                                            _roots.operands[-1].append(value_413)
                                                                                                            value_414 = _Cell(value_413)
                                                                                                            _roots.operands[-1].append(value_414)
                                                                                                            value_415 = local_t2p_l17120_ac208c3b94_411.get()
                                                                                                            _roots.operands[-1].append(value_415)
                                                                                                            value_416 = _storage._copy_37f69ecb266d05(value_415, False)
                                                                                                            _roots.operands[-1].append(value_416)
                                                                                                            value_417 = _Cell(value_416)
                                                                                                            _roots.operands[-1].append(value_417)
                                                                                                            value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_414, value_417)
                                                                                                        value_419 = local_t2p_l17120_ac208c3b94_411.get()
                                                                                                        _roots.operands[-1].append(value_419)
                                                                                                        value_420 = _storage._copy_37f69ecb266d05(value_419, False)
                                                                                                        _roots.operands[-1].append(value_420)
                                                                                                        value_421 = _roots.keep(value_420)
                                                                                                    value_422 = _roots.keep(value_421)
                                                                                                value_423 = _roots.keep(value_422)
                                                                                            return value_423
                                                                                        value_424 = _roots.keep(value_399())
                                                                                        value_398 = value_424
                                                                                    else:
                                                                                        value_425 = local_t2p_l17118_b52ce36a3d_392.get()
                                                                                        _roots.operands[-1].append(value_425)
                                                                                        value_426 = _storage._copy_37f69ecb266d05(value_425, False)
                                                                                        _roots.operands[-1].append(value_426)
                                                                                        value_398 = value_426
                                                                                    value_427 = _roots.keep(value_398)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_428 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                        _roots.operands[-1].append(value_428)
                                                                                        value_429 = _Cell(value_428)
                                                                                        _roots.operands[-1].append(value_429)
                                                                                        value_430 = _Cell("n")
                                                                                        _roots.operands[-1].append(value_430)
                                                                                        value_431 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_429, value_430)
                                                                                        _roots.operands[-1].append(value_431)
                                                                                        local_t2p_l17121_41b54f2ff6_431 = _roots.bind(_Cell(value_431))
                                                                                    def value_433():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_434 = local_t2p_l17121_41b54f2ff6_431.get()
                                                                                                _roots.operands[-1].append(value_434)
                                                                                                value_435 = _storage._copy_37f69ecb266d05(value_434, False)
                                                                                                _roots.operands[-1].append(value_435)
                                                                                                value_436 = _Cell(value_435)
                                                                                                _roots.operands[-1].append(value_436)
                                                                                                value_437 = local_t2p_l17094_958008b33e_16.get()
                                                                                                _roots.operands[-1].append(value_437)
                                                                                                value_438 = _Cell(value_437)
                                                                                                _roots.operands[-1].append(value_438)
                                                                                                value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_438)
                                                                                                _roots.operands[-1].append(value_439)
                                                                                                value_440 = _Cell(value_439)
                                                                                                _roots.operands[-1].append(value_440)
                                                                                                value_441 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_436, value_440)
                                                                                                _roots.operands[-1].append(value_441)
                                                                                                local_t2p_l17122_4378de7674_441 = _roots.bind(_Cell(value_441))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_443 = local_t2p_l17095_92a4cc25ee_25.get()
                                                                                                _roots.operands[-1].append(value_443)
                                                                                                value_444 = _Cell(value_443)
                                                                                                _roots.operands[-1].append(value_444)
                                                                                                value_445 = local_t2p_l17122_4378de7674_441.get()
                                                                                                _roots.operands[-1].append(value_445)
                                                                                                value_446 = _storage._copy_37f69ecb266d05(value_445, False)
                                                                                                _roots.operands[-1].append(value_446)
                                                                                                value_447 = _Cell(value_446)
                                                                                                _roots.operands[-1].append(value_447)
                                                                                                value_448 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_444, value_447)
                                                                                            value_449 = local_t2p_l17122_4378de7674_441.get()
                                                                                            _roots.operands[-1].append(value_449)
                                                                                            value_450 = _storage._copy_37f69ecb266d05(value_449, False)
                                                                                            _roots.operands[-1].append(value_450)
                                                                                            value_451 = _roots.keep(value_450)
                                                                                        return value_451
                                                                                    value_452 = _roots.keep(value_433())
                                                                                    value_453 = _roots.keep(value_452)
                                                                                value_454 = _roots.keep(value_453)
                                                                            value_455 = _roots.keep(value_454)
                                                                        value_389 = value_455
                                                                    else:
                                                                        value_456 = local_t2p_l17117_e69663bc56_383.get()
                                                                        _roots.operands[-1].append(value_456)
                                                                        value_457 = _storage._copy_37f69ecb266d05(value_456, False)
                                                                        _roots.operands[-1].append(value_457)
                                                                        value_389 = value_457
                                                                    value_458 = _roots.keep(value_389)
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
                                        value_357()
                        else:
                            pass
            with _roots.heap.statement_context:
                value_459 = local_t2p_l17095_92a4cc25ee_25.get()
                _roots.operands[-1].append(value_459)
                value_460 = _Cell(value_459)
                _roots.operands[-1].append(value_460)
                value_461 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_460)
                _roots.operands[-1].append(value_461)
                _roots.operands[0].append(value_461)
                return value_461
            try:
                value_462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_462)
                return value_462
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_8bf03953a3 = False
def fn____tagcompiler_target_npm_catalog_eviden_8bf03953a3(state, local_t2p_l17123_12a41d8c60_0, local_t2p_l17124_f2bfc60f00_1, local_t2p_l17125_db7416834a_2):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_8bf03953a3"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_8bf03953a3, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6a74994bc62, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_8bf03953a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_8bf03953a3 = True
    with state._heap.frame(state, (local_t2p_l17123_12a41d8c60_0, local_t2p_l17124_f2bfc60f00_1, local_t2p_l17125_db7416834a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = _Cell("arguments")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l17126_cf7cb4a705_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l17126_cf7cb4a705_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l17124_f2bfc60f00_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l17127_e9cfde8392_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l17127_e9cfde8392_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(True)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l17125_db7416834a_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_11, value_16, value_17, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_9, value_22)
            with _roots.heap.statement_context:
                value_24 = _Cell("e")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_24, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l17128_863e8dc483_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                value_28 = local_t2p_l17128_863e8dc483_26.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_29, value_31)
            with _roots.heap.statement_context:
                value_33 = _Cell("t")
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(True)
                _roots.operands[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_33, value_34)
                _roots.operands[-1].append(value_35)
                local_t2p_l17129_607de398c6_35 = _roots.bind(_Cell(value_35))
            with _roots.heap.statement_context:
                value_37 = local_t2p_l17129_607de398c6_35.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_38, value_40)
            with _roots.heap.statement_context:
                value_42 = _Cell("f")
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(True)
                _roots.operands[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_42, value_43)
                _roots.operands[-1].append(value_44)
                local_t2p_l17130_4771dfe136_44 = _roots.bind(_Cell(value_44))
            with _roots.heap.statement_context:
                value_46 = local_t2p_l17130_4771dfe136_44.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_47, value_49)
            with _roots.heap.statement_context:
                value_51 = _Cell("n")
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(True)
                _roots.operands[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_51, value_52)
                _roots.operands[-1].append(value_53)
                local_t2p_l17131_98a167068b_53 = _roots.bind(_Cell(value_53))
            with _roots.heap.statement_context:
                value_55 = local_t2p_l17131_98a167068b_53.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_56, value_58)
            with _roots.heap.statement_context:
                value_60 = _Cell("o")
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(True)
                _roots.operands[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_60, value_61)
                _roots.operands[-1].append(value_62)
                local_t2p_l17132_a2cfbab292_62 = _roots.bind(_Cell(value_62))
            with _roots.heap.statement_context:
                value_64 = local_t2p_l17132_a2cfbab292_62.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_65, value_67)
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    value_69 = local_t2p_l17130_4771dfe136_44.get()
                    _roots.operands[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _roots.operands[-1].append(value_70)
                    value_71 = 0.0
                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_71,))
                    _roots.operands[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _roots.operands[-1].append(value_73)
                    value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_70, value_73)
                with _roots.heap.statement_context:
                    value_75 = local_t2p_l17131_98a167068b_53.get()
                    _roots.operands[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _roots.operands[-1].append(value_76)
                    value_77 = ""
                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_77,))
                    _roots.operands[-1].append(value_78)
                    value_79 = _Cell(value_78)
                    _roots.operands[-1].append(value_79)
                    value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_76, value_79)
                with _roots.heap.statement_context:
                    value_81 = local_t2p_l17132_a2cfbab292_62.get()
                    _roots.operands[-1].append(value_81)
                    value_82 = _Cell(value_81)
                    _roots.operands[-1].append(value_82)
                    value_83 = local_t2p_l17126_cf7cb4a705_6.get()
                    _roots.operands[-1].append(value_83)
                    value_84 = _Cell(value_83)
                    _roots.operands[-1].append(value_84)
                    value_85 = _Cell("arguments")
                    _roots.operands[-1].append(value_85)
                    value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_84, value_85)
                    _roots.operands[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _roots.operands[-1].append(value_87)
                    value_88 = _Cell("length")
                    _roots.operands[-1].append(value_88)
                    value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_87, value_88)
                    _roots.operands[-1].append(value_89)
                    value_90 = _Cell(value_89)
                    _roots.operands[-1].append(value_90)
                    value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_82, value_90)
                with _roots.heap.statement_context:
                    while True:
                        with _roots.heap.statement_context:
                            value_92 = local_t2p_l17130_4771dfe136_44.get()
                            _roots.operands[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _roots.operands[-1].append(value_93)
                            value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_93)
                            _roots.operands[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _roots.operands[-1].append(value_95)
                            value_96 = local_t2p_l17132_a2cfbab292_62.get()
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = _Cell("Lt")
                            _roots.operands[-1].append(value_100)
                            value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_95, value_99, value_100)
                            value_102 = value_101
                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_102,))
                            _roots.operands[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _roots.operands[-1].append(value_104)
                            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_104)
                            value_106 = value_105
                        if not value_106:
                            break
                        try:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_107():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_108 = local_t2p_l17126_cf7cb4a705_6.get()
                                                                _roots.operands[-1].append(value_108)
                                                                value_109 = _Cell(value_108)
                                                                _roots.operands[-1].append(value_109)
                                                                value_110 = _Cell("arguments")
                                                                _roots.operands[-1].append(value_110)
                                                                value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_109, value_110)
                                                                _roots.operands[-1].append(value_111)
                                                                value_112 = _Cell(value_111)
                                                                _roots.operands[-1].append(value_112)
                                                                value_113 = local_t2p_l17130_4771dfe136_44.get()
                                                                _roots.operands[-1].append(value_113)
                                                                value_114 = _Cell(value_113)
                                                                _roots.operands[-1].append(value_114)
                                                                value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_114)
                                                                _roots.operands[-1].append(value_115)
                                                                value_116 = _Cell(value_115)
                                                                _roots.operands[-1].append(value_116)
                                                                value_117 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_112, value_116)
                                                                _roots.operands[-1].append(value_117)
                                                                local_t2p_l17133_819720bc7c_117 = _roots.bind(_Cell(value_117))
                                                            with _roots.heap.statement_context:
                                                                value_119 = local_t2p_l17128_863e8dc483_26.get()
                                                                _roots.operands[-1].append(value_119)
                                                                value_120 = _Cell(value_119)
                                                                _roots.operands[-1].append(value_120)
                                                                value_121 = local_t2p_l17133_819720bc7c_117.get()
                                                                _roots.operands[-1].append(value_121)
                                                                value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                                                _roots.operands[-1].append(value_122)
                                                                value_123 = _Cell(value_122)
                                                                _roots.operands[-1].append(value_123)
                                                                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_120, value_123)
                                                            value_125 = local_t2p_l17133_819720bc7c_117.get()
                                                            _roots.operands[-1].append(value_125)
                                                            value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                                                            _roots.operands[-1].append(value_126)
                                                            value_127 = _roots.keep(value_126)
                                                        value_128 = _roots.keep(value_127)
                                                    local_t2p_l17134_420488df9e_128 = _roots.bind(_Cell(value_128))
                                                value_130 = local_t2p_l17134_420488df9e_128.get()
                                                _roots.operands[-1].append(value_130)
                                                value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                                                _roots.operands[-1].append(value_131)
                                                value_132 = _Cell(value_131)
                                                _roots.operands[-1].append(value_132)
                                                value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_132)
                                                if value_133:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_135 = _Cell("___tagcompiler_target_npm_catalog_evidence_20261017_cache_packages_7989b441606d52b0566561b4777f3a386030d7a67df793e2395a3607b6e35926c779d1a5e5ed1959aabae6438681448d7ac1080e407d2126d383f24af5d84264_package_dist_clsx_mjs:9")
                                                                _roots.operands[-1].append(value_135)
                                                                value_136 = _Cell("r")
                                                                _roots.operands[-1].append(value_136)
                                                                value_137 = _Cell(1.0)
                                                                _roots.operands[-1].append(value_137)
                                                                value_138 = _Cell("function r(e){var t,f,n=\"\";if(\"string\"==typeof e||\"number\"==typeof e)n+=e;else if(\"object\"==typeof e)if(Array.isArray(e)){var o=e.length;for(t=0;t<o;t++)e[t]&&(f=r(e[t]))&&(n&&(n+=\" \"),n+=f)}else for(f in e)e[f]&&(n&&(n+=\" \"),n+=f);return n}")
                                                                _roots.operands[-1].append(value_138)
                                                                value_139 = _Cell(True)
                                                                _roots.operands[-1].append(value_139)
                                                                value_140 = _Cell(True)
                                                                _roots.operands[-1].append(value_140)
                                                                def value_141():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_141()
                                                                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8), (state, ))
                                                                value_142 = _roots.keep(value_141())
                                                                value_143 = _Cell(value_142)
                                                                _roots.operands[-1].append(value_143)
                                                                value_144 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_135, value_136, value_137, value_138, value_139, value_140, value_143)
                                                                _roots.operands[-1].append(value_144)
                                                                value_145 = _Cell(value_144)
                                                                _roots.operands[-1].append(value_145)
                                                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                                _roots.operands[-1].append(value_146)
                                                                value_147 = _Cell(value_146)
                                                                _roots.operands[-1].append(value_147)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_148 = local_t2p_l17128_863e8dc483_26.get()
                                                                        _roots.operands[-1].append(value_148)
                                                                        value_149 = _Cell(value_148)
                                                                        _roots.operands[-1].append(value_149)
                                                                        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_149)
                                                                        _roots.operands[-1].append(value_150)
                                                                        value_151 = _Cell(value_150)
                                                                        _roots.operands[-1].append(value_151)
                                                                        value_152 = _roots.keep(_Vector([value_151], 1))
                                                                        local_t2p_l17135_72ee00ee95_152 = _roots.bind(_Cell(value_152))
                                                                    value_154 = _roots.keep(local_t2p_l17135_72ee00ee95_152)
                                                                    value_155 = _roots.keep(value_154)
                                                                value_156 = _Cell(value_155)
                                                                _roots.operands[-1].append(value_156)
                                                                value_157 = _Cell("r")
                                                                _roots.operands[-1].append(value_157)
                                                                value_158 = _Cell(True)
                                                                _roots.operands[-1].append(value_158)
                                                                value_159 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_145, value_147, value_156, value_157, value_158)
                                                                _roots.operands[-1].append(value_159)
                                                                local_t2p_l17136_d2eec7c341_159 = _roots.bind(_Cell(value_159))
                                                            with _roots.heap.statement_context:
                                                                value_161 = local_t2p_l17129_607de398c6_35.get()
                                                                _roots.operands[-1].append(value_161)
                                                                value_162 = _Cell(value_161)
                                                                _roots.operands[-1].append(value_162)
                                                                value_163 = local_t2p_l17136_d2eec7c341_159.get()
                                                                _roots.operands[-1].append(value_163)
                                                                value_164 = _storage._copy_37f69ecb266d05(value_163, False)
                                                                _roots.operands[-1].append(value_164)
                                                                value_165 = _Cell(value_164)
                                                                _roots.operands[-1].append(value_165)
                                                                value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_162, value_165)
                                                            value_167 = local_t2p_l17136_d2eec7c341_159.get()
                                                            _roots.operands[-1].append(value_167)
                                                            value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                                                            _roots.operands[-1].append(value_168)
                                                            value_169 = _roots.keep(value_168)
                                                        value_170 = _roots.keep(value_169)
                                                    value_134 = value_170
                                                else:
                                                    value_171 = local_t2p_l17134_420488df9e_128.get()
                                                    _roots.operands[-1].append(value_171)
                                                    value_172 = _storage._copy_37f69ecb266d05(value_171, False)
                                                    _roots.operands[-1].append(value_172)
                                                    value_134 = value_172
                                                value_173 = _roots.keep(value_134)
                                            return value_173
                                        value_174 = _roots.keep(value_107())
                                        local_t2p_l17137_66ed3c0bef_174 = _roots.bind(_Cell(value_174))
                                    value_176 = local_t2p_l17137_66ed3c0bef_174.get()
                                    _roots.operands[-1].append(value_176)
                                    value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                                    _roots.operands[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _roots.operands[-1].append(value_178)
                                    value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_178)
                                    if value_179:
                                        def value_181():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_182 = local_t2p_l17131_98a167068b_53.get()
                                                            _roots.operands[-1].append(value_182)
                                                            value_183 = _Cell(value_182)
                                                            _roots.operands[-1].append(value_183)
                                                            value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_183)
                                                            _roots.operands[-1].append(value_184)
                                                            local_t2p_l17138_b8c502f890_184 = _roots.bind(_Cell(value_184))
                                                        value_186 = local_t2p_l17138_b8c502f890_184.get()
                                                        _roots.operands[-1].append(value_186)
                                                        value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                                        _roots.operands[-1].append(value_187)
                                                        value_188 = _Cell(value_187)
                                                        _roots.operands[-1].append(value_188)
                                                        value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_188)
                                                        if value_189:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_191 = local_t2p_l17131_98a167068b_53.get()
                                                                        _roots.operands[-1].append(value_191)
                                                                        value_192 = _Cell(value_191)
                                                                        _roots.operands[-1].append(value_192)
                                                                        value_193 = _Cell("n")
                                                                        _roots.operands[-1].append(value_193)
                                                                        value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_192, value_193)
                                                                        _roots.operands[-1].append(value_194)
                                                                        local_t2p_l17139_87b23fad5c_194 = _roots.bind(_Cell(value_194))
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_196 = local_t2p_l17139_87b23fad5c_194.get()
                                                                            _roots.operands[-1].append(value_196)
                                                                            value_197 = _storage._copy_37f69ecb266d05(value_196, False)
                                                                            _roots.operands[-1].append(value_197)
                                                                            value_198 = _Cell(value_197)
                                                                            _roots.operands[-1].append(value_198)
                                                                            value_199 = " "
                                                                            value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_199,))
                                                                            _roots.operands[-1].append(value_200)
                                                                            value_201 = _Cell(value_200)
                                                                            _roots.operands[-1].append(value_201)
                                                                            value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_198, value_201)
                                                                            _roots.operands[-1].append(value_202)
                                                                            local_t2p_l17140_1bee91df41_202 = _roots.bind(_Cell(value_202))
                                                                        with _roots.heap.statement_context:
                                                                            value_204 = local_t2p_l17131_98a167068b_53.get()
                                                                            _roots.operands[-1].append(value_204)
                                                                            value_205 = _Cell(value_204)
                                                                            _roots.operands[-1].append(value_205)
                                                                            value_206 = local_t2p_l17140_1bee91df41_202.get()
                                                                            _roots.operands[-1].append(value_206)
                                                                            value_207 = _storage._copy_37f69ecb266d05(value_206, False)
                                                                            _roots.operands[-1].append(value_207)
                                                                            value_208 = _Cell(value_207)
                                                                            _roots.operands[-1].append(value_208)
                                                                            value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_205, value_208)
                                                                        value_210 = local_t2p_l17140_1bee91df41_202.get()
                                                                        _roots.operands[-1].append(value_210)
                                                                        value_211 = _storage._copy_37f69ecb266d05(value_210, False)
                                                                        _roots.operands[-1].append(value_211)
                                                                        value_212 = _roots.keep(value_211)
                                                                    value_213 = _roots.keep(value_212)
                                                                value_214 = _roots.keep(value_213)
                                                            value_190 = value_214
                                                        else:
                                                            value_215 = local_t2p_l17138_b8c502f890_184.get()
                                                            _roots.operands[-1].append(value_215)
                                                            value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                                                            _roots.operands[-1].append(value_216)
                                                            value_190 = value_216
                                                        value_217 = _roots.keep(value_190)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_218 = local_t2p_l17131_98a167068b_53.get()
                                                            _roots.operands[-1].append(value_218)
                                                            value_219 = _Cell(value_218)
                                                            _roots.operands[-1].append(value_219)
                                                            value_220 = _Cell("n")
                                                            _roots.operands[-1].append(value_220)
                                                            value_221 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_219, value_220)
                                                            _roots.operands[-1].append(value_221)
                                                            local_t2p_l17141_bd293b26e4_221 = _roots.bind(_Cell(value_221))
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_223 = local_t2p_l17141_bd293b26e4_221.get()
                                                                _roots.operands[-1].append(value_223)
                                                                value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                                                                _roots.operands[-1].append(value_224)
                                                                value_225 = _Cell(value_224)
                                                                _roots.operands[-1].append(value_225)
                                                                value_226 = local_t2p_l17129_607de398c6_35.get()
                                                                _roots.operands[-1].append(value_226)
                                                                value_227 = _Cell(value_226)
                                                                _roots.operands[-1].append(value_227)
                                                                value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_227)
                                                                _roots.operands[-1].append(value_228)
                                                                value_229 = _Cell(value_228)
                                                                _roots.operands[-1].append(value_229)
                                                                value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_225, value_229)
                                                                _roots.operands[-1].append(value_230)
                                                                local_t2p_l17142_5fec60ac04_230 = _roots.bind(_Cell(value_230))
                                                            with _roots.heap.statement_context:
                                                                value_232 = local_t2p_l17131_98a167068b_53.get()
                                                                _roots.operands[-1].append(value_232)
                                                                value_233 = _Cell(value_232)
                                                                _roots.operands[-1].append(value_233)
                                                                value_234 = local_t2p_l17142_5fec60ac04_230.get()
                                                                _roots.operands[-1].append(value_234)
                                                                value_235 = _storage._copy_37f69ecb266d05(value_234, False)
                                                                _roots.operands[-1].append(value_235)
                                                                value_236 = _Cell(value_235)
                                                                _roots.operands[-1].append(value_236)
                                                                value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_233, value_236)
                                                            value_238 = local_t2p_l17142_5fec60ac04_230.get()
                                                            _roots.operands[-1].append(value_238)
                                                            value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                                                            _roots.operands[-1].append(value_239)
                                                            value_240 = _roots.keep(value_239)
                                                        value_241 = _roots.keep(value_240)
                                                    value_242 = _roots.keep(value_241)
                                                value_243 = _roots.keep(value_242)
                                            return value_243
                                        value_244 = _roots.keep(value_181())
                                        value_180 = value_244
                                    else:
                                        value_245 = local_t2p_l17137_66ed3c0bef_174.get()
                                        _roots.operands[-1].append(value_245)
                                        value_246 = _storage._copy_37f69ecb266d05(value_245, False)
                                        _roots.operands[-1].append(value_246)
                                        value_180 = value_246
                                    value_247 = _roots.keep(value_180)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_248 = local_t2p_l17130_4771dfe136_44.get()
                                        _roots.operands[-1].append(value_248)
                                        value_249 = _Cell(value_248)
                                        _roots.operands[-1].append(value_249)
                                        value_250 = _Cell("f")
                                        _roots.operands[-1].append(value_250)
                                        value_251 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_249, value_250)
                                        _roots.operands[-1].append(value_251)
                                        value_252 = _Cell(value_251)
                                        _roots.operands[-1].append(value_252)
                                        value_253 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_252)
                                        local_t2p_l17143_eef5d7ca19_253 = value_253
                                    try:
                                        value_255 = local_t2p_l17143_eef5d7ca19_253
                                        value_256 = value_255 + 1.0
                                        value_257 = value_256
                                        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_257,))
                                        local_t2p_l17144_34af800927_258 = _roots.bind(_Cell(value_258))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_260 = local_t2p_l17130_4771dfe136_44.get()
                                        _roots.operands[-1].append(value_260)
                                        value_261 = _Cell(value_260)
                                        _roots.operands[-1].append(value_261)
                                        value_262 = local_t2p_l17144_34af800927_258.get()
                                        _roots.operands[-1].append(value_262)
                                        value_263 = _storage._copy_37f69ecb266d05(value_262, False)
                                        _roots.operands[-1].append(value_263)
                                        value_264 = _Cell(value_263)
                                        _roots.operands[-1].append(value_264)
                                        value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_261, value_264)
                                    value_266 = local_t2p_l17143_eef5d7ca19_253
                                    value_267 = value_266
                                    value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_267,))
                                    _roots.operands[-1].append(value_268)
                                    value_269 = _roots.keep(value_268)
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_270 = local_t2p_l17131_98a167068b_53.get()
                _roots.operands[-1].append(value_270)
                value_271 = _Cell(value_270)
                _roots.operands[-1].append(value_271)
                value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_271)
                _roots.operands[-1].append(value_272)
                _roots.operands[0].append(value_272)
                return value_272
            try:
                value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_273)
                return value_273
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c = False
def fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c, unit_232313f05355, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_cc3d3f8f82.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("___tagcompiler_target_npm_catalog_evidence_20261017_cache_packages_7989b441606d52b0566561b4777f3a386030d7a67df793e2395a3607b6e35926c779d1a5e5ed1959aabae6438681448d7ac1080e407d2126d383f24af5d84264_package_dist_clsx_mjs:257")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("clsx")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("function clsx(){for(var e,t,f=0,n=\"\",o=arguments.length;f<o;f++)(e=arguments[f])&&(t=r(e))&&(n&&(n+=\" \"),n+=t);return n}")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____tagcompiler_target_npm_catalog_eviden_613f4df7c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_9()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_613f4df7c1, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_613f4df7c1), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3, value_4, value_5, value_6, value_7, value_8, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_13)
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_3a2bab64cc(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_3a2bab64cc"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l17145_fd951ecc23_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l17145_fd951ecc23_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_e0de69e8ff = False
def fn____tagcompiler_target_npm_catalog_eviden_e0de69e8ff(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_e0de69e8ff"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_e0de69e8ff, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_e0de69e8ff:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_e0de69e8ff = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc = False
def fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc, unit_5f1acd6a945c
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("clsx")
                _roots.operands[-1].append(value_1)
                value_2 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("clsx_257")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____tagcompiler_target_npm_catalog_eviden_af204da1e2(state)
                    def clone():
                        return value_5()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_af204da1e2, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_af204da1e2), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("default")
                _roots.operands[-1].append(value_10)
                value_11 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("t2p_default_export_value")
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn____tagcompiler_target_npm_catalog_eviden_870d222dda(state)
                    def clone():
                        return value_14()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_870d222dda, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_870d222dda), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_6a3577135a(state, value_10, value_12, value_13, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l17146_c70753de50_19 = _roots.bind(_Cell(value_19))
            try:
                value_21 = local_t2p_l17146_c70753de50_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_c3b9ed8f28(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_c3b9ed8f28"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l17147_f3542bb599_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l17147_f3542bb599_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8 = False
def fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8(state, local_t2p_l17148_ff5f85a117_0, local_t2p_l17149_d29c61767c_1, local_t2p_l17150_f205e398e3_2, local_t2p_l17151_d05f49c73f_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_cba320b2a8 = True
    with state._heap.frame(state, (local_t2p_l17148_ff5f85a117_0, local_t2p_l17149_d29c61767c_1, local_t2p_l17150_f205e398e3_2, local_t2p_l17151_d05f49c73f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l17149_d29c61767c_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l17151_d05f49c73f_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l17148_ff5f85a117_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17151_d05f49c73f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn____tagcompiler_target_npm_catalog_eviden_e225eaee33(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_613f4df7c1(state, local_t2p_l17152_9752ceae93_0, local_t2p_l17153_68fd8ec5f5_1, local_t2p_l17154_5a675676a9_2, local_t2p_l17155_330f03cda3_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_613f4df7c1"
    with state._heap.frame(state, (local_t2p_l17152_9752ceae93_0, local_t2p_l17153_68fd8ec5f5_1, local_t2p_l17154_5a675676a9_2, local_t2p_l17155_330f03cda3_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l17153_68fd8ec5f5_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l17155_330f03cda3_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l17152_9752ceae93_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn____tagcompiler_target_npm_catalog_eviden_8bf03953a3(state, value_7, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_cce48388d8(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_cce48388d8"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____tagcompiler_target_npm_catalog_eviden_af204da1e2 = False
def fn____tagcompiler_target_npm_catalog_eviden_af204da1e2(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_af204da1e2"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_af204da1e2, unit_232313f05355
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_af204da1e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn____tagcompiler_target_npm_catalog_eviden_af204da1e2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("___tagcompiler_target_npm_catalog_evidence_20261017_cache_packages_7989b441606d52b0566561b4777f3a386030d7a67df793e2395a3607b6e35926c779d1a5e5ed1959aabae6438681448d7ac1080e407d2126d383f24af5d84264_package_dist_clsx_mjs:257")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("clsx")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(0.0)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("function clsx(){for(var e,t,f=0,n=\"\",o=arguments.length;f<o;f++)(e=arguments[f])&&(t=r(e))&&(n&&(n+=\" \"),n+=t);return n}")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____tagcompiler_target_npm_catalog_eviden_613f4df7c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_613f4df7c1, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_613f4df7c1), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_870d222dda(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_870d222dda"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_cc3d3f8f82.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____tagcompiler_target_npm_catalog_eviden_db284784c1 = False
def fn____tagcompiler_target_npm_catalog_eviden_db284784c1(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_db284784c1"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_db284784c1, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_db284784c1:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_db284784c1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____tagcompiler_target_npm_catalog_eviden_3a2bab64cc(state)
                    def clone():
                        return value_3()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_3a2bab64cc, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_3a2bab64cc), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c(state)
                    def clone():
                        return value_6()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_62a7b6c92c), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc(state)
                    def clone():
                        return value_12()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_6f76aeffcc), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____tagcompiler_target_npm_catalog_eviden_c3b9ed8f28(state)
                    def clone():
                        return value_15()
                    return _Function(fn____tagcompiler_target_npm_catalog_eviden_c3b9ed8f28, invoke, clone, state._function_code(fn____tagcompiler_target_npm_catalog_eviden_c3b9ed8f28), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_2cf6176478 = False
def fn____tagcompiler_target_npm_catalog_eviden_2cf6176478(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_2cf6176478"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_2cf6176478, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_2cf6176478:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_2cf6176478 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("default")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_c31dfea10c = False
def fn____tagcompiler_target_npm_catalog_eviden_c31dfea10c(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_c31dfea10c"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_c31dfea10c, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_c31dfea10c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_c31dfea10c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46315_a30cffb441_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46315_a30cffb441_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_f2cb38deb0(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_f2cb38deb0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_db284784c1(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_95e8a754f9(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_95e8a754f9"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_2cf6176478(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_8bce23d92c(state):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_8bce23d92c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_c31dfea10c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn____tagcompiler_target_npm_catalog_eviden_9fbc72bde4(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_9fbc72bde4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn____tagcompiler_target_npm_catalog_eviden_f2cb38deb0(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
