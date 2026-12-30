# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef"
    if not _by_value:
        local_t2p_l97_710aa6b62f_3 = local_t2p_l97_710aa6b62f_3._value if not local_t2p_l97_710aa6b62f_3._state else local_t2p_l97_710aa6b62f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bfbc2b50ba7f, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_a as unit_bfbc2b50ba7f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "segs", False, True)
        local_t2p_l98_fb80d8a83a_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "path", False, True)
        local_t2p_l99_92f082e013_7 = value_7
        value_9 = local_t2p_l98_fb80d8a83a_5
        value_10 = _Vector([], 0)
        local_t2p_l100_b145b592de_10 = _Cell(value_10)
        value_12 = local_t2p_l100_b145b592de_10
        value_13 = value_12
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_14, True)
        value_16 = local_t2p_l99_92f082e013_7
        value_17 = local_t2p_l97_710aa6b62f_3
        local_t2p_l101_11840e347f_17 = value_17
        value_19 = local_t2p_l101_11840e347f_17
        value_20 = "map"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l102_cfdbf1cea5_22 = value_22
        value_24 = local_t2p_l101_11840e347f_17
        value_25 = local_t2p_l102_cfdbf1cea5_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l103_c6600a5705_26 = value_26
        value_28 = local_t2p_l103_c6600a5705_26
        value_29 = local_t2p_l101_11840e347f_17
        value_30 = local_t2p_l102_cfdbf1cea5_22
        def value_31():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_31()
            return _Function(unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4, invoke, clone, state._function_code(unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4), (state, ))
        value_32 = value_31()
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(seg) => (typeof seg === \"object\" ? seg.key : seg)", False, True, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l104_7e36effbcb_35 = _Cell(value_35)
        value_37 = local_t2p_l104_7e36effbcb_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_38, True)
        value_40 = value_39
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_40, True)
        value_42 = local_t2p_l99_92f082e013_7
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_43, True)
        local_t2p_l105_94afa48e74_44 = value_44
        value_46 = local_t2p_l105_94afa48e74_44
        value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_46, 0.0, True)
        local_t2p_l106_ce297db04e_47 = value_47
        value_49 = None
        try:
            try:
                while True:
                    value_51 = local_t2p_l106_ce297db04e_47
                    value_52 = value_51 >= 0.0
                    value_53 = value_52
                    if not value_53:
                        break
                    try:
                        def value_54():
                            nonlocal local_t2p_l106_ce297db04e_47, local_t2p_l97_710aa6b62f_3
                            value_55 = local_t2p_l105_94afa48e74_44
                            value_56 = local_t2p_l106_ce297db04e_47
                            value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_55, value_56, True)
                            local_t2p_l107_4e12ac27c8_57 = value_57
                            local_t2p_l108_d9cd7b3475_58 = True
                            value_60 = local_t2p_l108_d9cd7b3475_58
                            if value_60:
                                value_61 = local_t2p_l107_4e12ac27c8_57
                                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_61, True)
                                value_63 = value_62
                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                value_65 = "number"
                                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_64, value_66, True)
                                value_68 = value_67
                                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
                                if value_70:
                                    local_t2p_l108_d9cd7b3475_58 = False
                                    value_71 = local_t2p_l98_fb80d8a83a_5
                                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
                                    local_t2p_l109_9cb708f1bd_72 = value_72
                                    value_74 = local_t2p_l109_9cb708f1bd_72
                                    value_75 = "push"
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                    value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_74, value_76, True)
                                    local_t2p_l110_ea352cdc7a_77 = value_77
                                    value_79 = local_t2p_l109_9cb708f1bd_72
                                    value_80 = local_t2p_l110_ea352cdc7a_77
                                    value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_79, value_80, True)
                                    local_t2p_l111_90fcc95819_81 = value_81
                                    value_83 = local_t2p_l111_90fcc95819_81
                                    value_84 = local_t2p_l109_9cb708f1bd_72
                                    value_85 = local_t2p_l110_ea352cdc7a_77
                                    value_86 = "["
                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                    value_88 = local_t2p_l107_4e12ac27c8_57
                                    value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_88, True)
                                    value_90 = "]"
                                    value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                                    value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_89, value_91, True)
                                    value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_87, value_92, True)
                                    value_94 = _Cell(value_93)
                                    value_95 = _Vector([value_94], 1)
                                    local_t2p_l112_d2555c70f0_95 = _Cell(value_95)
                                    value_97 = local_t2p_l112_d2555c70f0_95
                                    value_98 = value_97
                                    value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_83, value_84, value_85, value_98, True)
                                    value_100 = value_99
                                else:
                                    pass
                            else:
                                pass
                            value_101 = local_t2p_l108_d9cd7b3475_58
                            if value_101:
                                value_102 = local_t2p_l107_4e12ac27c8_57
                                value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_102, True)
                                value_104 = value_103
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                value_106 = "symbol"
                                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_105, value_107, True)
                                value_109 = value_108
                                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
                                value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
                                if value_111:
                                    local_t2p_l108_d9cd7b3475_58 = False
                                    value_112 = local_t2p_l98_fb80d8a83a_5
                                    value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
                                    local_t2p_l113_2af19f2002_113 = value_113
                                    value_115 = local_t2p_l113_2af19f2002_113
                                    value_116 = "push"
                                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                    value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_115, value_117, True)
                                    local_t2p_l114_c1b047f1d0_118 = value_118
                                    value_120 = local_t2p_l113_2af19f2002_113
                                    value_121 = local_t2p_l114_c1b047f1d0_118
                                    value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_120, value_121, True)
                                    local_t2p_l115_7d3eede67d_122 = value_122
                                    value_124 = local_t2p_l115_7d3eede67d_122
                                    value_125 = local_t2p_l113_2af19f2002_113
                                    value_126 = local_t2p_l114_c1b047f1d0_118
                                    value_127 = "["
                                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                    def value_129():
                                        nonlocal local_t2p_l106_ce297db04e_47, local_t2p_l108_d9cd7b3475_58, local_t2p_l97_710aa6b62f_3
                                        value_130 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                                        local_t2p_l116_1b5eaeac14_130 = value_130
                                        value_132 = local_t2p_l116_1b5eaeac14_130
                                        value_133 = "stringify"
                                        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                                        value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_132, value_134, True)
                                        local_t2p_l117_eddef7ff3e_135 = value_135
                                        value_137 = local_t2p_l116_1b5eaeac14_130
                                        value_138 = local_t2p_l117_eddef7ff3e_135
                                        value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_137, value_138, True)
                                        local_t2p_l118_0f6ac37989_139 = value_139
                                        value_141 = local_t2p_l118_0f6ac37989_139
                                        value_142 = local_t2p_l116_1b5eaeac14_130
                                        value_143 = local_t2p_l117_eddef7ff3e_135
                                        value_144 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_146 = local_t2p_l107_4e12ac27c8_57
                                        value_147 = _Cell(value_146)
                                        value_148 = _Vector([value_147], 1)
                                        local_t2p_l119_ee62bc8e3f_148 = _Cell(value_148)
                                        value_150 = local_t2p_l119_ee62bc8e3f_148
                                        value_151 = value_150
                                        value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_144, value_145, value_151, "String", True, True)
                                        value_153 = _Cell(value_152)
                                        value_154 = _Vector([value_153], 1)
                                        local_t2p_l120_83e9545801_154 = _Cell(value_154)
                                        value_156 = local_t2p_l120_83e9545801_154
                                        value_157 = value_156
                                        value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_141, value_142, value_143, value_157, True)
                                        value_159 = value_158
                                        return value_159
                                    value_160 = value_129()
                                    value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_160, True)
                                    value_162 = "]"
                                    value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                    value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_161, value_163, True)
                                    value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_128, value_164, True)
                                    value_166 = _Cell(value_165)
                                    value_167 = _Vector([value_166], 1)
                                    local_t2p_l121_e79894b9e9_167 = _Cell(value_167)
                                    value_169 = local_t2p_l121_e79894b9e9_167
                                    value_170 = value_169
                                    value_171 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_124, value_125, value_126, value_170, True)
                                    value_172 = value_171
                                else:
                                    pass
                            else:
                                pass
                            value_173 = local_t2p_l108_d9cd7b3475_58
                            if value_173:
                                value_174 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/[^\\w$]/", True)
                                local_t2p_l122_6062ad4e09_174 = value_174
                                value_176 = local_t2p_l122_6062ad4e09_174
                                value_177 = "test"
                                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                                value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_176, value_178, True)
                                local_t2p_l123_b768544202_179 = value_179
                                value_181 = local_t2p_l122_6062ad4e09_174
                                value_182 = local_t2p_l123_b768544202_179
                                value_183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_181, value_182, True)
                                local_t2p_l124_90f030d837_183 = value_183
                                value_185 = local_t2p_l124_90f030d837_183
                                value_186 = local_t2p_l122_6062ad4e09_174
                                value_187 = local_t2p_l123_b768544202_179
                                value_188 = local_t2p_l107_4e12ac27c8_57
                                value_189 = _Cell(value_188)
                                value_190 = _Vector([value_189], 1)
                                local_t2p_l125_dfc203f750_190 = _Cell(value_190)
                                value_192 = local_t2p_l125_dfc203f750_190
                                value_193 = value_192
                                value_194 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_185, value_186, value_187, value_193, True)
                                value_195 = value_194
                                value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_195, True)
                                if value_196:
                                    local_t2p_l108_d9cd7b3475_58 = False
                                    value_197 = local_t2p_l98_fb80d8a83a_5
                                    value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197, True)
                                    local_t2p_l126_a538c967b7_198 = value_198
                                    value_200 = local_t2p_l126_a538c967b7_198
                                    value_201 = "push"
                                    value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                                    value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_200, value_202, True)
                                    local_t2p_l127_ca7e0756c7_203 = value_203
                                    value_205 = local_t2p_l126_a538c967b7_198
                                    value_206 = local_t2p_l127_ca7e0756c7_203
                                    value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_205, value_206, True)
                                    local_t2p_l128_3a025aedb1_207 = value_207
                                    value_209 = local_t2p_l128_3a025aedb1_207
                                    value_210 = local_t2p_l126_a538c967b7_198
                                    value_211 = local_t2p_l127_ca7e0756c7_203
                                    value_212 = "["
                                    value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                                    def value_214():
                                        nonlocal local_t2p_l106_ce297db04e_47, local_t2p_l108_d9cd7b3475_58, local_t2p_l97_710aa6b62f_3
                                        value_215 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                                        local_t2p_l129_56603719a4_215 = value_215
                                        value_217 = local_t2p_l129_56603719a4_215
                                        value_218 = "stringify"
                                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                                        value_220 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_217, value_219, True)
                                        local_t2p_l130_57da4bd172_220 = value_220
                                        value_222 = local_t2p_l129_56603719a4_215
                                        value_223 = local_t2p_l130_57da4bd172_220
                                        value_224 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_222, value_223, True)
                                        local_t2p_l131_8161343142_224 = value_224
                                        value_226 = local_t2p_l131_8161343142_224
                                        value_227 = local_t2p_l129_56603719a4_215
                                        value_228 = local_t2p_l130_57da4bd172_220
                                        value_229 = local_t2p_l107_4e12ac27c8_57
                                        value_230 = _Cell(value_229)
                                        value_231 = _Vector([value_230], 1)
                                        local_t2p_l132_5f21fb8a24_231 = _Cell(value_231)
                                        value_233 = local_t2p_l132_5f21fb8a24_231
                                        value_234 = value_233
                                        value_235 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_226, value_227, value_228, value_234, True)
                                        value_236 = value_235
                                        return value_236
                                    value_237 = value_214()
                                    value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_237, True)
                                    value_239 = "]"
                                    value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                                    value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_238, value_240, True)
                                    value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_213, value_241, True)
                                    value_243 = _Cell(value_242)
                                    value_244 = _Vector([value_243], 1)
                                    local_t2p_l133_93c8fd8dd5_244 = _Cell(value_244)
                                    value_246 = local_t2p_l133_93c8fd8dd5_244
                                    value_247 = value_246
                                    value_248 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_209, value_210, value_211, value_247, True)
                                    value_249 = value_248
                                else:
                                    pass
                            else:
                                pass
                            value_250 = local_t2p_l108_d9cd7b3475_58
                            if value_250:
                                value_251 = local_t2p_l98_fb80d8a83a_5
                                value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251, True)
                                value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_252, "length", True)
                                value_254 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_253, True)
                                if value_254:
                                    value_255 = local_t2p_l98_fb80d8a83a_5
                                    value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255, True)
                                    local_t2p_l134_a802cd0be7_256 = value_256
                                    value_258 = local_t2p_l134_a802cd0be7_256
                                    value_259 = "push"
                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                    value_261 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_258, value_260, True)
                                    local_t2p_l135_096085a258_261 = value_261
                                    value_263 = local_t2p_l134_a802cd0be7_256
                                    value_264 = local_t2p_l135_096085a258_261
                                    value_265 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_263, value_264, True)
                                    local_t2p_l136_ae846fa7aa_265 = value_265
                                    value_267 = local_t2p_l136_ae846fa7aa_265
                                    value_268 = local_t2p_l134_a802cd0be7_256
                                    value_269 = local_t2p_l135_096085a258_261
                                    value_270 = "."
                                    value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                                    value_272 = _Cell(value_271)
                                    value_273 = _Vector([value_272], 1)
                                    local_t2p_l137_81d478ef98_273 = _Cell(value_273)
                                    value_275 = local_t2p_l137_81d478ef98_273
                                    value_276 = value_275
                                    value_277 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_267, value_268, value_269, value_276, True)
                                    value_278 = value_277
                                else:
                                    pass
                                value_279 = local_t2p_l98_fb80d8a83a_5
                                value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279, True)
                                local_t2p_l138_ca7e7b6362_280 = value_280
                                value_282 = local_t2p_l138_ca7e7b6362_280
                                value_283 = "push"
                                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
                                value_285 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_282, value_284, True)
                                local_t2p_l139_5521bc3a57_285 = value_285
                                value_287 = local_t2p_l138_ca7e7b6362_280
                                value_288 = local_t2p_l139_5521bc3a57_285
                                value_289 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_287, value_288, True)
                                local_t2p_l140_e536a2cffc_289 = value_289
                                value_291 = local_t2p_l140_e536a2cffc_289
                                value_292 = local_t2p_l138_ca7e7b6362_280
                                value_293 = local_t2p_l139_5521bc3a57_285
                                value_294 = local_t2p_l107_4e12ac27c8_57
                                value_295 = _Cell(value_294)
                                value_296 = _Vector([value_295], 1)
                                local_t2p_l141_870182163f_296 = _Cell(value_296)
                                value_298 = local_t2p_l141_870182163f_296
                                value_299 = value_298
                                value_300 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_291, value_292, value_293, value_299, True)
                                value_301 = value_300
                            else:
                                pass
                        value_54()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_302():
                            nonlocal local_t2p_l106_ce297db04e_47, local_t2p_l97_710aa6b62f_3
                            value_303 = local_t2p_l105_94afa48e74_44
                            value_304 = local_t2p_l106_ce297db04e_47
                            value_305 = value_304 + 1.0
                            value_306 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_303, value_305, True)
                            local_t2p_l106_ce297db04e_47 = value_306
                        value_302()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_50:
                if value_50.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l142_7614050236_306 = _Cell(value_50.value)
                    value_308 = None
                    try:
                        try:
                            def value_310():
                                nonlocal local_t2p_l106_ce297db04e_47, local_t2p_l97_710aa6b62f_3
                                value_311 = local_t2p_l105_94afa48e74_44
                                value_312 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_311, True)
                            value_310()
                        except _Thrown as value_309:
                            if value_309.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l143_6d81c35155_312 = _Cell(value_309.value)
                            else:
                                raise
                    except BaseException as value_309:
                        value_308 = value_309
                    if not isinstance(value_308, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_308):
                                pass
                        except BaseException as value_309:
                            value_308 = value_309
                    if value_308 is not None:
                        raise value_308
                    value_314 = local_t2p_l142_7614050236_306._value if not local_t2p_l142_7614050236_306._state else local_t2p_l142_7614050236_306.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_314, True)
                else:
                    raise
        except BaseException as value_50:
            value_49 = value_50
        if not isinstance(value_49, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_49):
                    value_315 = local_t2p_l105_94afa48e74_44
                    value_316 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_315, True)
            except BaseException as value_50:
                value_49 = value_50
        if value_49 is not None:
            raise value_49
        value_317 = local_t2p_l98_fb80d8a83a_5
        value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317, True)
        local_t2p_l144_afba9a0f90_318 = value_318
        value_320 = local_t2p_l144_afba9a0f90_318
        value_321 = "join"
        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
        value_323 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_320, value_322, True)
        local_t2p_l145_0cd52f4c23_323 = value_323
        value_325 = local_t2p_l144_afba9a0f90_318
        value_326 = local_t2p_l145_0cd52f4c23_323
        value_327 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_325, value_326, True)
        local_t2p_l146_e0c98ecf34_327 = value_327
        value_329 = local_t2p_l146_e0c98ecf34_327
        value_330 = local_t2p_l144_afba9a0f90_318
        value_331 = local_t2p_l145_0cd52f4c23_323
        value_332 = ""
        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_332,))
        value_334 = _Cell(value_333)
        value_335 = _Vector([value_334], 1)
        local_t2p_l147_f90dc91665_335 = _Cell(value_335)
        value_337 = local_t2p_l147_f90dc91665_335
        value_338 = value_337
        value_339 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_329, value_330, value_331, value_338, True)
        value_340 = value_339
        raise _Return(value_340)
        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_341)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0(state, local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l326_c078a6d1d4_3, local_t2p_l327_e6eb69a503_4, local_t2p_l328_670452ffce_5, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0"
    if not _by_value:
        local_t2p_l323_ed570822ba_0 = local_t2p_l323_ed570822ba_0._value if not local_t2p_l323_ed570822ba_0._state else local_t2p_l323_ed570822ba_0.get()
        local_t2p_l324_b4cf9a5979_1 = local_t2p_l324_b4cf9a5979_1._value if not local_t2p_l324_b4cf9a5979_1._state else local_t2p_l324_b4cf9a5979_1.get()
        local_t2p_l325_70cef00322_2 = local_t2p_l325_70cef00322_2._value if not local_t2p_l325_70cef00322_2._state else local_t2p_l325_70cef00322_2.get()
        local_t2p_l329_66e44cccec_6 = local_t2p_l329_66e44cccec_6._value if not local_t2p_l329_66e44cccec_6._state else local_t2p_l329_66e44cccec_6.get()
        local_t2p_l330_a7a556d2e6_7 = local_t2p_l330_a7a556d2e6_7._value if not local_t2p_l330_a7a556d2e6_7._state else local_t2p_l330_a7a556d2e6_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0, unit_12834f974dd7, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_6 as unit_12834f974dd7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0 = True
    try:
        value_9 = local_t2p_l330_a7a556d2e6_7
        local_t2p_l331_04a0b96ad3_9 = value_9
        value_11 = local_t2p_l331_04a0b96ad3_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = _Vector([], 0)
            local_t2p_l332_2e8e5cea2c_15 = _Cell(value_15)
            value_17 = local_t2p_l332_2e8e5cea2c_15
            value_18 = value_17
            value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_18, True)
            value_14 = value_19
        else:
            value_20 = local_t2p_l331_04a0b96ad3_9
            value_14 = value_20
        value_21 = value_14
        local_t2p_l333_c4a0bbdee7_21 = value_21
        value_23 = local_t2p_l329_66e44cccec_6
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "issues", True)
        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_24, True)
        local_t2p_l334_b526001ead_25 = value_25
        value_27 = local_t2p_l334_b526001ead_25
        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_27, 0.0, True)
        local_t2p_l335_a902c26e78_28 = value_28
        value_30 = None
        try:
            try:
                while True:
                    value_32 = local_t2p_l335_a902c26e78_28
                    value_33 = value_32 >= 0.0
                    value_34 = value_33
                    if not value_34:
                        break
                    try:
                        def value_35():
                            nonlocal local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7, local_t2p_l335_a902c26e78_28
                            value_36 = local_t2p_l334_b526001ead_25
                            value_37 = local_t2p_l335_a902c26e78_28
                            value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_36, value_37, True)
                            local_t2p_l336_38fbb941ca_38 = value_38
                            local_t2p_l337_e2a8cb9c5b_39 = True
                            value_41 = local_t2p_l337_e2a8cb9c5b_39
                            if value_41:
                                value_42 = local_t2p_l336_38fbb941ca_38
                                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "code", True)
                                value_44 = "invalid_union"
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_43, value_45, True)
                                value_47 = value_46
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                                local_t2p_l338_73e917c1d2_48 = value_48
                                value_50 = local_t2p_l338_73e917c1d2_48
                                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
                                if value_51:
                                    value_53 = local_t2p_l336_38fbb941ca_38
                                    value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "errors", True)
                                    value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "length", True)
                                    value_52 = value_55
                                else:
                                    value_56 = local_t2p_l338_73e917c1d2_48
                                    value_52 = value_56
                                value_57 = value_52
                                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
                                if value_58:
                                    local_t2p_l337_e2a8cb9c5b_39 = False
                                    value_59 = local_t2p_l336_38fbb941ca_38
                                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "errors", True)
                                    local_t2p_l339_697156627f_60 = value_60
                                    value_62 = local_t2p_l339_697156627f_60
                                    value_63 = "map"
                                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                    value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
                                    local_t2p_l340_8671252379_65 = value_65
                                    value_67 = local_t2p_l339_697156627f_60
                                    value_68 = local_t2p_l340_8671252379_65
                                    value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
                                    local_t2p_l341_e05c5baa67_69 = value_69
                                    value_71 = local_t2p_l341_e05c5baa67_69
                                    value_72 = local_t2p_l339_697156627f_60
                                    value_73 = local_t2p_l340_8671252379_65
                                    value_74 = local_t2p_l325_70cef00322_2
                                    value_75 = _Cell(value_74)
                                    value_76 = local_t2p_l333_c4a0bbdee7_21
                                    value_77 = _Cell(value_76)
                                    value_78 = local_t2p_l336_38fbb941ca_38
                                    value_79 = _Cell(value_78)
                                    def value_80(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_81 = capture0._value if not capture0._state else capture0.get()
                                            value_82 = _Cell(value_81)
                                            value_83 = capture1._value if not capture1._state else capture1.get()
                                            value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                                            value_85 = _Cell(value_84)
                                            value_86 = capture2._value if not capture2._state else capture2.get()
                                            value_87 = _storage._copy_e18b50ad06c684(value_86, True)
                                            value_88 = _Cell(value_87)
                                            return value_80(value_82, value_85, value_88)
                                        return _Function(unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da, invoke, clone, state._function_code(unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da), (state, capture0, capture1, capture2,))
                                    value_89 = value_80(value_75, value_77, value_79)
                                    value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issues) => processError({ issues }, [...path, ...issue.path])", False, True, value_89, True)
                                    value_91 = _Cell(value_90)
                                    value_92 = _Vector([value_91], 1)
                                    local_t2p_l342_b343c6b969_92 = _Cell(value_92)
                                    value_94 = local_t2p_l342_b343c6b969_92
                                    value_95 = value_94
                                    value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_95, True)
                                    value_97 = value_96
                                else:
                                    pass
                            else:
                                pass
                            value_98 = local_t2p_l337_e2a8cb9c5b_39
                            if value_98:
                                value_99 = local_t2p_l336_38fbb941ca_38
                                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "code", True)
                                value_101 = "invalid_key"
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_100, value_102, True)
                                value_104 = value_103
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_104,))
                                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
                                if value_106:
                                    local_t2p_l337_e2a8cb9c5b_39 = False
                                    value_107 = local_t2p_l325_70cef00322_2
                                    value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    local_t2p_l343_a5205c3b57_110 = value_110
                                    value_112 = local_t2p_l343_a5205c3b57_110
                                    value_113 = local_t2p_l336_38fbb941ca_38
                                    value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_113, "issues", True)
                                    value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, "issues", value_114, True)
                                    value_116 = local_t2p_l343_a5205c3b57_110
                                    value_117 = value_116
                                    value_118 = _Cell(value_117)
                                    value_119 = _Vector([], 0)
                                    local_t2p_l344_14dfc5db96_119 = _Cell(value_119)
                                    value_121 = local_t2p_l344_14dfc5db96_119
                                    value_122 = local_t2p_l333_c4a0bbdee7_21
                                    value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_121, value_122, True)
                                    value_124 = local_t2p_l344_14dfc5db96_119
                                    value_125 = local_t2p_l336_38fbb941ca_38
                                    value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_125, "path", True)
                                    value_127 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_124, value_126, True)
                                    value_128 = local_t2p_l344_14dfc5db96_119
                                    value_129 = value_128
                                    value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_129, True)
                                    value_131 = _Cell(value_130)
                                    value_132 = _Vector([value_118, value_131], 2)
                                    local_t2p_l345_3f7dd99a61_132 = _Cell(value_132)
                                    value_134 = local_t2p_l345_3f7dd99a61_132
                                    value_135 = value_134
                                    value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_108, value_109, value_135, "processError", True, True)
                                else:
                                    pass
                            else:
                                pass
                            value_137 = local_t2p_l337_e2a8cb9c5b_39
                            if value_137:
                                value_138 = local_t2p_l336_38fbb941ca_38
                                value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "code", True)
                                value_140 = "invalid_element"
                                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                                value_142 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_139, value_141, True)
                                value_143 = value_142
                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
                                value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_144, True)
                                if value_145:
                                    local_t2p_l337_e2a8cb9c5b_39 = False
                                    value_146 = local_t2p_l325_70cef00322_2
                                    value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
                                    value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    local_t2p_l346_6915abd1f2_149 = value_149
                                    value_151 = local_t2p_l346_6915abd1f2_149
                                    value_152 = local_t2p_l336_38fbb941ca_38
                                    value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "issues", True)
                                    value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "issues", value_153, True)
                                    value_155 = local_t2p_l346_6915abd1f2_149
                                    value_156 = value_155
                                    value_157 = _Cell(value_156)
                                    value_158 = _Vector([], 0)
                                    local_t2p_l347_8684e3be51_158 = _Cell(value_158)
                                    value_160 = local_t2p_l347_8684e3be51_158
                                    value_161 = local_t2p_l333_c4a0bbdee7_21
                                    value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_160, value_161, True)
                                    value_163 = local_t2p_l347_8684e3be51_158
                                    value_164 = local_t2p_l336_38fbb941ca_38
                                    value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_164, "path", True)
                                    value_166 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_163, value_165, True)
                                    value_167 = local_t2p_l347_8684e3be51_158
                                    value_168 = value_167
                                    value_169 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_168, True)
                                    value_170 = _Cell(value_169)
                                    value_171 = _Vector([value_157, value_170], 2)
                                    local_t2p_l348_5ae7dcd2e8_171 = _Cell(value_171)
                                    value_173 = local_t2p_l348_5ae7dcd2e8_171
                                    value_174 = value_173
                                    value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_147, value_148, value_174, "processError", True, True)
                                else:
                                    pass
                            else:
                                pass
                            value_176 = local_t2p_l337_e2a8cb9c5b_39
                            if value_176:
                                value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fullpath", False, True)
                                local_t2p_l349_5e2d6d5316_177 = value_177
                                value_179 = local_t2p_l349_5e2d6d5316_177
                                value_180 = _Vector([], 0)
                                local_t2p_l350_8dda48208b_180 = _Cell(value_180)
                                value_182 = local_t2p_l350_8dda48208b_180
                                value_183 = local_t2p_l333_c4a0bbdee7_21
                                value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_182, value_183, True)
                                value_185 = local_t2p_l350_8dda48208b_180
                                value_186 = local_t2p_l336_38fbb941ca_38
                                value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_186, "path", True)
                                value_188 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_185, value_187, True)
                                value_189 = local_t2p_l350_8dda48208b_180
                                value_190 = value_189
                                value_191 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_190, True)
                                value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_179, value_191, True)
                                value_193 = local_t2p_l349_5e2d6d5316_177
                                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193, True)
                                value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_194, "length", True)
                                value_196 = 0.0
                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_196,))
                                value_198 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_195, value_197, True)
                                value_199 = value_198
                                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_199,))
                                value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_200, True)
                                if value_201:
                                    value_202 = local_t2p_l324_b4cf9a5979_1
                                    value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202, True)
                                    value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_203, "_errors", True)
                                    local_t2p_l351_b2d5fd1391_204 = value_204
                                    value_206 = local_t2p_l351_b2d5fd1391_204
                                    value_207 = "push"
                                    value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                    value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_206, value_208, True)
                                    local_t2p_l352_a99d0414e6_209 = value_209
                                    value_211 = local_t2p_l351_b2d5fd1391_204
                                    value_212 = local_t2p_l352_a99d0414e6_209
                                    value_213 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_211, value_212, True)
                                    local_t2p_l353_e7ab0aad91_213 = value_213
                                    value_215 = local_t2p_l353_e7ab0aad91_213
                                    value_216 = local_t2p_l351_b2d5fd1391_204
                                    value_217 = local_t2p_l352_a99d0414e6_209
                                    value_218 = local_t2p_l323_ed570822ba_0
                                    value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    def value_220():
                                        nonlocal local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7, local_t2p_l335_a902c26e78_28, local_t2p_l337_e2a8cb9c5b_39
                                        value_221 = local_t2p_l336_38fbb941ca_38
                                        value_222 = _Cell(value_221)
                                        value_223 = _Vector([value_222], 1)
                                        local_t2p_l354_3cc7795cc5_223 = _Cell(value_223)
                                        value_225 = local_t2p_l354_3cc7795cc5_223
                                        value_226 = value_225
                                        return value_226
                                    value_227 = value_220()
                                    value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_218, value_219, value_227, "mapper", True, True)
                                    value_229 = _Cell(value_228)
                                    value_230 = _Vector([value_229], 1)
                                    local_t2p_l355_f589554cb5_230 = _Cell(value_230)
                                    value_232 = local_t2p_l355_f589554cb5_230
                                    value_233 = value_232
                                    value_234 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_215, value_216, value_217, value_233, True)
                                    value_235 = value_234
                                else:
                                    value_236 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "curr", True, True)
                                    local_t2p_l356_bd67c8ae33_236 = value_236
                                    value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
                                    local_t2p_l357_942e417ea2_238 = value_238
                                    value_240 = local_t2p_l356_bd67c8ae33_236
                                    value_241 = local_t2p_l324_b4cf9a5979_1
                                    value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241, True)
                                    value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_240, value_242, True)
                                    value_244 = local_t2p_l357_942e417ea2_238
                                    value_245 = 0.0
                                    value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_245,))
                                    value_247 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_244, value_246, True)
                                    while True:
                                        value_248 = local_t2p_l357_942e417ea2_238
                                        value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248, True)
                                        value_250 = local_t2p_l349_5e2d6d5316_177
                                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250, True)
                                        value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_251, "length", True)
                                        value_253 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_249, value_252, "Lt", True)
                                        value_254 = value_253
                                        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_254,))
                                        value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_255, True)
                                        value_257 = value_256
                                        if not value_257:
                                            break
                                        try:
                                            def value_258():
                                                nonlocal local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7, local_t2p_l335_a902c26e78_28, local_t2p_l337_e2a8cb9c5b_39
                                                value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "el", False, True)
                                                local_t2p_l358_0a0b7adb78_259 = value_259
                                                value_261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "terminal", False, True)
                                                local_t2p_l359_4d42653e51_261 = value_261
                                                value_263 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "node", False, True)
                                                local_t2p_l360_0fb3d2e78f_263 = value_263
                                                value_265 = local_t2p_l358_0a0b7adb78_259
                                                value_266 = local_t2p_l349_5e2d6d5316_177
                                                value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266, True)
                                                value_268 = local_t2p_l357_942e417ea2_238
                                                value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268, True)
                                                value_270 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_267, value_269, True)
                                                value_271 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_265, value_270, True)
                                                value_272 = local_t2p_l359_4d42653e51_261
                                                value_273 = local_t2p_l357_942e417ea2_238
                                                value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273, True)
                                                value_275 = local_t2p_l349_5e2d6d5316_177
                                                value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275, True)
                                                value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_276, "length", True)
                                                value_278 = 1.0
                                                value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_278,))
                                                value_280 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_277, value_279, True)
                                                value_281 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_274, value_280, True)
                                                value_282 = value_281
                                                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_282,))
                                                value_284 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_272, value_283, True)
                                                value_285 = local_t2p_l358_0a0b7adb78_259
                                                value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285, True)
                                                value_287 = "_errors"
                                                value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                                                value_289 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_286, value_288, True)
                                                value_290 = value_289
                                                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_290,))
                                                value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_291, True)
                                                if value_292:
                                                    value_293 = local_t2p_l359_4d42653e51_261
                                                    value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_293, True)
                                                    value_295 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_294, True)
                                                    if value_295:
                                                        value_296 = local_t2p_l356_bd67c8ae33_236
                                                        value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_296, True)
                                                        value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_297, "_errors", True)
                                                        local_t2p_l361_5f6d7b4964_298 = value_298
                                                        value_300 = local_t2p_l361_5f6d7b4964_298
                                                        value_301 = "push"
                                                        value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_301,))
                                                        value_303 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_300, value_302, True)
                                                        local_t2p_l362_879b73cb89_303 = value_303
                                                        value_305 = local_t2p_l361_5f6d7b4964_298
                                                        value_306 = local_t2p_l362_879b73cb89_303
                                                        value_307 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_305, value_306, True)
                                                        local_t2p_l363_609a962c3d_307 = value_307
                                                        value_309 = local_t2p_l363_609a962c3d_307
                                                        value_310 = local_t2p_l361_5f6d7b4964_298
                                                        value_311 = local_t2p_l362_879b73cb89_303
                                                        value_312 = local_t2p_l323_ed570822ba_0
                                                        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        value_314 = local_t2p_l336_38fbb941ca_38
                                                        value_315 = _Cell(value_314)
                                                        value_316 = _Vector([value_315], 1)
                                                        local_t2p_l364_986e6144f4_316 = _Cell(value_316)
                                                        value_318 = local_t2p_l364_986e6144f4_316
                                                        value_319 = value_318
                                                        value_320 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_312, value_313, value_319, "mapper", True, True)
                                                        value_321 = _Cell(value_320)
                                                        value_322 = _Vector([value_321], 1)
                                                        local_t2p_l365_dc11485d25_322 = _Cell(value_322)
                                                        value_324 = local_t2p_l365_dc11485d25_322
                                                        value_325 = value_324
                                                        value_326 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_309, value_310, value_311, value_325, True)
                                                        value_327 = value_326
                                                    else:
                                                        pass
                                                    value_328 = local_t2p_l357_942e417ea2_238
                                                    value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_328, "i", True)
                                                    value_330 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_329, True)
                                                    local_t2p_l366_a68c10f84e_330 = value_330
                                                    value_332 = local_t2p_l366_a68c10f84e_330
                                                    value_333 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_332, 1.0, True)
                                                    local_t2p_l367_14d9630820_333 = value_333
                                                    value_335 = local_t2p_l357_942e417ea2_238
                                                    value_336 = local_t2p_l367_14d9630820_333
                                                    value_337 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_335, value_336, True)
                                                    value_338 = local_t2p_l366_a68c10f84e_330
                                                    value_339 = value_338
                                                    raise _Continue()
                                                else:
                                                    pass
                                                value_340 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                                value_341 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_340, "prototype", True)
                                                value_342 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_341, "hasOwnProperty", True)
                                                local_t2p_l368_362cc58a57_342 = value_342
                                                value_344 = local_t2p_l368_362cc58a57_342
                                                value_345 = "call"
                                                value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                                                value_347 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_344, value_346, True)
                                                local_t2p_l369_94f30f14f9_347 = value_347
                                                value_349 = local_t2p_l368_362cc58a57_342
                                                value_350 = local_t2p_l369_94f30f14f9_347
                                                value_351 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_349, value_350, True)
                                                local_t2p_l370_2b87c65c33_351 = value_351
                                                value_353 = local_t2p_l370_2b87c65c33_351
                                                value_354 = local_t2p_l368_362cc58a57_342
                                                value_355 = local_t2p_l369_94f30f14f9_347
                                                value_356 = local_t2p_l356_bd67c8ae33_236
                                                value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356, True)
                                                value_358 = _Cell(value_357)
                                                value_359 = local_t2p_l358_0a0b7adb78_259
                                                value_360 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_359, True)
                                                value_361 = _Cell(value_360)
                                                value_362 = _Vector([value_358, value_361], 2)
                                                local_t2p_l371_6ecd3c440e_362 = _Cell(value_362)
                                                value_364 = local_t2p_l371_6ecd3c440e_362
                                                value_365 = value_364
                                                value_366 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_353, value_354, value_355, value_365, True)
                                                value_367 = value_366
                                                value_368 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_367, True)
                                                value_369 = not (value_368)
                                                value_370 = value_369
                                                value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_370,))
                                                value_372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_371, True)
                                                if value_372:
                                                    value_373 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                                    local_t2p_l372_e9c71ca793_373 = value_373
                                                    value_375 = local_t2p_l372_e9c71ca793_373
                                                    value_376 = "defineProperty"
                                                    value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_376,))
                                                    value_378 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_375, value_377, True)
                                                    local_t2p_l373_fd1ef3ff75_378 = value_378
                                                    value_380 = local_t2p_l372_e9c71ca793_373
                                                    value_381 = local_t2p_l373_fd1ef3ff75_378
                                                    value_382 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_380, value_381, True)
                                                    local_t2p_l374_9ec5c4477e_382 = value_382
                                                    value_384 = local_t2p_l374_9ec5c4477e_382
                                                    value_385 = local_t2p_l372_e9c71ca793_373
                                                    value_386 = local_t2p_l373_fd1ef3ff75_378
                                                    value_387 = local_t2p_l356_bd67c8ae33_236
                                                    value_388 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_387, True)
                                                    value_389 = _Cell(value_388)
                                                    value_390 = local_t2p_l358_0a0b7adb78_259
                                                    value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390, True)
                                                    value_392 = _Cell(value_391)
                                                    value_393 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    local_t2p_l375_d66d67585e_393 = value_393
                                                    value_395 = local_t2p_l375_d66d67585e_393
                                                    value_396 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    local_t2p_l376_fb16f85676_396 = value_396
                                                    value_398 = local_t2p_l376_fb16f85676_396
                                                    def value_399():
                                                        nonlocal local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7, local_t2p_l335_a902c26e78_28, local_t2p_l337_e2a8cb9c5b_39
                                                        value_400 = _Vector([], 0)
                                                        local_t2p_l377_3c3776ac74_400 = _Cell(value_400)
                                                        value_402 = local_t2p_l377_3c3776ac74_400
                                                        value_403 = value_402
                                                        return value_403
                                                    value_404 = value_399()
                                                    value_405 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_404, True)
                                                    value_406 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_398, "_errors", value_405, True)
                                                    value_407 = local_t2p_l376_fb16f85676_396
                                                    value_408 = value_407
                                                    value_409 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_395, "value", value_408, True)
                                                    value_410 = local_t2p_l375_d66d67585e_393
                                                    value_411 = True
                                                    value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_411,))
                                                    value_413 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_410, "enumerable", value_412, True)
                                                    value_414 = local_t2p_l375_d66d67585e_393
                                                    value_415 = True
                                                    value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_415,))
                                                    value_417 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_414, "writable", value_416, True)
                                                    value_418 = local_t2p_l375_d66d67585e_393
                                                    value_419 = True
                                                    value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_419,))
                                                    value_421 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_418, "configurable", value_420, True)
                                                    value_422 = local_t2p_l375_d66d67585e_393
                                                    value_423 = value_422
                                                    value_424 = _Cell(value_423)
                                                    value_425 = _Vector([value_389, value_392, value_424], 3)
                                                    local_t2p_l378_4cbf8bf8ea_425 = _Cell(value_425)
                                                    value_427 = local_t2p_l378_4cbf8bf8ea_425
                                                    value_428 = value_427
                                                    value_429 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_384, value_385, value_386, value_428, True)
                                                    value_430 = value_429
                                                else:
                                                    pass
                                                value_431 = local_t2p_l360_0fb3d2e78f_263
                                                value_432 = local_t2p_l356_bd67c8ae33_236
                                                value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_432, True)
                                                value_434 = local_t2p_l358_0a0b7adb78_259
                                                value_435 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_434, True)
                                                value_436 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_433, value_435, True)
                                                value_437 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_431, value_436, True)
                                                value_438 = local_t2p_l359_4d42653e51_261
                                                value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438, True)
                                                value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_439, True)
                                                if value_440:
                                                    value_441 = local_t2p_l360_0fb3d2e78f_263
                                                    value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441, True)
                                                    value_443 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_442, "_errors", True)
                                                    local_t2p_l379_bc5cb47596_443 = value_443
                                                    value_445 = local_t2p_l379_bc5cb47596_443
                                                    value_446 = "push"
                                                    value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_446,))
                                                    value_448 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_445, value_447, True)
                                                    local_t2p_l380_2a14d53fa9_448 = value_448
                                                    value_450 = local_t2p_l379_bc5cb47596_443
                                                    value_451 = local_t2p_l380_2a14d53fa9_448
                                                    value_452 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_450, value_451, True)
                                                    local_t2p_l381_1f63369ed3_452 = value_452
                                                    value_454 = local_t2p_l381_1f63369ed3_452
                                                    value_455 = local_t2p_l379_bc5cb47596_443
                                                    value_456 = local_t2p_l380_2a14d53fa9_448
                                                    value_457 = local_t2p_l323_ed570822ba_0
                                                    value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    value_459 = local_t2p_l336_38fbb941ca_38
                                                    value_460 = _Cell(value_459)
                                                    value_461 = _Vector([value_460], 1)
                                                    local_t2p_l382_eec980ca0d_461 = _Cell(value_461)
                                                    value_463 = local_t2p_l382_eec980ca0d_461
                                                    value_464 = value_463
                                                    value_465 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_457, value_458, value_464, "mapper", True, True)
                                                    value_466 = _Cell(value_465)
                                                    value_467 = _Vector([value_466], 1)
                                                    local_t2p_l383_c3ad26a57c_467 = _Cell(value_467)
                                                    value_469 = local_t2p_l383_c3ad26a57c_467
                                                    value_470 = value_469
                                                    value_471 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_454, value_455, value_456, value_470, True)
                                                    value_472 = value_471
                                                else:
                                                    pass
                                                value_473 = local_t2p_l360_0fb3d2e78f_263
                                                value_474 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_473, True)
                                                local_t2p_l384_0b8bfe78f7_474 = value_474
                                                value_476 = local_t2p_l356_bd67c8ae33_236
                                                value_477 = local_t2p_l384_0b8bfe78f7_474
                                                value_478 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_476, value_477, True)
                                                value_479 = local_t2p_l384_0b8bfe78f7_474
                                                value_480 = value_479
                                                value_481 = value_480
                                                value_482 = local_t2p_l357_942e417ea2_238
                                                value_483 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_482, "i", True)
                                                value_484 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_483, True)
                                                local_t2p_l385_56d5c46ce1_484 = value_484
                                                value_486 = local_t2p_l385_56d5c46ce1_484
                                                value_487 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_486, 1.0, True)
                                                local_t2p_l386_24bcf44e94_487 = value_487
                                                value_489 = local_t2p_l357_942e417ea2_238
                                                value_490 = local_t2p_l386_24bcf44e94_487
                                                value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_489, value_490, True)
                                                value_492 = local_t2p_l385_56d5c46ce1_484
                                                value_493 = value_492
                                            value_258()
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
                            else:
                                pass
                        value_35()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_494():
                            nonlocal local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7, local_t2p_l335_a902c26e78_28
                            value_495 = local_t2p_l334_b526001ead_25
                            value_496 = local_t2p_l335_a902c26e78_28
                            value_497 = value_496 + 1.0
                            value_498 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_495, value_497, True)
                            local_t2p_l335_a902c26e78_28 = value_498
                        value_494()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_31:
                if value_31.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l387_4172b1a838_498 = _Cell(value_31.value)
                    value_500 = None
                    try:
                        try:
                            def value_502():
                                nonlocal local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7, local_t2p_l335_a902c26e78_28
                                value_503 = local_t2p_l334_b526001ead_25
                                value_504 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_503, True)
                            value_502()
                        except _Thrown as value_501:
                            if value_501.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l388_6f31287587_504 = _Cell(value_501.value)
                            else:
                                raise
                    except BaseException as value_501:
                        value_500 = value_501
                    if not isinstance(value_500, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_500):
                                pass
                        except BaseException as value_501:
                            value_500 = value_501
                    if value_500 is not None:
                        raise value_500
                    value_506 = local_t2p_l387_4172b1a838_498._value if not local_t2p_l387_4172b1a838_498._state else local_t2p_l387_4172b1a838_498.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_506, True)
                else:
                    raise
        except BaseException as value_31:
            value_30 = value_31
        if not isinstance(value_30, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_30):
                    value_507 = local_t2p_l334_b526001ead_25
                    value_508 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_507, True)
            except BaseException as value_31:
                value_30 = value_31
        if value_30 is not None:
            raise value_30
        value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_509)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4(state, local_t2p_l400_502dc902b0_0, local_t2p_l401_708029a851_1, local_t2p_l402_f15f260e94_2, local_t2p_l403_6b35d8057f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4"
    if not _by_value:
        local_t2p_l400_502dc902b0_0 = local_t2p_l400_502dc902b0_0._value if not local_t2p_l400_502dc902b0_0._state else local_t2p_l400_502dc902b0_0.get()
        local_t2p_l401_708029a851_1 = local_t2p_l401_708029a851_1._value if not local_t2p_l401_708029a851_1._state else local_t2p_l401_708029a851_1.get()
        local_t2p_l403_6b35d8057f_3 = local_t2p_l403_6b35d8057f_3._value if not local_t2p_l403_6b35d8057f_3._state else local_t2p_l403_6b35d8057f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4, unit_51fda80c043a, unit_c646e13438bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_2 as unit_c646e13438bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4 = True
    try:
        value_5 = local_t2p_l403_6b35d8057f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l400_502dc902b0_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l401_708029a851_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l403_6b35d8057f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c646e13438bd.fn____npm_cache_packages_e149b34141797f1bdf_07304b708b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69"
    if not _by_value:
        local_t2p_l508_c00033ee7a_3 = local_t2p_l508_c00033ee7a_3._value if not local_t2p_l508_c00033ee7a_3._state else local_t2p_l508_c00033ee7a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69 = True
    try:
        value_5 = local_t2p_l508_c00033ee7a_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "object"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = local_t2p_l508_c00033ee7a_3
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "key", True)
            value_15 = value_17
        else:
            value_18 = local_t2p_l508_c00033ee7a_3
            value_15 = value_18
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_575352279b = False
def fn____npm_cache_packages_e149b34141797f1bdf_575352279b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_575352279b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_575352279b, unit_6748c8aed5c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_575352279b:
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_575352279b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6d1b329ded
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335 = False
def fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335(state, local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335"
    if not _by_value:
        local_t2p_l534_4bfc2a95c8_0 = local_t2p_l534_4bfc2a95c8_0._value if not local_t2p_l534_4bfc2a95c8_0._state else local_t2p_l534_4bfc2a95c8_0.get()
        local_t2p_l535_ce7ac7303c_1 = local_t2p_l535_ce7ac7303c_1._value if not local_t2p_l535_ce7ac7303c_1._state else local_t2p_l535_ce7ac7303c_1.get()
        local_t2p_l537_b6bbef3564_3 = local_t2p_l537_b6bbef3564_3._value if not local_t2p_l537_b6bbef3564_3._state else local_t2p_l537_b6bbef3564_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335, unit_12834f974dd7, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_6 as unit_12834f974dd7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335 = True
    try:
        value_5 = local_t2p_l535_ce7ac7303c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l537_b6bbef3564_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l534_4bfc2a95c8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l537_b6bbef3564_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l537_b6bbef3564_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_63b1b852fa(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450(state, local_t2p_l538_5b7157ca52_0, local_t2p_l539_8d81df9e6d_1, local_t2p_l540_bee0969299_2, local_t2p_l541_21c83f85b0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450"
    if not _by_value:
        local_t2p_l538_5b7157ca52_0 = local_t2p_l538_5b7157ca52_0._value if not local_t2p_l538_5b7157ca52_0._state else local_t2p_l538_5b7157ca52_0.get()
        local_t2p_l539_8d81df9e6d_1 = local_t2p_l539_8d81df9e6d_1._value if not local_t2p_l539_8d81df9e6d_1._state else local_t2p_l539_8d81df9e6d_1.get()
        local_t2p_l541_21c83f85b0_3 = local_t2p_l541_21c83f85b0_3._value if not local_t2p_l541_21c83f85b0_3._state else local_t2p_l541_21c83f85b0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450, unit_3ba0cc875d5f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450 = True
    try:
        value_5 = local_t2p_l539_8d81df9e6d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l541_21c83f85b0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l538_5b7157ca52_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l541_21c83f85b0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l541_21c83f85b0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_073be4117d(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8f125cf450), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:6505", "treeifyError", 1.0, "function treeifyError(error, mapper = (issue) => issue.message) {\n    const result = { errors: [] };\n    const processError = (error, path = []) => {\n        var _a;\n        for (const issue of error.issues) {\n            if (issue.code === \"invalid_union\" && issue.errors.length) {\n                // regular union error\n                issue.errors.map((issues) => processError({ issues }, [...path, ...issue.path]));\n            }\n            else if (issue.code === \"invalid_key\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else if (issue.code === \"invalid_element\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else {\n                const fullpath = [...path, ...issue.path];\n                if (fullpath.length === 0) {\n                    result.errors.push(mapper(issue));\n                    continue;\n                }\n                let curr = result;\n                let i = 0;\n                while (i < fullpath.length) {\n                    const el = fullpath[i];\n                    const terminal = i === fullpath.length - 1;\n                    if (typeof el === \"string\") {\n                        curr.properties ?? (curr.properties = {});\n                        // el may collide with an inherited property name (\"__proto__\",\n                        // \"constructor\", ...); ??= reads the prototype so the node is never\n                        // created and curr.errors.push throws. Guard with hasOwnProperty and\n                        // create the node with defineProperty so \"__proto__\" becomes a real\n                        // own key rather than invoking the prototype setter.\n                        if (!Object.prototype.hasOwnProperty.call(curr.properties, el)) {\n                            Object.defineProperty(curr.properties, el, {\n                                value: { errors: [] },\n                                enumerable: true,\n                                writable: true,\n                                configurable: true,\n                            });\n                        }\n                        curr = curr.properties[el];\n                    }\n                    else {\n                        curr.items ?? (curr.items = []);\n                        (_a = curr.items)[el] ?? (_a[el] = { errors: [] });\n                        curr = curr.items[el];\n                    }\n                    if (terminal) {\n                        curr.errors.push(mapper(issue));\n                    }\n                    i++;\n                }\n            }\n        }\n    };\n    processError(error);\n    return result;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
