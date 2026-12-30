# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8"
    if not _by_value:
        local_t2p_l77_93acd82ba8_3 = local_t2p_l77_93acd82ba8_3._value if not local_t2p_l77_93acd82ba8_3._state else local_t2p_l77_93acd82ba8_3.get()
        local_t2p_l78_74f2c69a00_4 = local_t2p_l78_74f2c69a00_4._value if not local_t2p_l78_74f2c69a00_4._state else local_t2p_l78_74f2c69a00_4.get()
        local_t2p_l79_e582939d8a_5 = local_t2p_l79_e582939d8a_5._value if not local_t2p_l79_e582939d8a_5._state else local_t2p_l79_e582939d8a_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8, unit_232313f05355, unit_32323df03657, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b4498f1e517c, unit_c5fed1039dd5, unit_c6a7479416f5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8 = True
    try:
        value_7 = local_t2p_l79_e582939d8a_5
        local_t2p_l80_57d75c6e32_7 = value_7
        value_9 = local_t2p_l80_57d75c6e32_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l81_ac80d6242e_13 = value_13
            value_15 = local_t2p_l81_ac80d6242e_13
            value_16 = _Vector([], 0)
            local_t2p_l82_620cd159b2_16 = _Cell(value_16)
            value_18 = local_t2p_l82_620cd159b2_16
            value_19 = value_18
            value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_19, True)
            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "path", value_20, True)
            value_22 = local_t2p_l81_ac80d6242e_13
            value_23 = _Vector([], 0)
            local_t2p_l83_8862fa430a_23 = _Cell(value_23)
            value_25 = local_t2p_l83_8862fa430a_23
            value_26 = value_25
            value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_26, True)
            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "schemaPath", value_27, True)
            value_29 = local_t2p_l81_ac80d6242e_13
            value_30 = value_29
            value_12 = value_30
        else:
            value_31 = local_t2p_l80_57d75c6e32_7
            value_12 = value_31
        value_32 = value_12
        local_t2p_l84_b80febd6a6_32 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l85_d19e62c43f_34 = value_34
        value_36 = local_t2p_l85_d19e62c43f_34
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_37, True)
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l86_e42fdd540d_39 = value_39
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l87_b8501ed3b0_41 = value_41
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l88_53a4f681e3_43 = value_43
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "overrideSchema", False, True)
        local_t2p_l89_8ab40717a2_45 = value_45
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "meta", False, True)
        local_t2p_l90_7eadb0def4_47 = value_47
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_result", False, True)
        local_t2p_l91_73f9084c56_49 = value_49
        value_51 = local_t2p_l86_e42fdd540d_39
        value_52 = local_t2p_l77_93acd82ba8_3
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "_zod", True)
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "def", True)
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_54, True)
        value_56 = local_t2p_l87_b8501ed3b0_41
        value_57 = local_t2p_l78_74f2c69a00_4
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "seen", True)
        local_t2p_l92_887e886a3b_58 = value_58
        value_60 = local_t2p_l92_887e886a3b_58
        value_61 = "get"
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_60, value_62, True)
        local_t2p_l93_bae8f70828_63 = value_63
        value_65 = local_t2p_l92_887e886a3b_58
        value_66 = local_t2p_l93_bae8f70828_63
        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_65, value_66, True)
        local_t2p_l94_457d2acd90_67 = value_67
        value_69 = local_t2p_l94_457d2acd90_67
        value_70 = local_t2p_l92_887e886a3b_58
        value_71 = local_t2p_l93_bae8f70828_63
        value_72 = local_t2p_l77_93acd82ba8_3
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_73], 1)
        local_t2p_l95_83189293b8_74 = _Cell(value_74)
        value_76 = local_t2p_l95_83189293b8_74
        value_77 = value_76
        value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_69, value_70, value_71, value_77, True)
        value_79 = value_78
        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_79, True)
        value_81 = local_t2p_l87_b8501ed3b0_41
        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
        if value_83:
            value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isCycle", False, True)
            local_t2p_l96_15cb31a92e_84 = value_84
            value_86 = local_t2p_l87_b8501ed3b0_41
            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
            local_t2p_l97_710aa6b62f_87 = value_87
            value_89 = "count"
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
            local_t2p_l98_fb80d8a83a_90 = value_90
            value_92 = local_t2p_l97_710aa6b62f_87
            value_93 = local_t2p_l98_fb80d8a83a_90
            value_94 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_92, value_93, True)
            value_95 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_94, True)
            local_t2p_l99_92f082e013_95 = value_95
            value_97 = local_t2p_l99_92f082e013_95
            value_98 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_97, 1.0, True)
            local_t2p_l100_b145b592de_98 = value_98
            value_100 = local_t2p_l97_710aa6b62f_87
            value_101 = local_t2p_l98_fb80d8a83a_90
            value_102 = local_t2p_l100_b145b592de_98
            value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_100, value_101, value_102, True, True)
            value_104 = local_t2p_l99_92f082e013_95
            value_105 = value_104
            value_106 = local_t2p_l96_15cb31a92e_84
            value_107 = local_t2p_l84_b80febd6a6_32
            value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, "schemaPath", True)
            local_t2p_l101_11840e347f_108 = value_108
            value_110 = local_t2p_l101_11840e347f_108
            value_111 = "includes"
            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
            value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_110, value_112, True)
            local_t2p_l102_cfdbf1cea5_113 = value_113
            value_115 = local_t2p_l101_11840e347f_108
            value_116 = local_t2p_l102_cfdbf1cea5_113
            value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_115, value_116, True)
            local_t2p_l103_c6600a5705_117 = value_117
            value_119 = local_t2p_l103_c6600a5705_117
            value_120 = local_t2p_l101_11840e347f_108
            value_121 = local_t2p_l102_cfdbf1cea5_113
            value_122 = local_t2p_l77_93acd82ba8_3
            value_123 = _Cell(value_122)
            value_124 = _Vector([value_123], 1)
            local_t2p_l104_7e36effbcb_124 = _Cell(value_124)
            value_126 = local_t2p_l104_7e36effbcb_124
            value_127 = value_126
            value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_119, value_120, value_121, value_127, True)
            value_129 = value_128
            value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_129, True)
            value_131 = local_t2p_l96_15cb31a92e_84
            value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
            value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_132, True)
            if value_133:
                value_134 = local_t2p_l87_b8501ed3b0_41
                value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134, True)
                local_t2p_l105_94afa48e74_135 = value_135
                value_137 = "cycle"
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                local_t2p_l106_ce297db04e_138 = value_138
                def value_140():
                    nonlocal local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5
                    value_141 = local_t2p_l84_b80febd6a6_32
                    value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_141, "path", True)
                    local_t2p_l107_4e12ac27c8_142 = value_142
                    value_144 = local_t2p_l105_94afa48e74_135
                    value_145 = local_t2p_l106_ce297db04e_138
                    value_146 = local_t2p_l107_4e12ac27c8_142
                    value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_144, value_145, value_146, True, True)
                    value_148 = local_t2p_l107_4e12ac27c8_142
                    value_149 = value_148
                    return value_149
                value_150 = value_140()
                value_151 = value_150
            else:
                pass
            value_152 = local_t2p_l87_b8501ed3b0_41
            value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
            value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_153, "schema", True)
            raise _Return(value_154)
        else:
            pass
        value_155 = local_t2p_l88_53a4f681e3_43
        value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l108_d9cd7b3475_156 = value_156
        value_158 = local_t2p_l108_d9cd7b3475_156
        value_159 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l109_9cb708f1bd_159 = value_159
        value_161 = local_t2p_l109_9cb708f1bd_159
        value_162 = value_161
        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_158, "schema", value_162, True)
        value_164 = local_t2p_l108_d9cd7b3475_156
        value_165 = 1.0
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_165,))
        value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_164, "count", value_166, True)
        value_168 = local_t2p_l108_d9cd7b3475_156
        value_169 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_168, "cycle", value_169, True)
        value_171 = local_t2p_l108_d9cd7b3475_156
        value_172 = local_t2p_l84_b80febd6a6_32
        value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "path", True)
        value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_171, "path", value_173, True)
        value_175 = local_t2p_l108_d9cd7b3475_156
        value_176 = value_175
        value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_155, value_176, True)
        value_178 = local_t2p_l78_74f2c69a00_4
        value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, "seen", True)
        local_t2p_l110_ea352cdc7a_179 = value_179
        value_181 = local_t2p_l110_ea352cdc7a_179
        value_182 = "set"
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
        value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_181, value_183, True)
        local_t2p_l111_90fcc95819_184 = value_184
        value_186 = local_t2p_l110_ea352cdc7a_179
        value_187 = local_t2p_l111_90fcc95819_184
        value_188 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_186, value_187, True)
        local_t2p_l112_d2555c70f0_188 = value_188
        value_190 = local_t2p_l112_d2555c70f0_188
        value_191 = local_t2p_l110_ea352cdc7a_179
        value_192 = local_t2p_l111_90fcc95819_184
        value_193 = local_t2p_l77_93acd82ba8_3
        value_194 = _Cell(value_193)
        value_195 = local_t2p_l88_53a4f681e3_43
        value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195, True)
        value_197 = _Cell(value_196)
        value_198 = _Vector([value_194, value_197], 2)
        local_t2p_l113_2af19f2002_198 = _Cell(value_198)
        value_200 = local_t2p_l113_2af19f2002_198
        value_201 = value_200
        value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_190, value_191, value_192, value_201, True)
        value_203 = value_202
        value_204 = local_t2p_l78_74f2c69a00_4
        local_t2p_l114_c1b047f1d0_204 = value_204
        value_206 = "sharedDefsExtractedFor"
        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
        local_t2p_l115_7d3eede67d_207 = value_207
        value_209 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l116_1b5eaeac14_209 = value_209
        value_211 = local_t2p_l114_c1b047f1d0_204
        value_212 = local_t2p_l115_7d3eede67d_207
        value_213 = local_t2p_l116_1b5eaeac14_209
        value_214 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_211, value_212, value_213, True, True)
        value_215 = local_t2p_l116_1b5eaeac14_209
        value_216 = value_215
        value_217 = value_216
        value_218 = local_t2p_l78_74f2c69a00_4
        local_t2p_l117_eddef7ff3e_218 = value_218
        value_220 = "sharedEmitDoneFor"
        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
        local_t2p_l118_0f6ac37989_221 = value_221
        value_223 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l119_ee62bc8e3f_223 = value_223
        value_225 = local_t2p_l117_eddef7ff3e_218
        value_226 = local_t2p_l118_0f6ac37989_221
        value_227 = local_t2p_l119_ee62bc8e3f_223
        value_228 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_225, value_226, value_227, True, True)
        value_229 = local_t2p_l119_ee62bc8e3f_223
        value_230 = value_229
        value_231 = value_230
        value_232 = local_t2p_l89_8ab40717a2_45
        value_233 = local_t2p_l77_93acd82ba8_3
        value_234 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_233, "_zod", True)
        local_t2p_l120_83e9545801_234 = value_234
        value_236 = local_t2p_l120_83e9545801_234
        value_237 = "toJSONSchema"
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
        value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_236, value_238, True)
        local_t2p_l121_e79894b9e9_239 = value_239
        value_241 = local_t2p_l120_83e9545801_234
        value_242 = local_t2p_l121_e79894b9e9_239
        value_243 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_241, value_242, True)
        local_t2p_l122_6062ad4e09_243 = value_243
        value_245 = local_t2p_l122_6062ad4e09_243
        value_246 = value_245.tag
        value_247 = value_246 == 0
        value_248 = value_247
        if not value_247:
            value_249 = local_t2p_l122_6062ad4e09_243
            value_250 = value_249.tag
            value_251 = value_250 == 1
            value_248 = value_251
        if value_248:
            value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_252 = value_253
        else:
            value_254 = local_t2p_l122_6062ad4e09_243
            value_255 = local_t2p_l120_83e9545801_234
            value_256 = local_t2p_l121_e79894b9e9_239
            value_257 = _Vector([], 0)
            local_t2p_l123_b768544202_257 = _Cell(value_257)
            value_259 = local_t2p_l123_b768544202_257
            value_260 = value_259
            value_261 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_254, value_255, value_256, value_260, True)
            value_252 = value_261
        value_262 = value_252
        value_263 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_232, value_262, True)
        value_264 = local_t2p_l89_8ab40717a2_45
        value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264, True)
        value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_265, True)
        if value_266:
            value_267 = local_t2p_l88_53a4f681e3_43
            value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267, True)
            local_t2p_l124_90f030d837_268 = value_268
            value_270 = "schema"
            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
            local_t2p_l125_dfc203f750_271 = value_271
            value_273 = local_t2p_l89_8ab40717a2_45
            value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273, True)
            local_t2p_l126_a538c967b7_274 = value_274
            value_276 = local_t2p_l124_90f030d837_268
            value_277 = local_t2p_l125_dfc203f750_271
            value_278 = local_t2p_l126_a538c967b7_274
            value_279 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_276, value_277, value_278, True, True)
            value_280 = local_t2p_l126_a538c967b7_274
            value_281 = value_280
            value_282 = value_281
        else:
            value_283 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "params", False, True)
            local_t2p_l127_ca7e0756c7_283 = value_283
            value_285 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parent", False, True)
            local_t2p_l128_3a025aedb1_285 = value_285
            value_287 = local_t2p_l127_ca7e0756c7_283
            value_288 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l129_56603719a4_288 = value_288
            value_290 = local_t2p_l129_56603719a4_288
            value_291 = local_t2p_l84_b80febd6a6_32
            value_292 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_290, value_291, True)
            value_293 = local_t2p_l129_56603719a4_288
            value_294 = _Vector([], 0)
            local_t2p_l130_57da4bd172_294 = _Cell(value_294)
            value_296 = local_t2p_l130_57da4bd172_294
            value_297 = local_t2p_l84_b80febd6a6_32
            value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_297, "schemaPath", True)
            value_299 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_296, value_298, True)
            value_300 = local_t2p_l130_57da4bd172_294._value if not local_t2p_l130_57da4bd172_294._state else local_t2p_l130_57da4bd172_294.get()
            value_301 = local_t2p_l77_93acd82ba8_3
            value_302 = value_300.capacity
            try:
                value_300.cells.append(_Cell(value_301))
                value_303 = len(value_300.cells)
                value_300.capacity = value_302 if value_303 <= value_302 else max(value_303, max(1, value_302 * 2))
                if value_300.capacity != value_302:
                    value_300.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_304 = local_t2p_l130_57da4bd172_294
            value_305 = value_304
            value_306 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_305, True)
            value_307 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_293, "schemaPath", value_306, True)
            value_308 = local_t2p_l129_56603719a4_288
            value_309 = local_t2p_l84_b80febd6a6_32
            value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_309, "path", True)
            value_311 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_308, "path", value_310, True)
            value_312 = local_t2p_l129_56603719a4_288
            value_313 = value_312
            value_314 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_287, value_313, True)
            value_315 = local_t2p_l77_93acd82ba8_3
            value_316 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_315, "_zod", True)
            value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_316, "processJSONSchema", True)
            value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_317, True)
            if value_318:
                value_319 = local_t2p_l77_93acd82ba8_3
                value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_319, "_zod", True)
                local_t2p_l131_8161343142_320 = value_320
                value_322 = local_t2p_l131_8161343142_320
                value_323 = "processJSONSchema"
                value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                value_325 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_322, value_324, True)
                local_t2p_l132_5f21fb8a24_325 = value_325
                value_327 = local_t2p_l131_8161343142_320
                value_328 = local_t2p_l132_5f21fb8a24_325
                value_329 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_327, value_328, True)
                local_t2p_l133_93c8fd8dd5_329 = value_329
                value_331 = local_t2p_l133_93c8fd8dd5_329
                value_332 = local_t2p_l131_8161343142_320
                value_333 = local_t2p_l132_5f21fb8a24_325
                def value_334():
                    nonlocal local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5
                    value_335 = local_t2p_l78_74f2c69a00_4
                    value_336 = _Cell(value_335)
                    value_337 = local_t2p_l88_53a4f681e3_43
                    value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337, True)
                    value_339 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_338, "schema", True)
                    value_340 = _Cell(value_339)
                    value_341 = local_t2p_l127_ca7e0756c7_283
                    value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341, True)
                    value_343 = _Cell(value_342)
                    value_344 = _Vector([value_336, value_340, value_343], 3)
                    local_t2p_l134_a802cd0be7_344 = _Cell(value_344)
                    value_346 = local_t2p_l134_a802cd0be7_344
                    value_347 = value_346
                    return value_347
                value_348 = value_334()
                value_349 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_331, value_332, value_333, value_348, True)
                value_350 = value_349
            else:
                value_351 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_json", False, True)
                local_t2p_l135_096085a258_351 = value_351
                value_353 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "processor", False, True)
                local_t2p_l136_ae846fa7aa_353 = value_353
                value_355 = local_t2p_l135_096085a258_351
                value_356 = local_t2p_l88_53a4f681e3_43
                value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356, True)
                value_358 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_357, "schema", True)
                value_359 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_355, value_358, True)
                value_360 = local_t2p_l136_ae846fa7aa_353
                value_361 = local_t2p_l78_74f2c69a00_4
                value_362 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_361, "processors", True)
                value_363 = local_t2p_l86_e42fdd540d_39
                value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363, True)
                value_365 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_364, "type", True)
                value_366 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_362, value_365, True)
                value_367 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_360, value_366, True)
                value_368 = local_t2p_l136_ae846fa7aa_353
                value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368, True)
                value_370 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_369, True)
                value_371 = not (value_370)
                value_372 = value_371
                value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_372,))
                value_374 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_373, True)
                if value_374:
                    def value_375():
                        nonlocal local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5
                        value_376 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                        value_377 = "[toJSONSchema]: Non-representable type encountered: "
                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                        value_379 = local_t2p_l86_e42fdd540d_39
                        value_380 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_379, True)
                        value_381 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_380, "type", True)
                        value_382 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_381, True)
                        value_383 = ""
                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_383,))
                        value_385 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_382, value_384, True)
                        value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_378, value_385, True)
                        value_387 = _Cell(value_386)
                        value_388 = _Vector([value_387], 1)
                        local_t2p_l137_81d478ef98_388 = _Cell(value_388)
                        value_390 = local_t2p_l137_81d478ef98_388
                        value_391 = value_390
                        value_392 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_376, value_391, True)
                        raise _Thrown("_exception_e18b50ad06c684", value_392, True)
                    value_375()
                else:
                    pass
                value_393 = local_t2p_l136_ae846fa7aa_353
                value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393, True)
                value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_396():
                    nonlocal local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5
                    value_397 = local_t2p_l77_93acd82ba8_3
                    value_398 = _Cell(value_397)
                    value_399 = local_t2p_l78_74f2c69a00_4
                    value_400 = _Cell(value_399)
                    value_401 = local_t2p_l135_096085a258_351
                    value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401, True)
                    value_403 = _Cell(value_402)
                    value_404 = local_t2p_l127_ca7e0756c7_283
                    value_405 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_404, True)
                    value_406 = _Cell(value_405)
                    value_407 = _Vector([value_398, value_400, value_403, value_406], 4)
                    local_t2p_l138_ca7e7b6362_407 = _Cell(value_407)
                    value_409 = local_t2p_l138_ca7e7b6362_407
                    value_410 = value_409
                    return value_410
                value_411 = value_396()
                value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_394, value_395, value_411, "processor", True, True)
            value_413 = local_t2p_l128_3a025aedb1_285
            value_414 = local_t2p_l77_93acd82ba8_3
            value_415 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_414, "_zod", True)
            value_416 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_415, "parent", True)
            value_417 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_413, value_416, True)
            value_418 = local_t2p_l128_3a025aedb1_285
            value_419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_418, True)
            value_420 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_419, True)
            if value_420:
                value_421 = local_t2p_l88_53a4f681e3_43
                value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421, True)
                value_423 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_422, "ref", True)
                value_424 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_423, True)
                value_425 = not (value_424)
                value_426 = value_425
                value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_426,))
                value_428 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_427, True)
                if value_428:
                    def value_429():
                        nonlocal local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5
                        value_430 = local_t2p_l88_53a4f681e3_43
                        value_431 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_430, True)
                        local_t2p_l139_5521bc3a57_431 = value_431
                        value_433 = "ref"
                        value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_433,))
                        local_t2p_l140_e536a2cffc_434 = value_434
                        value_436 = local_t2p_l128_3a025aedb1_285
                        value_437 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_436, True)
                        local_t2p_l141_870182163f_437 = value_437
                        value_439 = local_t2p_l139_5521bc3a57_431
                        value_440 = local_t2p_l140_e536a2cffc_434
                        value_441 = local_t2p_l141_870182163f_437
                        value_442 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_439, value_440, value_441, True, True)
                        value_443 = local_t2p_l141_870182163f_437
                        value_444 = value_443
                        value_445 = value_444
                    value_429()
                else:
                    pass
                def value_446():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_446()
                    return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f), (state, ))
                value_447 = value_446()
                value_448 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:2563", "processSchema", 2.0, "function processSchema(schema, ctx, _params = { path: [], schemaPath: [] }) {\n    var _a;\n    const def = schema._zod.def;\n    // check for schema in seens\n    const seen = ctx.seen.get(schema);\n    if (seen) {\n        seen.count++;\n        // check if cycle\n        const isCycle = _params.schemaPath.includes(schema);\n        if (isCycle) {\n            seen.cycle = _params.path;\n        }\n        return seen.schema;\n    }\n    // initialize\n    const result = { schema: {}, count: 1, cycle: undefined, path: _params.path };\n    ctx.seen.set(schema, result);\n    ctx.sharedDefsExtractedFor = undefined;\n    ctx.sharedEmitDoneFor = undefined;\n    // custom method overrides default behavior\n    const overrideSchema = schema._zod.toJSONSchema?.();\n    if (overrideSchema) {\n        result.schema = overrideSchema;\n    }\n    else {\n        const params = {\n            ..._params,\n            schemaPath: [..._params.schemaPath, schema],\n            path: _params.path,\n        };\n        if (schema._zod.processJSONSchema) {\n            schema._zod.processJSONSchema(ctx, result.schema, params);\n        }\n        else {\n            const _json = result.schema;\n            const processor = ctx.processors[def.type];\n            if (!processor) {\n                throw new Error(`[toJSONSchema]: Non-representable type encountered: ${def.type}`);\n            }\n            processor(schema, ctx, _json, params);\n        }\n        const parent = schema._zod.parent;\n        if (parent) {\n            // Also set ref if processor didn't (for inheritance)\n            if (!result.ref)\n                result.ref = parent;\n            processSchema(parent, ctx, params);\n            ctx.seen.get(parent).isParent = true;\n        }\n    }\n    // metadata\n    const meta = ctx.metadataRegistry.get(schema);\n    if (meta)\n        assignProps(result.schema, meta);\n    if (ctx.io === \"input\" && isTransforming(schema)) {\n        // examples/defaults only apply to output type of pipe\n        delete result.schema.examples;\n        delete result.schema.default;\n    }\n    // set prefault as default\n    if (ctx.io === \"input\" && \"_prefault\" in result.schema)\n        (_a = result.schema).default ?? (_a.default = result.schema._prefault);\n    delete result.schema._prefault;\n    // pulling fresh from ctx.seen in case it was overwritten\n    const _result = ctx.seen.get(schema);\n    return _result.schema;\n}", True, True, value_447, True)
                value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_450 = local_t2p_l128_3a025aedb1_285
                value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450, True)
                value_452 = _Cell(value_451)
                value_453 = local_t2p_l78_74f2c69a00_4
                value_454 = _Cell(value_453)
                value_455 = local_t2p_l127_ca7e0756c7_283
                value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455, True)
                value_457 = _Cell(value_456)
                value_458 = _Vector([value_452, value_454, value_457], 3)
                local_t2p_l142_7614050236_458 = _Cell(value_458)
                value_460 = local_t2p_l142_7614050236_458
                value_461 = value_460
                value_462 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_448, value_449, value_461, "processSchema", True, True)
                def value_463():
                    nonlocal local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5
                    value_464 = local_t2p_l78_74f2c69a00_4
                    value_465 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_464, "seen", True)
                    local_t2p_l143_6d81c35155_465 = value_465
                    value_467 = local_t2p_l143_6d81c35155_465
                    value_468 = "get"
                    value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_468,))
                    value_470 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_467, value_469, True)
                    local_t2p_l144_afba9a0f90_470 = value_470
                    value_472 = local_t2p_l143_6d81c35155_465
                    value_473 = local_t2p_l144_afba9a0f90_470
                    value_474 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_472, value_473, True)
                    local_t2p_l145_0cd52f4c23_474 = value_474
                    value_476 = local_t2p_l145_0cd52f4c23_474
                    value_477 = local_t2p_l143_6d81c35155_465
                    value_478 = local_t2p_l144_afba9a0f90_470
                    value_479 = local_t2p_l128_3a025aedb1_285
                    value_480 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_479, True)
                    value_481 = _Cell(value_480)
                    value_482 = _Vector([value_481], 1)
                    local_t2p_l146_e0c98ecf34_482 = _Cell(value_482)
                    value_484 = local_t2p_l146_e0c98ecf34_482
                    value_485 = value_484
                    value_486 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_476, value_477, value_478, value_485, True)
                    value_487 = value_486
                    return value_487
                value_488 = value_463()
                local_t2p_l147_f90dc91665_488 = value_488
                value_490 = "isParent"
                value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_490,))
                local_t2p_l148_6d4368a803_491 = value_491
                def value_493():
                    nonlocal local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5
                    value_494 = True
                    value_495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_494,))
                    local_t2p_l149_a3697c3e83_495 = value_495
                    value_497 = local_t2p_l147_f90dc91665_488
                    value_498 = local_t2p_l148_6d4368a803_491
                    value_499 = local_t2p_l149_a3697c3e83_495
                    value_500 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_497, value_498, value_499, True, True)
                    value_501 = local_t2p_l149_a3697c3e83_495
                    value_502 = value_501
                    return value_502
                value_503 = value_493()
                value_504 = value_503
            else:
                pass
        value_505 = local_t2p_l90_7eadb0def4_47
        value_506 = local_t2p_l78_74f2c69a00_4
        value_507 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_506, "metadataRegistry", True)
        local_t2p_l150_e87f8ce08f_507 = value_507
        value_509 = local_t2p_l150_e87f8ce08f_507
        value_510 = "get"
        value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_510,))
        value_512 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_509, value_511, True)
        local_t2p_l151_9fc4f6207a_512 = value_512
        value_514 = local_t2p_l150_e87f8ce08f_507
        value_515 = local_t2p_l151_9fc4f6207a_512
        value_516 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_514, value_515, True)
        local_t2p_l152_3241db987f_516 = value_516
        value_518 = local_t2p_l152_3241db987f_516
        value_519 = local_t2p_l150_e87f8ce08f_507
        value_520 = local_t2p_l151_9fc4f6207a_512
        value_521 = local_t2p_l77_93acd82ba8_3
        value_522 = _Cell(value_521)
        value_523 = _Vector([value_522], 1)
        local_t2p_l153_32630c5be0_523 = _Cell(value_523)
        value_525 = local_t2p_l153_32630c5be0_523
        value_526 = value_525
        value_527 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_518, value_519, value_520, value_526, True)
        value_528 = value_527
        value_529 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_505, value_528, True)
        value_530 = local_t2p_l90_7eadb0def4_47
        value_531 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_530, True)
        value_532 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_531, True)
        if value_532:
            def value_533():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_533()
                return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
            value_534 = value_533()
            value_535 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99", "assignProps", 1.0, "function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}", True, True, value_534, True)
            value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_537 = local_t2p_l88_53a4f681e3_43
            value_538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_537, True)
            value_539 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_538, "schema", True)
            value_540 = _Cell(value_539)
            value_541 = local_t2p_l90_7eadb0def4_47
            value_542 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_541, True)
            value_543 = _Cell(value_542)
            value_544 = _Vector([value_540, value_543], 2)
            local_t2p_l154_d6377fcd0c_544 = _Cell(value_544)
            value_546 = local_t2p_l154_d6377fcd0c_544
            value_547 = value_546
            value_548 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_535, value_536, value_547, "assignProps", True, True)
        else:
            pass
        value_549 = local_t2p_l78_74f2c69a00_4
        value_550 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_549, "io", True)
        value_551 = "input"
        value_552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_551,))
        value_553 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_550, value_552, True)
        value_554 = value_553
        value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_554,))
        local_t2p_l155_a896252f35_555 = value_555
        value_557 = local_t2p_l155_a896252f35_555
        value_558 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_557, True)
        if value_558:
            def value_560():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_560()
                return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
            value_561 = value_560()
            value_562 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344", "isTransforming", 2.0, "function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}", True, True, value_561, True)
            value_563 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_564 = local_t2p_l77_93acd82ba8_3
            value_565 = _Cell(value_564)
            value_566 = _Vector([value_565], 1)
            local_t2p_l156_cfe87aebb9_566 = _Cell(value_566)
            value_568 = local_t2p_l156_cfe87aebb9_566
            value_569 = value_568
            value_570 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_562, value_563, value_569, "isTransforming", True, True)
            value_559 = value_570
        else:
            value_571 = local_t2p_l155_a896252f35_555
            value_559 = value_571
        value_572 = value_559
        value_573 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_572, True)
        if value_573:
            value_574 = local_t2p_l88_53a4f681e3_43
            value_575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_574, True)
            value_576 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_575, "schema", True)
            value_577 = "examples"
            value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_577,))
            value_579 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_576, value_578, True, True)
            value_580 = value_579
            value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_580,))
            value_582 = local_t2p_l88_53a4f681e3_43
            value_583 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_582, True)
            value_584 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_583, "schema", True)
            value_585 = "default"
            value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_585,))
            value_587 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_584, value_586, True, True)
            value_588 = value_587
            value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_588,))
        else:
            pass
        value_590 = local_t2p_l78_74f2c69a00_4
        value_591 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_590, "io", True)
        value_592 = "input"
        value_593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_592,))
        value_594 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_591, value_593, True)
        value_595 = value_594
        value_596 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_595,))
        local_t2p_l157_50fb04dc1b_596 = value_596
        value_598 = local_t2p_l157_50fb04dc1b_596
        value_599 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_598, True)
        if value_599:
            value_601 = local_t2p_l88_53a4f681e3_43
            value_602 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_601, True)
            value_603 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_602, "schema", True)
            value_604 = "_prefault"
            value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
            value_606 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_603, value_605, True)
            value_607 = value_606
            value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_607,))
            value_600 = value_608
        else:
            value_609 = local_t2p_l157_50fb04dc1b_596
            value_600 = value_609
        value_610 = value_600
        value_611 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_610, True)
        if value_611:
            value_612 = local_t2p_l88_53a4f681e3_43
            value_613 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_612, True)
            value_614 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_613, "schema", True)
            local_t2p_l158_d72a5b5a82_614 = value_614
            value_616 = local_t2p_l85_d19e62c43f_34
            value_617 = local_t2p_l158_d72a5b5a82_614
            value_618 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_616, value_617, True)
            value_619 = local_t2p_l158_d72a5b5a82_614
            value_620 = value_619
            value_621 = value_620
            value_622 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_621, "default", True)
            local_t2p_l159_6525af1b89_622 = value_622
            value_624 = local_t2p_l159_6525af1b89_622
            value_625 = value_624.tag
            value_626 = value_625 == 0
            value_627 = value_626
            if not value_626:
                value_628 = local_t2p_l159_6525af1b89_622
                value_629 = value_628.tag
                value_630 = value_629 == 1
                value_627 = value_630
            if value_627:
                value_632 = local_t2p_l85_d19e62c43f_34
                value_633 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_632, True)
                local_t2p_l160_dba3228c45_633 = value_633
                value_635 = "default"
                value_636 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_635,))
                local_t2p_l161_56399994a4_636 = value_636
                value_638 = local_t2p_l88_53a4f681e3_43
                value_639 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_638, True)
                value_640 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_639, "schema", True)
                value_641 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_640, "_prefault", True)
                local_t2p_l162_8080691cd2_641 = value_641
                value_643 = local_t2p_l160_dba3228c45_633
                value_644 = local_t2p_l161_56399994a4_636
                value_645 = local_t2p_l162_8080691cd2_641
                value_646 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_643, value_644, value_645, True, True)
                value_647 = local_t2p_l162_8080691cd2_641
                value_648 = value_647
                value_649 = value_648
                value_631 = value_649
            else:
                value_650 = local_t2p_l159_6525af1b89_622
                value_631 = value_650
            value_651 = value_631
        else:
            pass
        value_652 = local_t2p_l88_53a4f681e3_43
        value_653 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_652, True)
        value_654 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_653, "schema", True)
        value_655 = "_prefault"
        value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_655,))
        value_657 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_654, value_656, True, True)
        value_658 = value_657
        value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_658,))
        value_660 = local_t2p_l91_73f9084c56_49
        value_661 = local_t2p_l78_74f2c69a00_4
        value_662 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_661, "seen", True)
        local_t2p_l163_2b47db7f96_662 = value_662
        value_664 = local_t2p_l163_2b47db7f96_662
        value_665 = "get"
        value_666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_665,))
        value_667 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_664, value_666, True)
        local_t2p_l164_eedf7b2887_667 = value_667
        value_669 = local_t2p_l163_2b47db7f96_662
        value_670 = local_t2p_l164_eedf7b2887_667
        value_671 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_669, value_670, True)
        local_t2p_l165_e9f40e69ab_671 = value_671
        value_673 = local_t2p_l165_e9f40e69ab_671
        value_674 = local_t2p_l163_2b47db7f96_662
        value_675 = local_t2p_l164_eedf7b2887_667
        value_676 = local_t2p_l77_93acd82ba8_3
        value_677 = _Cell(value_676)
        value_678 = _Vector([value_677], 1)
        local_t2p_l166_17780fbaaa_678 = _Cell(value_678)
        value_680 = local_t2p_l166_17780fbaaa_678
        value_681 = value_680
        value_682 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_673, value_674, value_675, value_681, True)
        value_683 = value_682
        value_684 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_660, value_683, True)
        value_685 = local_t2p_l91_73f9084c56_49
        value_686 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_685, True)
        value_687 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_686, "schema", True)
        raise _Return(value_687)
        value_688 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_688)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a = False
def fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a(state, local_t2p_l941_c4eb588b19_0, local_t2p_l942_ac09700e8a_1, local_t2p_l943_4bfd2f2df0_2, local_t2p_l944_216d3a158f_3, local_t2p_l945_8ae1cd3c16_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a"
    if not _by_value:
        local_t2p_l941_c4eb588b19_0 = local_t2p_l941_c4eb588b19_0._value if not local_t2p_l941_c4eb588b19_0._state else local_t2p_l941_c4eb588b19_0.get()
        local_t2p_l945_8ae1cd3c16_4 = local_t2p_l945_8ae1cd3c16_4._value if not local_t2p_l945_8ae1cd3c16_4._state else local_t2p_l945_8ae1cd3c16_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a = True
    try:
        value_6 = local_t2p_l945_8ae1cd3c16_4
        value_7 = local_t2p_l941_c4eb588b19_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8(state, local_t2p_l963_56f6105e34_0, local_t2p_l964_7a71a6f838_1, local_t2p_l965_1be1a4cd78_2, local_t2p_l966_8e3c83d514_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8"
    if not _by_value:
        local_t2p_l966_8e3c83d514_3 = local_t2p_l966_8e3c83d514_3._value if not local_t2p_l966_8e3c83d514_3._state else local_t2p_l966_8e3c83d514_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8 = True
    try:
        value_5 = local_t2p_l966_8e3c83d514_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        value_7 = not (value_6)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bb443b67f4
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
