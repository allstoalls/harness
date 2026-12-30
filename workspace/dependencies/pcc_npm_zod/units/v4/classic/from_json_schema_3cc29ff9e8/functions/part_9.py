# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3"
    if not _by_value:
        local_t2p_l79_e582939d8a_3 = local_t2p_l79_e582939d8a_3._value if not local_t2p_l79_e582939d8a_3._state else local_t2p_l79_e582939d8a_3.get()
        local_t2p_l80_57d75c6e32_4 = local_t2p_l80_57d75c6e32_4._value if not local_t2p_l80_57d75c6e32_4._state else local_t2p_l80_57d75c6e32_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e027055a89dc, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3:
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "type", False, True)
        local_t2p_l81_ac80d6242e_6 = value_6
        value_8 = local_t2p_l79_e582939d8a_3
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_14 = "z"
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
            raise _Return(value_15)
        else:
            pass
        value_16 = local_t2p_l81_ac80d6242e_6
        value_17 = local_t2p_l79_e582939d8a_3
        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_17, True)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_20, True)
        value_22 = local_t2p_l81_ac80d6242e_6
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = "object"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_25, True)
        value_27 = not (value_26)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "raw", False, True)
            local_t2p_l82_620cd159b2_31 = value_31
            value_33 = local_t2p_l81_ac80d6242e_6
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
            value_35 = "number"
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
            value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_36, True)
            value_38 = value_37
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
            local_t2p_l83_8862fa430a_39 = value_39
            value_41 = local_t2p_l83_8862fa430a_39
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
            if value_42:
                value_44 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                local_t2p_l84_b80febd6a6_44 = value_44
                value_46 = local_t2p_l84_b80febd6a6_44
                value_47 = "isNaN"
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_46, value_48, True)
                local_t2p_l85_d19e62c43f_49 = value_49
                value_51 = local_t2p_l84_b80febd6a6_44
                value_52 = local_t2p_l85_d19e62c43f_49
                value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_51, value_52, True)
                local_t2p_l86_e42fdd540d_53 = value_53
                value_55 = local_t2p_l86_e42fdd540d_53
                value_56 = local_t2p_l84_b80febd6a6_44
                value_57 = local_t2p_l85_d19e62c43f_49
                def value_58():
                    nonlocal local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                    value_59 = local_t2p_l79_e582939d8a_3
                    value_60 = _Cell(value_59)
                    value_61 = _Vector([value_60], 1)
                    local_t2p_l87_b8501ed3b0_61 = _Cell(value_61)
                    value_63 = local_t2p_l87_b8501ed3b0_61
                    value_64 = value_63
                    return value_64
                value_65 = value_58()
                value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_55, value_56, value_57, value_65, True)
                value_67 = value_66
                value_43 = value_67
            else:
                value_68 = local_t2p_l83_8862fa430a_39
                value_43 = value_68
            value_69 = value_43
            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
            if value_70:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                raise _Return(value_71)
            else:
                pass
            value_72 = local_t2p_l82_620cd159b2_31
            value_73 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_75 = local_t2p_l79_e582939d8a_3
            value_76 = _Cell(value_75)
            value_77 = _Vector([value_76], 1)
            local_t2p_l88_53a4f681e3_77 = _Cell(value_77)
            value_79 = local_t2p_l88_53a4f681e3_77
            value_80 = value_79
            value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_73, value_74, value_80, "String", True, True)
            value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_81, True)
            value_83 = ""
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
            value_85 = local_t2p_l81_ac80d6242e_6
            value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
            value_87 = 0.0
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
            value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_86, value_88, True)
            value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_89, True)
            value_91 = ""
            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
            value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_90, value_92, True)
            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_84, value_93, True)
            value_95 = local_t2p_l82_620cd159b2_31
            value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
            value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "length", True)
            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_97, True)
            value_99 = ":"
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_98, value_100, True)
            value_102 = local_t2p_l82_620cd159b2_31
            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
            value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_103, True)
            value_105 = ""
            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
            value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_104, value_106, True)
            value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_101, value_107, True)
            value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_94, value_108, True)
            raise _Return(value_109)
        else:
            pass
        value_110 = local_t2p_l80_57d75c6e32_4
        local_t2p_l89_8ab40717a2_110 = value_110
        value_112 = local_t2p_l89_8ab40717a2_110
        value_113 = "has"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_112, value_114, True)
        local_t2p_l90_7eadb0def4_115 = value_115
        value_117 = local_t2p_l89_8ab40717a2_110
        value_118 = local_t2p_l90_7eadb0def4_115
        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_117, value_118, True)
        local_t2p_l91_73f9084c56_119 = value_119
        value_121 = local_t2p_l91_73f9084c56_119
        value_122 = local_t2p_l89_8ab40717a2_110
        value_123 = local_t2p_l90_7eadb0def4_115
        value_124 = local_t2p_l79_e582939d8a_3
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_125], 1)
        local_t2p_l92_887e886a3b_126 = _Cell(value_126)
        value_128 = local_t2p_l92_887e886a3b_126
        value_129 = value_128
        value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_122, value_123, value_129, True)
        value_131 = value_130
        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_131, True)
        if value_132:
            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            raise _Return(value_133)
        else:
            pass
        value_134 = local_t2p_l80_57d75c6e32_4
        local_t2p_l93_bae8f70828_134 = value_134
        value_136 = local_t2p_l93_bae8f70828_134
        value_137 = "add"
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
        value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_136, value_138, True)
        local_t2p_l94_457d2acd90_139 = value_139
        value_141 = local_t2p_l93_bae8f70828_134
        value_142 = local_t2p_l94_457d2acd90_139
        value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_141, value_142, True)
        local_t2p_l95_83189293b8_143 = value_143
        value_145 = local_t2p_l95_83189293b8_143
        value_146 = local_t2p_l93_bae8f70828_134
        value_147 = local_t2p_l94_457d2acd90_139
        value_148 = local_t2p_l79_e582939d8a_3
        value_149 = _Cell(value_148)
        value_150 = _Vector([value_149], 1)
        local_t2p_l96_15cb31a92e_150 = _Cell(value_150)
        value_152 = local_t2p_l96_15cb31a92e_150
        value_153 = value_152
        value_154 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_145, value_146, value_147, value_153, True)
        value_155 = value_154
        value_156 = None
        try:
            try:
                value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keys", False, True)
                local_t2p_l97_710aa6b62f_158 = value_158
                value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parts", False, True)
                local_t2p_l98_fb80d8a83a_160 = value_160
                value_162 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                local_t2p_l99_92f082e013_162 = value_162
                value_164 = local_t2p_l99_92f082e013_162
                value_165 = "isArray"
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_164, value_166, True)
                local_t2p_l100_b145b592de_167 = value_167
                value_169 = local_t2p_l99_92f082e013_162
                value_170 = local_t2p_l100_b145b592de_167
                value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_170, True)
                local_t2p_l101_11840e347f_171 = value_171
                value_173 = local_t2p_l101_11840e347f_171
                value_174 = local_t2p_l99_92f082e013_162
                value_175 = local_t2p_l100_b145b592de_167
                value_176 = local_t2p_l79_e582939d8a_3
                value_177 = _Cell(value_176)
                value_178 = _Vector([value_177], 1)
                local_t2p_l102_cfdbf1cea5_178 = _Cell(value_178)
                value_180 = local_t2p_l102_cfdbf1cea5_178
                value_181 = value_180
                value_182 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_173, value_174, value_175, value_181, True)
                value_183 = value_182
                value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183, True)
                if value_184:
                    value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parts", False, True)
                    local_t2p_l103_c6600a5705_185 = value_185
                    value_187 = local_t2p_l103_c6600a5705_185
                    def value_188():
                        nonlocal local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                        value_189 = _Vector([], 0)
                        local_t2p_l104_7e36effbcb_189 = _Cell(value_189)
                        value_191 = local_t2p_l104_7e36effbcb_189
                        value_192 = value_191
                        return value_192
                    value_193 = value_188()
                    value_194 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_193, True)
                    value_195 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_187, value_194, True)
                    def value_196():
                        nonlocal local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                        value_197 = local_t2p_l79_e582939d8a_3
                        value_198 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_197, True)
                        local_t2p_l105_94afa48e74_198 = value_198
                        value_200 = local_t2p_l105_94afa48e74_198
                        value_201 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_200, 0.0, True)
                        local_t2p_l106_ce297db04e_201 = value_201
                        value_203 = None
                        try:
                            try:
                                while True:
                                    value_205 = local_t2p_l106_ce297db04e_201
                                    value_206 = value_205 >= 0.0
                                    value_207 = value_206
                                    if not value_207:
                                        break
                                    try:
                                        value_208 = local_t2p_l105_94afa48e74_198
                                        value_209 = local_t2p_l106_ce297db04e_201
                                        value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_208, value_209, True)
                                        local_t2p_l107_4e12ac27c8_210 = value_210
                                        value_212 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                                        local_t2p_l108_d9cd7b3475_212 = value_212
                                        value_214 = local_t2p_l108_d9cd7b3475_212
                                        def value_215():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_215()
                                            return _Function(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8, invoke, clone, state._function_code(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8), (state, ))
                                        value_216 = value_215()
                                        value_217 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:6138", "canonicalKey", 2.0, "function canonicalKey(value, seen) {\n    if (value === null)\n        return \"z\";\n    const type = typeof value;\n    if (type !== \"object\") {\n        if (type === \"number\" && Number.isNaN(value))\n            return null;\n        const raw = String(value);\n        return `${type[0]}${raw.length}:${raw}`;\n    }\n    if (seen.has(value))\n        return null;\n    seen.add(value);\n    try {\n        if (Array.isArray(value)) {\n            const parts = [];\n            for (const item of value) {\n                const key = canonicalKey(item, seen);\n                if (key === null)\n                    return null;\n                parts.push(key);\n            }\n            return `a${parts.length}:[${parts.join(\",\")}]`;\n        }\n        const keys = Object.keys(value).sort();\n        const parts = [];\n        for (const k of keys) {\n            const key = canonicalKey(value[k], seen);\n            if (key === null)\n                return null;\n            parts.push(`${k.length}:${k}=${key}`);\n        }\n        return `o${parts.length}:{${parts.join(\",\")}}`;\n    }\n    finally {\n        seen.delete(value);\n    }\n}", True, True, value_216, True)
                                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_219 = local_t2p_l107_4e12ac27c8_210
                                        value_220 = _Cell(value_219)
                                        value_221 = local_t2p_l80_57d75c6e32_4
                                        value_222 = _Cell(value_221)
                                        value_223 = _Vector([value_220, value_222], 2)
                                        local_t2p_l109_9cb708f1bd_223 = _Cell(value_223)
                                        value_225 = local_t2p_l109_9cb708f1bd_223
                                        value_226 = value_225
                                        value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_217, value_218, value_226, "canonicalKey", True, True)
                                        value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_214, value_227, True)
                                        value_229 = local_t2p_l108_d9cd7b3475_212
                                        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        value_232 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_230, value_231, True)
                                        value_233 = value_232
                                        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_233,))
                                        value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_234, True)
                                        if value_235:
                                            def value_236():
                                                nonlocal local_t2p_l106_ce297db04e_201, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                                                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                raise _Return(value_237)
                                            value_236()
                                        else:
                                            pass
                                        value_238 = local_t2p_l103_c6600a5705_185
                                        value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238, True)
                                        local_t2p_l110_ea352cdc7a_239 = value_239
                                        value_241 = local_t2p_l110_ea352cdc7a_239
                                        value_242 = "push"
                                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                                        value_244 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_241, value_243, True)
                                        local_t2p_l111_90fcc95819_244 = value_244
                                        value_246 = local_t2p_l110_ea352cdc7a_239
                                        value_247 = local_t2p_l111_90fcc95819_244
                                        value_248 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_246, value_247, True)
                                        local_t2p_l112_d2555c70f0_248 = value_248
                                        value_250 = local_t2p_l112_d2555c70f0_248
                                        value_251 = local_t2p_l110_ea352cdc7a_239
                                        value_252 = local_t2p_l111_90fcc95819_244
                                        def value_253():
                                            nonlocal local_t2p_l106_ce297db04e_201, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                                            value_254 = local_t2p_l108_d9cd7b3475_212
                                            value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254, True)
                                            value_256 = _Cell(value_255)
                                            value_257 = _Vector([value_256], 1)
                                            local_t2p_l113_2af19f2002_257 = _Cell(value_257)
                                            value_259 = local_t2p_l113_2af19f2002_257
                                            value_260 = value_259
                                            return value_260
                                        value_261 = value_253()
                                        value_262 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_250, value_251, value_252, value_261, True)
                                        value_263 = value_262
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        value_264 = local_t2p_l105_94afa48e74_198
                                        value_265 = local_t2p_l106_ce297db04e_201
                                        value_266 = value_265 + 1.0
                                        value_267 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_264, value_266, True)
                                        local_t2p_l106_ce297db04e_201 = value_267
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                            except _Thrown as value_204:
                                if value_204.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l114_c1b047f1d0_267 = _Cell(value_204.value)
                                    value_269 = None
                                    try:
                                        try:
                                            value_271 = local_t2p_l105_94afa48e74_198
                                            value_272 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_271, True)
                                        except _Thrown as value_270:
                                            if value_270.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l115_7d3eede67d_272 = _Cell(value_270.value)
                                            else:
                                                raise
                                    except BaseException as value_270:
                                        value_269 = value_270
                                    if not isinstance(value_269, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_269):
                                                pass
                                        except BaseException as value_270:
                                            value_269 = value_270
                                    if value_269 is not None:
                                        raise value_269
                                    value_274 = local_t2p_l114_c1b047f1d0_267._value if not local_t2p_l114_c1b047f1d0_267._state else local_t2p_l114_c1b047f1d0_267.get()
                                    raise _Thrown("_exception_e18b50ad06c684", value_274, True)
                                else:
                                    raise
                        except BaseException as value_204:
                            value_203 = value_204
                        if not isinstance(value_203, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_203):
                                    value_275 = local_t2p_l105_94afa48e74_198
                                    value_276 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_275, True)
                            except BaseException as value_204:
                                value_203 = value_204
                        if value_203 is not None:
                            raise value_203
                    value_196()
                    value_277 = "a"
                    value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                    value_279 = local_t2p_l103_c6600a5705_185
                    value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279, True)
                    value_281 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_280, "length", True)
                    value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_281, True)
                    value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_278, value_282, True)
                    value_284 = ":["
                    value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                    def value_286():
                        nonlocal local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                        value_287 = local_t2p_l103_c6600a5705_185
                        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287, True)
                        local_t2p_l116_1b5eaeac14_288 = value_288
                        value_290 = local_t2p_l116_1b5eaeac14_288
                        value_291 = "join"
                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
                        value_293 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_290, value_292, True)
                        local_t2p_l117_eddef7ff3e_293 = value_293
                        value_295 = local_t2p_l116_1b5eaeac14_288
                        value_296 = local_t2p_l117_eddef7ff3e_293
                        value_297 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_295, value_296, True)
                        local_t2p_l118_0f6ac37989_297 = value_297
                        value_299 = local_t2p_l118_0f6ac37989_297
                        value_300 = local_t2p_l116_1b5eaeac14_288
                        value_301 = local_t2p_l117_eddef7ff3e_293
                        value_302 = ","
                        value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_302,))
                        value_304 = _Cell(value_303)
                        value_305 = _Vector([value_304], 1)
                        local_t2p_l119_ee62bc8e3f_305 = _Cell(value_305)
                        value_307 = local_t2p_l119_ee62bc8e3f_305
                        value_308 = value_307
                        value_309 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_299, value_300, value_301, value_308, True)
                        value_310 = value_309
                        return value_310
                    value_311 = value_286()
                    value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_311, True)
                    value_313 = "]"
                    value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                    value_315 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_312, value_314, True)
                    value_316 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_285, value_315, True)
                    value_317 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_283, value_316, True)
                    raise _Return(value_317)
                else:
                    pass
                value_318 = local_t2p_l97_710aa6b62f_158
                def value_319():
                    nonlocal local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                    value_320 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l120_83e9545801_320 = value_320
                    value_322 = local_t2p_l120_83e9545801_320
                    value_323 = "keys"
                    value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                    value_325 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_322, value_324, True)
                    local_t2p_l121_e79894b9e9_325 = value_325
                    value_327 = local_t2p_l120_83e9545801_320
                    value_328 = local_t2p_l121_e79894b9e9_325
                    value_329 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_327, value_328, True)
                    local_t2p_l122_6062ad4e09_329 = value_329
                    value_331 = local_t2p_l122_6062ad4e09_329
                    value_332 = local_t2p_l120_83e9545801_320
                    value_333 = local_t2p_l121_e79894b9e9_325
                    value_334 = local_t2p_l79_e582939d8a_3
                    value_335 = _Cell(value_334)
                    value_336 = _Vector([value_335], 1)
                    local_t2p_l123_b768544202_336 = _Cell(value_336)
                    value_338 = local_t2p_l123_b768544202_336
                    value_339 = value_338
                    value_340 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_331, value_332, value_333, value_339, True)
                    value_341 = value_340
                    return value_341
                value_342 = value_319()
                local_t2p_l124_90f030d837_342 = value_342
                value_344 = local_t2p_l124_90f030d837_342
                value_345 = "sort"
                value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                value_347 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_344, value_346, True)
                local_t2p_l125_dfc203f750_347 = value_347
                value_349 = local_t2p_l124_90f030d837_342
                value_350 = local_t2p_l125_dfc203f750_347
                value_351 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_349, value_350, True)
                local_t2p_l126_a538c967b7_351 = value_351
                value_353 = local_t2p_l126_a538c967b7_351
                value_354 = local_t2p_l124_90f030d837_342
                value_355 = local_t2p_l125_dfc203f750_347
                value_356 = _Vector([], 0)
                local_t2p_l127_ca7e0756c7_356 = _Cell(value_356)
                value_358 = local_t2p_l127_ca7e0756c7_356
                value_359 = value_358
                value_360 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_353, value_354, value_355, value_359, True)
                value_361 = value_360
                value_362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_318, value_361, True)
                value_363 = local_t2p_l98_fb80d8a83a_160
                value_364 = _Vector([], 0)
                local_t2p_l128_3a025aedb1_364 = _Cell(value_364)
                value_366 = local_t2p_l128_3a025aedb1_364
                value_367 = value_366
                value_368 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_367, True)
                value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_363, value_368, True)
                value_370 = local_t2p_l97_710aa6b62f_158
                value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370, True)
                value_372 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_371, True)
                local_t2p_l129_56603719a4_372 = value_372
                value_374 = local_t2p_l129_56603719a4_372
                value_375 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_374, 0.0, True)
                local_t2p_l130_57da4bd172_375 = value_375
                value_377 = None
                try:
                    try:
                        def value_379():
                            nonlocal local_t2p_l130_57da4bd172_375, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                            while True:
                                value_380 = local_t2p_l130_57da4bd172_375
                                value_381 = value_380 >= 0.0
                                value_382 = value_381
                                if not value_382:
                                    break
                                try:
                                    value_383 = local_t2p_l129_56603719a4_372
                                    value_384 = local_t2p_l130_57da4bd172_375
                                    value_385 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_383, value_384, True)
                                    value_386 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_385, True)
                                    local_t2p_l131_8161343142_386 = value_386
                                    value_388 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                                    local_t2p_l132_5f21fb8a24_388 = value_388
                                    value_390 = local_t2p_l132_5f21fb8a24_388
                                    def value_391():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_391()
                                        return _Function(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8, invoke, clone, state._function_code(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8), (state, ))
                                    value_392 = value_391()
                                    value_393 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:6138", "canonicalKey", 2.0, "function canonicalKey(value, seen) {\n    if (value === null)\n        return \"z\";\n    const type = typeof value;\n    if (type !== \"object\") {\n        if (type === \"number\" && Number.isNaN(value))\n            return null;\n        const raw = String(value);\n        return `${type[0]}${raw.length}:${raw}`;\n    }\n    if (seen.has(value))\n        return null;\n    seen.add(value);\n    try {\n        if (Array.isArray(value)) {\n            const parts = [];\n            for (const item of value) {\n                const key = canonicalKey(item, seen);\n                if (key === null)\n                    return null;\n                parts.push(key);\n            }\n            return `a${parts.length}:[${parts.join(\",\")}]`;\n        }\n        const keys = Object.keys(value).sort();\n        const parts = [];\n        for (const k of keys) {\n            const key = canonicalKey(value[k], seen);\n            if (key === null)\n                return null;\n            parts.push(`${k.length}:${k}=${key}`);\n        }\n        return `o${parts.length}:{${parts.join(\",\")}}`;\n    }\n    finally {\n        seen.delete(value);\n    }\n}", True, True, value_392, True)
                                    value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_395 = local_t2p_l79_e582939d8a_3
                                    value_396 = local_t2p_l131_8161343142_386
                                    value_397 = value_396
                                    value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_397,))
                                    value_399 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_395, value_398, True)
                                    value_400 = _Cell(value_399)
                                    value_401 = local_t2p_l80_57d75c6e32_4
                                    value_402 = _Cell(value_401)
                                    value_403 = _Vector([value_400, value_402], 2)
                                    local_t2p_l133_93c8fd8dd5_403 = _Cell(value_403)
                                    value_405 = local_t2p_l133_93c8fd8dd5_403
                                    value_406 = value_405
                                    value_407 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_393, value_394, value_406, "canonicalKey", True, True)
                                    value_408 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_390, value_407, True)
                                    value_409 = local_t2p_l132_5f21fb8a24_388
                                    value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409, True)
                                    value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    value_412 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_410, value_411, True)
                                    value_413 = value_412
                                    value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_413,))
                                    value_415 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_414, True)
                                    if value_415:
                                        value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        raise _Return(value_416)
                                    else:
                                        pass
                                    value_417 = local_t2p_l98_fb80d8a83a_160
                                    value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417, True)
                                    local_t2p_l134_a802cd0be7_418 = value_418
                                    value_420 = local_t2p_l134_a802cd0be7_418
                                    value_421 = "push"
                                    value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_421,))
                                    value_423 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_420, value_422, True)
                                    local_t2p_l135_096085a258_423 = value_423
                                    value_425 = local_t2p_l134_a802cd0be7_418
                                    value_426 = local_t2p_l135_096085a258_423
                                    value_427 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_425, value_426, True)
                                    local_t2p_l136_ae846fa7aa_427 = value_427
                                    value_429 = local_t2p_l136_ae846fa7aa_427
                                    value_430 = local_t2p_l134_a802cd0be7_418
                                    value_431 = local_t2p_l135_096085a258_423
                                    value_432 = ""
                                    value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
                                    value_434 = local_t2p_l131_8161343142_386
                                    value_435 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_434, True)
                                    value_436 = value_435
                                    value_437 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_436,))
                                    value_438 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_437, True)
                                    value_439 = ":"
                                    value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                                    value_441 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_438, value_440, True)
                                    value_442 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_433, value_441, True)
                                    value_443 = local_t2p_l131_8161343142_386
                                    value_444 = value_443
                                    value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_444,))
                                    value_446 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_445, True)
                                    value_447 = "="
                                    value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_447,))
                                    value_449 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_446, value_448, True)
                                    value_450 = local_t2p_l132_5f21fb8a24_388
                                    value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450, True)
                                    value_452 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_451, True)
                                    value_453 = ""
                                    value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_453,))
                                    value_455 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_452, value_454, True)
                                    value_456 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_449, value_455, True)
                                    value_457 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_442, value_456, True)
                                    value_458 = _Cell(value_457)
                                    value_459 = _Vector([value_458], 1)
                                    local_t2p_l137_81d478ef98_459 = _Cell(value_459)
                                    value_461 = local_t2p_l137_81d478ef98_459
                                    value_462 = value_461
                                    value_463 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_429, value_430, value_431, value_462, True)
                                    value_464 = value_463
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_465 = local_t2p_l129_56603719a4_372
                                    value_466 = local_t2p_l130_57da4bd172_375
                                    value_467 = value_466 + 1.0
                                    value_468 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_465, value_467, True)
                                    local_t2p_l130_57da4bd172_375 = value_468
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_379()
                    except _Thrown as value_378:
                        if value_378.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l138_ca7e7b6362_468 = _Cell(value_378.value)
                            value_470 = None
                            try:
                                try:
                                    def value_472():
                                        nonlocal local_t2p_l130_57da4bd172_375, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                                        value_473 = local_t2p_l129_56603719a4_372
                                        value_474 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_473, True)
                                    value_472()
                                except _Thrown as value_471:
                                    if value_471.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l139_5521bc3a57_474 = _Cell(value_471.value)
                                    else:
                                        raise
                            except BaseException as value_471:
                                value_470 = value_471
                            if not isinstance(value_470, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_470):
                                        pass
                                except BaseException as value_471:
                                    value_470 = value_471
                            if value_470 is not None:
                                raise value_470
                            value_476 = local_t2p_l138_ca7e7b6362_468._value if not local_t2p_l138_ca7e7b6362_468._state else local_t2p_l138_ca7e7b6362_468.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_476, True)
                        else:
                            raise
                except BaseException as value_378:
                    value_377 = value_378
                if not isinstance(value_377, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_377):
                            def value_477():
                                nonlocal local_t2p_l130_57da4bd172_375, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4
                                value_478 = local_t2p_l129_56603719a4_372
                                value_479 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_478, True)
                            value_477()
                    except BaseException as value_378:
                        value_377 = value_378
                if value_377 is not None:
                    raise value_377
                value_480 = "o"
                value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_480,))
                value_482 = local_t2p_l98_fb80d8a83a_160
                value_483 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_482, True)
                value_484 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_483, "length", True)
                value_485 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_484, True)
                value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_481, value_485, True)
                value_487 = ":{"
                value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_487,))
                value_489 = local_t2p_l98_fb80d8a83a_160
                value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489, True)
                local_t2p_l140_e536a2cffc_490 = value_490
                value_492 = local_t2p_l140_e536a2cffc_490
                value_493 = "join"
                value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                value_495 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_492, value_494, True)
                local_t2p_l141_870182163f_495 = value_495
                value_497 = local_t2p_l140_e536a2cffc_490
                value_498 = local_t2p_l141_870182163f_495
                value_499 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_497, value_498, True)
                local_t2p_l142_7614050236_499 = value_499
                value_501 = local_t2p_l142_7614050236_499
                value_502 = local_t2p_l140_e536a2cffc_490
                value_503 = local_t2p_l141_870182163f_495
                value_504 = ","
                value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_504,))
                value_506 = _Cell(value_505)
                value_507 = _Vector([value_506], 1)
                local_t2p_l143_6d81c35155_507 = _Cell(value_507)
                value_509 = local_t2p_l143_6d81c35155_507
                value_510 = value_509
                value_511 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_501, value_502, value_503, value_510, True)
                value_512 = value_511
                value_513 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_512, True)
                value_514 = "}"
                value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_513, value_515, True)
                value_517 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_488, value_516, True)
                value_518 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_486, value_517, True)
                raise _Return(value_518)
            except _Thrown as value_157:
                raise
        except BaseException as value_157:
            value_156 = value_157
        if not isinstance(value_156, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_156):
                    value_519 = local_t2p_l80_57d75c6e32_4
                    local_t2p_l144_afba9a0f90_519 = value_519
                    value_521 = local_t2p_l144_afba9a0f90_519
                    value_522 = "delete"
                    value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_522,))
                    value_524 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_521, value_523, True)
                    local_t2p_l145_0cd52f4c23_524 = value_524
                    value_526 = local_t2p_l144_afba9a0f90_519
                    value_527 = local_t2p_l145_0cd52f4c23_524
                    value_528 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_526, value_527, True)
                    local_t2p_l146_e0c98ecf34_528 = value_528
                    value_530 = local_t2p_l146_e0c98ecf34_528
                    value_531 = local_t2p_l144_afba9a0f90_519
                    value_532 = local_t2p_l145_0cd52f4c23_524
                    value_533 = local_t2p_l79_e582939d8a_3
                    value_534 = _Cell(value_533)
                    value_535 = _Vector([value_534], 1)
                    local_t2p_l147_f90dc91665_535 = _Cell(value_535)
                    value_537 = local_t2p_l147_f90dc91665_535
                    value_538 = value_537
                    value_539 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_530, value_531, value_532, value_538, True)
                    value_540 = value_539
            except BaseException as value_157:
                value_156 = value_157
        if value_156 is not None:
            raise value_156
        value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_541)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a = False
def fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a(state, local_t2p_l1165_8bd52573a1_0, local_t2p_l1166_b1b476dc6f_1, local_t2p_l1167_fd2efa5cf4_2, local_t2p_l1168_3f78e27409_3, local_t2p_l1169_09211bbcc4_4, local_t2p_l1170_35fe6f9258_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a"
    if not _by_value:
        local_t2p_l1165_8bd52573a1_0 = local_t2p_l1165_8bd52573a1_0._value if not local_t2p_l1165_8bd52573a1_0._state else local_t2p_l1165_8bd52573a1_0.get()
        local_t2p_l1169_09211bbcc4_4 = local_t2p_l1169_09211bbcc4_4._value if not local_t2p_l1169_09211bbcc4_4._state else local_t2p_l1169_09211bbcc4_4.get()
        local_t2p_l1170_35fe6f9258_5 = local_t2p_l1170_35fe6f9258_5._value if not local_t2p_l1170_35fe6f9258_5._state else local_t2p_l1170_35fe6f9258_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a = True
    try:
        value_7 = local_t2p_l1170_35fe6f9258_5
        value_8 = local_t2p_l1165_8bd52573a1_0
        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_7, value_8, "Lt", True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l1169_09211bbcc4_4
            value_13 = value_14
        else:
            value_15 = local_t2p_l1169_09211bbcc4_4
            local_t2p_l1171_ea6239606a_15 = value_15
            value_17 = local_t2p_l1171_ea6239606a_15
            value_18 = "optional"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
            local_t2p_l1172_1d2f792765_20 = value_20
            value_22 = local_t2p_l1171_ea6239606a_15
            value_23 = local_t2p_l1172_1d2f792765_20
            value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
            local_t2p_l1173_1088a66643_24 = value_24
            value_26 = local_t2p_l1173_1088a66643_24
            value_27 = local_t2p_l1171_ea6239606a_15
            value_28 = local_t2p_l1172_1d2f792765_20
            value_29 = _Vector([], 0)
            local_t2p_l1174_300cd6e339_29 = _Cell(value_29)
            value_31 = local_t2p_l1174_300cd6e339_29
            value_32 = value_31
            value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_32, True)
            value_34 = value_33
            value_13 = value_34
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2864c31520 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2864c31520(state, local_t2p_l1180_69ee3a64e9_0, local_t2p_l1181_a60fc97425_1, local_t2p_l1182_251035fd7c_2, local_t2p_l1183_8fe28f77ba_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2864c31520"
    if not _by_value:
        local_t2p_l1180_69ee3a64e9_0 = local_t2p_l1180_69ee3a64e9_0._value if not local_t2p_l1180_69ee3a64e9_0._state else local_t2p_l1180_69ee3a64e9_0.get()
        local_t2p_l1181_a60fc97425_1 = local_t2p_l1181_a60fc97425_1._value if not local_t2p_l1181_a60fc97425_1._state else local_t2p_l1181_a60fc97425_1.get()
        local_t2p_l1183_8fe28f77ba_3 = local_t2p_l1183_8fe28f77ba_3._value if not local_t2p_l1183_8fe28f77ba_3._state else local_t2p_l1183_8fe28f77ba_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2864c31520, unit_025fc604b542, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2864c31520:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_5 as unit_025fc604b542
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2864c31520 = True
    try:
        value_5 = local_t2p_l1181_a60fc97425_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1183_8fe28f77ba_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1180_69ee3a64e9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1183_8fe28f77ba_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_9941937674(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640(state, local_t2p_l1453_f235627b99_0, local_t2p_l1454_ea662182fb_1, local_t2p_l1455_12aa55b642_2, local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640"
    if not _by_value:
        local_t2p_l1453_f235627b99_0 = local_t2p_l1453_f235627b99_0._value if not local_t2p_l1453_f235627b99_0._state else local_t2p_l1453_f235627b99_0.get()
        local_t2p_l1457_fed9838c88_4 = local_t2p_l1457_fed9838c88_4._value if not local_t2p_l1457_fed9838c88_4._state else local_t2p_l1457_fed9838c88_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640, unit_73e301235121, unit_978244ecfe9e, unit_a30dd35574e2, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198", "convertSchema", 2.0, "function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l1457_fed9838c88_4
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1453_f235627b99_0
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l1458_85e10000f8_14 = _Cell(value_14)
        value_16 = local_t2p_l1458_85e10000f8_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_17, "convertSchema", True, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value
