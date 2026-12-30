# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ba0d72fe5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ba0d72fe5(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ba0d72fe5"
    if not _by_value:
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ba0d72fe5, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_c6a971e3d376, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ba0d72fe5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ba0d72fe5 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "target", True, True)
        local_t2p_l29_4c5d1997b2_5 = value_5
        value_7 = local_t2p_l29_4c5d1997b2_5
        value_8 = local_t2p_l28_fa5f01525c_3
        local_t2p_l30_f4b3324412_8 = value_8
        value_10 = local_t2p_l30_f4b3324412_8
        value_11 = value_10.tag
        value_12 = value_11 == 0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l30_f4b3324412_8
            value_15 = value_14.tag
            value_16 = value_15 == 1
            value_13 = value_16
        if value_13:
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_17 = value_18
        else:
            value_19 = local_t2p_l30_f4b3324412_8
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "target", True)
            value_17 = value_20
        value_21 = value_17
        local_t2p_l31_c45a39a612_21 = value_21
        value_23 = local_t2p_l31_c45a39a612_21
        value_24 = value_23.tag
        value_25 = value_24 == 0
        value_26 = value_25
        if not value_25:
            value_27 = local_t2p_l31_c45a39a612_21
            value_28 = value_27.tag
            value_29 = value_28 == 1
            value_26 = value_29
        if value_26:
            value_31 = "draft-2020-12"
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            value_30 = value_32
        else:
            value_33 = local_t2p_l31_c45a39a612_21
            value_30 = value_33
        value_34 = value_30
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_34, True)
        value_36 = local_t2p_l29_4c5d1997b2_5
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = "draft-4"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_37, value_39, True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_44 = "draft-04"
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            local_t2p_l32_adacdc6612_45 = value_45
            value_47 = local_t2p_l29_4c5d1997b2_5
            value_48 = local_t2p_l32_adacdc6612_45
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_47, value_48, True)
            value_50 = local_t2p_l32_adacdc6612_45
            value_51 = value_50
            value_52 = value_51
        else:
            pass
        value_53 = local_t2p_l29_4c5d1997b2_5
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        value_55 = "draft-7"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_54, value_56, True)
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        if value_60:
            value_61 = "draft-07"
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
            local_t2p_l33_2273933e52_62 = value_62
            value_64 = local_t2p_l29_4c5d1997b2_5
            value_65 = local_t2p_l33_2273933e52_62
            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_65, True)
            value_67 = local_t2p_l33_2273933e52_62
            value_68 = value_67
            value_69 = value_68
        else:
            pass
        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l34_ff37ecc8ca_70 = value_70
        value_72 = local_t2p_l34_ff37ecc8ca_70
        value_73 = local_t2p_l28_fa5f01525c_3
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "processors", True)
        local_t2p_l35_b2aa569bbd_74 = value_74
        value_76 = local_t2p_l35_b2aa569bbd_74
        value_77 = value_76.tag
        value_78 = value_77 == 0
        value_79 = value_78
        if not value_78:
            value_80 = local_t2p_l35_b2aa569bbd_74
            value_81 = value_80.tag
            value_82 = value_81 == 1
            value_79 = value_82
        if value_79:
            value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l36_817f2a98e4_84 = value_84
            value_86 = local_t2p_l36_817f2a98e4_84
            value_87 = value_86
            value_83 = value_87
        else:
            value_88 = local_t2p_l35_b2aa569bbd_74
            value_83 = value_88
        value_89 = value_83
        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "processors", value_89, True)
        value_91 = local_t2p_l34_ff37ecc8ca_70
        value_92 = local_t2p_l28_fa5f01525c_3
        local_t2p_l37_91a9f6584d_92 = value_92
        value_94 = local_t2p_l37_91a9f6584d_92
        value_95 = value_94.tag
        value_96 = value_95 == 0
        value_97 = value_96
        if not value_96:
            value_98 = local_t2p_l37_91a9f6584d_92
            value_99 = value_98.tag
            value_100 = value_99 == 1
            value_97 = value_100
        if value_97:
            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_101 = value_102
        else:
            value_103 = local_t2p_l37_91a9f6584d_92
            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "metadata", True)
            value_101 = value_104
        value_105 = value_101
        local_t2p_l38_1ba6fabe56_105 = value_105
        value_107 = local_t2p_l38_1ba6fabe56_105
        value_108 = value_107.tag
        value_109 = value_108 == 0
        value_110 = value_109
        if not value_109:
            value_111 = local_t2p_l38_1ba6fabe56_105
            value_112 = value_111.tag
            value_113 = value_112 == 1
            value_110 = value_113
        if value_110:
            value_115 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
            value_115 = value_115._value if not value_115._state else value_115.get()
            value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_115, "globalRegistry", "globalRegistry", True)
            value_114 = value_116
        else:
            value_117 = local_t2p_l38_1ba6fabe56_105
            value_114 = value_117
        value_118 = value_114
        value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_91, "metadataRegistry", value_118, True)
        value_120 = local_t2p_l34_ff37ecc8ca_70
        value_121 = local_t2p_l29_4c5d1997b2_5
        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
        value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_120, "target", value_122, True)
        value_124 = local_t2p_l34_ff37ecc8ca_70
        value_125 = local_t2p_l28_fa5f01525c_3
        local_t2p_l39_f5e4bdac94_125 = value_125
        value_127 = local_t2p_l39_f5e4bdac94_125
        value_128 = value_127.tag
        value_129 = value_128 == 0
        value_130 = value_129
        if not value_129:
            value_131 = local_t2p_l39_f5e4bdac94_125
            value_132 = value_131.tag
            value_133 = value_132 == 1
            value_130 = value_133
        if value_130:
            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_134 = value_135
        else:
            value_136 = local_t2p_l39_f5e4bdac94_125
            value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_136, "unrepresentable", True)
            value_134 = value_137
        value_138 = value_134
        local_t2p_l40_8779ef86a9_138 = value_138
        value_140 = local_t2p_l40_8779ef86a9_138
        value_141 = value_140.tag
        value_142 = value_141 == 0
        value_143 = value_142
        if not value_142:
            value_144 = local_t2p_l40_8779ef86a9_138
            value_145 = value_144.tag
            value_146 = value_145 == 1
            value_143 = value_146
        if value_143:
            value_148 = "throw"
            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
            value_147 = value_149
        else:
            value_150 = local_t2p_l40_8779ef86a9_138
            value_147 = value_150
        value_151 = value_147
        value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_124, "unrepresentable", value_151, True)
        value_153 = local_t2p_l34_ff37ecc8ca_70
        value_154 = local_t2p_l28_fa5f01525c_3
        local_t2p_l41_2e65edf862_154 = value_154
        value_156 = local_t2p_l41_2e65edf862_154
        value_157 = value_156.tag
        value_158 = value_157 == 0
        value_159 = value_158
        if not value_158:
            value_160 = local_t2p_l41_2e65edf862_154
            value_161 = value_160.tag
            value_162 = value_161 == 1
            value_159 = value_162
        if value_159:
            value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_163 = value_164
        else:
            value_165 = local_t2p_l41_2e65edf862_154
            value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_165, "override", True)
            value_163 = value_166
        value_167 = value_163
        local_t2p_l42_cf6373f4d7_167 = value_167
        value_169 = local_t2p_l42_cf6373f4d7_167
        value_170 = value_169.tag
        value_171 = value_170 == 0
        value_172 = value_171
        if not value_171:
            value_173 = local_t2p_l42_cf6373f4d7_167
            value_174 = value_173.tag
            value_175 = value_174 == 1
            value_172 = value_175
        if value_172:
            def value_177():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_177()
                return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e5525539e5), (state, ))
            value_178 = value_177()
            value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => { }", False, True, value_178, True)
            value_176 = value_179
        else:
            value_180 = local_t2p_l42_cf6373f4d7_167
            value_176 = value_180
        value_181 = value_176
        value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_153, "override", value_181, True)
        value_183 = local_t2p_l34_ff37ecc8ca_70
        value_184 = local_t2p_l28_fa5f01525c_3
        local_t2p_l43_afdf41e8b9_184 = value_184
        value_186 = local_t2p_l43_afdf41e8b9_184
        value_187 = value_186.tag
        value_188 = value_187 == 0
        value_189 = value_188
        if not value_188:
            value_190 = local_t2p_l43_afdf41e8b9_184
            value_191 = value_190.tag
            value_192 = value_191 == 1
            value_189 = value_192
        if value_189:
            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_193 = value_194
        else:
            value_195 = local_t2p_l43_afdf41e8b9_184
            value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "io", True)
            value_193 = value_196
        value_197 = value_193
        local_t2p_l44_98e87f3811_197 = value_197
        value_199 = local_t2p_l44_98e87f3811_197
        value_200 = value_199.tag
        value_201 = value_200 == 0
        value_202 = value_201
        if not value_201:
            value_203 = local_t2p_l44_98e87f3811_197
            value_204 = value_203.tag
            value_205 = value_204 == 1
            value_202 = value_205
        if value_202:
            value_207 = "output"
            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
            value_206 = value_208
        else:
            value_209 = local_t2p_l44_98e87f3811_197
            value_206 = value_209
        value_210 = value_206
        value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_183, "io", value_210, True)
        value_212 = local_t2p_l34_ff37ecc8ca_70
        value_213 = 0.0
        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_213,))
        value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_212, "counter", value_214, True)
        value_216 = local_t2p_l34_ff37ecc8ca_70
        value_217 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_218 = _Vector([], 0)
        local_t2p_l45_43479e4ff3_218 = _Cell(value_218)
        value_220 = local_t2p_l45_43479e4ff3_218
        value_221 = value_220
        value_222 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_217, value_221, True)
        value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_216, "seen", value_222, True)
        value_224 = local_t2p_l34_ff37ecc8ca_70
        value_225 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_226 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_224, "sharedDefsExtractedFor", value_225, True)
        value_227 = local_t2p_l34_ff37ecc8ca_70
        value_228 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_227, "sharedEmitDoneFor", value_228, True)
        value_230 = local_t2p_l34_ff37ecc8ca_70
        value_231 = local_t2p_l28_fa5f01525c_3
        local_t2p_l46_1d7e83e9bb_231 = value_231
        value_233 = local_t2p_l46_1d7e83e9bb_231
        value_234 = value_233.tag
        value_235 = value_234 == 0
        value_236 = value_235
        if not value_235:
            value_237 = local_t2p_l46_1d7e83e9bb_231
            value_238 = value_237.tag
            value_239 = value_238 == 1
            value_236 = value_239
        if value_236:
            value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_240 = value_241
        else:
            value_242 = local_t2p_l46_1d7e83e9bb_231
            value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_242, "cycles", True)
            value_240 = value_243
        value_244 = value_240
        local_t2p_l47_e24738c294_244 = value_244
        value_246 = local_t2p_l47_e24738c294_244
        value_247 = value_246.tag
        value_248 = value_247 == 0
        value_249 = value_248
        if not value_248:
            value_250 = local_t2p_l47_e24738c294_244
            value_251 = value_250.tag
            value_252 = value_251 == 1
            value_249 = value_252
        if value_249:
            value_254 = "ref"
            value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
            value_253 = value_255
        else:
            value_256 = local_t2p_l47_e24738c294_244
            value_253 = value_256
        value_257 = value_253
        value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_230, "cycles", value_257, True)
        value_259 = local_t2p_l34_ff37ecc8ca_70
        value_260 = local_t2p_l28_fa5f01525c_3
        local_t2p_l48_6e13c3f6c3_260 = value_260
        value_262 = local_t2p_l48_6e13c3f6c3_260
        value_263 = value_262.tag
        value_264 = value_263 == 0
        value_265 = value_264
        if not value_264:
            value_266 = local_t2p_l48_6e13c3f6c3_260
            value_267 = value_266.tag
            value_268 = value_267 == 1
            value_265 = value_268
        if value_265:
            value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_269 = value_270
        else:
            value_271 = local_t2p_l48_6e13c3f6c3_260
            value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_271, "reused", True)
            value_269 = value_272
        value_273 = value_269
        local_t2p_l49_dfa465f779_273 = value_273
        value_275 = local_t2p_l49_dfa465f779_273
        value_276 = value_275.tag
        value_277 = value_276 == 0
        value_278 = value_277
        if not value_277:
            value_279 = local_t2p_l49_dfa465f779_273
            value_280 = value_279.tag
            value_281 = value_280 == 1
            value_278 = value_281
        if value_278:
            value_283 = "inline"
            value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
            value_282 = value_284
        else:
            value_285 = local_t2p_l49_dfa465f779_273
            value_282 = value_285
        value_286 = value_282
        value_287 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_259, "reused", value_286, True)
        value_288 = local_t2p_l34_ff37ecc8ca_70
        value_289 = _Vector([], 0)
        local_t2p_l50_a93244f920_289 = _Cell(value_289)
        value_291 = local_t2p_l50_a93244f920_289
        value_292 = value_291
        value_293 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_292, True)
        value_294 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_288, "intersections", value_293, True)
        value_295 = local_t2p_l34_ff37ecc8ca_70
        value_296 = _Vector([], 0)
        local_t2p_l51_495981ac44_296 = _Cell(value_296)
        value_298 = local_t2p_l51_495981ac44_296
        value_299 = value_298
        value_300 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_299, True)
        value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_295, "deferred", value_300, True)
        value_302 = local_t2p_l34_ff37ecc8ca_70
        value_303 = local_t2p_l28_fa5f01525c_3
        local_t2p_l52_4223434bf1_303 = value_303
        value_305 = local_t2p_l52_4223434bf1_303
        value_306 = value_305.tag
        value_307 = value_306 == 0
        value_308 = value_307
        if not value_307:
            value_309 = local_t2p_l52_4223434bf1_303
            value_310 = value_309.tag
            value_311 = value_310 == 1
            value_308 = value_311
        if value_308:
            value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_312 = value_313
        else:
            value_314 = local_t2p_l52_4223434bf1_303
            value_315 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_314, "external", True)
            value_312 = value_315
        value_316 = value_312
        local_t2p_l53_5fc9cb59f5_316 = value_316
        value_318 = local_t2p_l53_5fc9cb59f5_316
        value_319 = value_318.tag
        value_320 = value_319 == 0
        value_321 = value_320
        if not value_320:
            value_322 = local_t2p_l53_5fc9cb59f5_316
            value_323 = value_322.tag
            value_324 = value_323 == 1
            value_321 = value_324
        if value_321:
            value_326 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_325 = value_326
        else:
            value_327 = local_t2p_l53_5fc9cb59f5_316
            value_325 = value_327
        value_328 = value_325
        value_329 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_302, "external", value_328, True)
        value_330 = local_t2p_l34_ff37ecc8ca_70
        value_331 = value_330
        return value_331
        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_332
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b = False
def fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, local_t2p_l749_43b5bcfde9_0, local_t2p_l750_a99328a5cb_1, local_t2p_l751_0ff01b33b6_2, local_t2p_l752_f592c34038_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b"
    if not _by_value:
        local_t2p_l749_43b5bcfde9_0 = local_t2p_l749_43b5bcfde9_0._value if not local_t2p_l749_43b5bcfde9_0._state else local_t2p_l749_43b5bcfde9_0.get()
        local_t2p_l750_a99328a5cb_1 = local_t2p_l750_a99328a5cb_1._value if not local_t2p_l750_a99328a5cb_1._state else local_t2p_l750_a99328a5cb_1.get()
        local_t2p_l752_f592c34038_3 = local_t2p_l752_f592c34038_3._value if not local_t2p_l752_f592c34038_3._state else local_t2p_l752_f592c34038_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, unit_51fda80c043a, unit_deb830e77966
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_6 as unit_deb830e77966
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b = True
    try:
        value_5 = local_t2p_l750_a99328a5cb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l752_f592c34038_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l749_43b5bcfde9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l752_f592c34038_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l752_f592c34038_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_13, 1.0, True)
        value_15 = unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_938f09747a = False
def fn____npm_cache_packages_e149b34141797f1bdf_938f09747a(state, local_t2p_l810_81e3dd0f30_0, local_t2p_l811_dbc73851c1_1, local_t2p_l812_8be75d12a9_2, local_t2p_l813_c80be2be52_3, local_t2p_l814_96e50a172b_4, local_t2p_l815_2b5c5f8886_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_938f09747a"
    if not _by_value:
        local_t2p_l810_81e3dd0f30_0 = local_t2p_l810_81e3dd0f30_0._value if not local_t2p_l810_81e3dd0f30_0._state else local_t2p_l810_81e3dd0f30_0.get()
        local_t2p_l811_dbc73851c1_1 = local_t2p_l811_dbc73851c1_1._value if not local_t2p_l811_dbc73851c1_1._state else local_t2p_l811_dbc73851c1_1.get()
        local_t2p_l812_8be75d12a9_2 = local_t2p_l812_8be75d12a9_2._value if not local_t2p_l812_8be75d12a9_2._state else local_t2p_l812_8be75d12a9_2.get()
        local_t2p_l813_c80be2be52_3 = local_t2p_l813_c80be2be52_3._value if not local_t2p_l813_c80be2be52_3._state else local_t2p_l813_c80be2be52_3.get()
        local_t2p_l815_2b5c5f8886_5 = local_t2p_l815_2b5c5f8886_5._value if not local_t2p_l815_2b5c5f8886_5._state else local_t2p_l815_2b5c5f8886_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_938f09747a, unit_51fda80c043a, unit_c6a7479416f5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_938f09747a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_938f09747a = True
    try:
        value_7 = local_t2p_l810_81e3dd0f30_0
        value_8 = local_t2p_l811_dbc73851c1_1
        value_9 = local_t2p_l815_2b5c5f8886_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l812_8be75d12a9_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l813_c80be2be52_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l815_2b5c5f8886_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d07217e474 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d07217e474(state, local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, local_t2p_l855_9448e4b991_2, local_t2p_l856_5b0935ece8_3, local_t2p_l857_d26d744a14_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d07217e474"
    if not _by_value:
        local_t2p_l853_a16b08583d_0 = local_t2p_l853_a16b08583d_0._value if not local_t2p_l853_a16b08583d_0._state else local_t2p_l853_a16b08583d_0.get()
        local_t2p_l857_d26d744a14_4 = local_t2p_l857_d26d744a14_4._value if not local_t2p_l857_d26d744a14_4._state else local_t2p_l857_d26d744a14_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d07217e474, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d07217e474:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d07217e474 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l858_b94bc366e1_6 = value_6
        value_8 = local_t2p_l858_b94bc366e1_6
        value_9 = "stringify"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l859_766004e18a_11 = value_11
        value_13 = local_t2p_l858_b94bc366e1_6
        value_14 = local_t2p_l859_766004e18a_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l860_be2c5d7a16_15 = value_15
        value_17 = local_t2p_l860_be2c5d7a16_15
        value_18 = local_t2p_l858_b94bc366e1_6
        value_19 = local_t2p_l859_766004e18a_11
        value_20 = local_t2p_l857_d26d744a14_4
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l861_4b34706d3a_22 = _Cell(value_22)
        value_24 = local_t2p_l861_4b34706d3a_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l862_a313879781_28 = value_28
        value_30 = local_t2p_l862_a313879781_28
        value_31 = "stringify"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l863_185c50f04b_33 = value_33
        value_35 = local_t2p_l862_a313879781_28
        value_36 = local_t2p_l863_185c50f04b_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l864_9b48ecaf9c_37 = value_37
        value_39 = local_t2p_l864_9b48ecaf9c_37
        value_40 = local_t2p_l862_a313879781_28
        value_41 = local_t2p_l863_185c50f04b_33
        value_42 = local_t2p_l853_a16b08583d_0
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l865_9958778c42_45 = _Cell(value_45)
        value_47 = local_t2p_l865_9958778c42_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_48, True)
        value_50 = value_49
        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_27, value_50, True)
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22(state, local_t2p_l866_cb98f1d38d_0, local_t2p_l867_d5f4830ac0_1, local_t2p_l868_2819ecb2dc_2, local_t2p_l869_068c6b426f_3, local_t2p_l870_1c97df3b8c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22"
    if not _by_value:
        local_t2p_l866_cb98f1d38d_0 = local_t2p_l866_cb98f1d38d_0._value if not local_t2p_l866_cb98f1d38d_0._state else local_t2p_l866_cb98f1d38d_0.get()
        local_t2p_l867_d5f4830ac0_1 = local_t2p_l867_d5f4830ac0_1._value if not local_t2p_l867_d5f4830ac0_1._state else local_t2p_l867_d5f4830ac0_1.get()
        local_t2p_l868_2819ecb2dc_2 = local_t2p_l868_2819ecb2dc_2._value if not local_t2p_l868_2819ecb2dc_2._state else local_t2p_l868_2819ecb2dc_2.get()
        local_t2p_l870_1c97df3b8c_4 = local_t2p_l870_1c97df3b8c_4._value if not local_t2p_l870_1c97df3b8c_4._state else local_t2p_l870_1c97df3b8c_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22 = True
    try:
        value_6 = local_t2p_l866_cb98f1d38d_0
        value_7 = local_t2p_l870_1c97df3b8c_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l867_d5f4830ac0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l868_2819ecb2dc_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l870_1c97df3b8c_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_d07217e474(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_199ea70827 = False
def fn____npm_cache_packages_e149b34141797f1bdf_199ea70827(state, local_t2p_l951_11288e5c97_0, local_t2p_l952_472874aa9d_1, local_t2p_l953_200146000a_2, local_t2p_l954_f29885f9c6_3, local_t2p_l955_ed4038ec66_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_199ea70827"
    if not _by_value:
        local_t2p_l951_11288e5c97_0 = local_t2p_l951_11288e5c97_0._value if not local_t2p_l951_11288e5c97_0._state else local_t2p_l951_11288e5c97_0.get()
        local_t2p_l955_ed4038ec66_4 = local_t2p_l955_ed4038ec66_4._value if not local_t2p_l955_ed4038ec66_4._state else local_t2p_l955_ed4038ec66_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_199ea70827, unit_3a82fba7b74a, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_199ea70827:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_199ea70827 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038, invoke, clone, state._function_code(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:13220", "foldObjects", 1.0, "function foldObjects(members) {\n    const objects = [];\n    for (const member of members) {\n        // A boolean subschema is legal JSON Schema and carries no keywords to fold.\n        if (typeof member !== \"object\" || member.type !== \"object\")\n            return null;\n        for (const key in member) {\n            if (!FOLDABLE_KEYS.has(key))\n                return null;\n        }\n        objects.push(member);\n    }\n    const properties = {};\n    const required = new Set();\n    for (const object of objects) {\n        for (const key in object.properties) {\n            // `in` would report a `__proto__` key as already present via the prototype chain and skip it.\n            if (Object.prototype.hasOwnProperty.call(properties, key))\n                continue;\n            // Every member constrains this key: the ones that declare it say how, and a `catchall` member constrains it too even though it does not name it. The key has to satisfy all of them, which is the same intersection one level down.\n            const parts = [];\n            for (const other of objects) {\n                const part = other.properties?.[key] ?? undeclaredConstraint(other);\n                if (part === null || part === undefined)\n                    continue;\n                if (!parts.some((seen) => JSON.stringify(seen) === JSON.stringify(part)))\n                    parts.push(part);\n            }\n            const merged = parts.length === 1\n                ? parts[0]\n                : (foldObjects(parts) ?? { allOf: parts });\n            assignProp(properties, key, merged);\n        }\n        for (const key of object.required ?? [])\n            required.add(key);\n    }\n    const folded = { type: \"object\", properties };\n    if (required.size)\n        folded.required = [...required];\n    // A key no member declares is rejected only when every member rejects it, so the fold is closed only when every member is. Otherwise it carries whatever the `catchall` members demand of such a key.\n    if (objects.every((object) => object.additionalProperties === false)) {\n        folded.additionalProperties = false;\n    }\n    else {\n        const constraints = [];\n        for (const object of objects) {\n            const constraint = undeclaredConstraint(object);\n            if (constraint && !constraints.some((seen) => JSON.stringify(seen) === JSON.stringify(constraint)))\n                constraints.push(constraint);\n        }\n        if (constraints.length === 1)\n            folded.additionalProperties = constraints[0];\n        else if (constraints.length > 1)\n            folded.additionalProperties = { allOf: constraints };\n    }\n    return folded;\n}", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _Vector([], 0)
        local_t2p_l956_b36f784e82_10 = _Cell(value_10)
        value_12 = local_t2p_l956_b36f784e82_10
        value_13 = local_t2p_l951_11288e5c97_0
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_12, value_14, True)
        value_16 = local_t2p_l956_b36f784e82_10._value if not local_t2p_l956_b36f784e82_10._state else local_t2p_l956_b36f784e82_10.get()
        value_17 = local_t2p_l955_ed4038ec66_4
        value_18 = value_16.capacity
        try:
            value_16.cells.append(_Cell(value_17))
            value_19 = len(value_16.cells)
            value_16.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
            if value_16.capacity != value_18:
                value_16.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_20 = local_t2p_l956_b36f784e82_10
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l957_c869e195b8_24 = _Cell(value_24)
        value_26 = local_t2p_l957_c869e195b8_24
        value_27 = value_26
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_27, "foldObjects", True, True)
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d = False
def fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d(state, local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1, local_t2p_l1097_e0f447ecb2_2, local_t2p_l1098_5d247c8d0c_3, local_t2p_l1099_8ad209721c_4, local_t2p_l1100_f951e1fb31_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d"
    if not _by_value:
        local_t2p_l1095_baf5403672_0 = local_t2p_l1095_baf5403672_0._value if not local_t2p_l1095_baf5403672_0._state else local_t2p_l1095_baf5403672_0.get()
        local_t2p_l1096_5d05e007d6_1 = local_t2p_l1096_5d05e007d6_1._value if not local_t2p_l1096_5d05e007d6_1._state else local_t2p_l1096_5d05e007d6_1.get()
        local_t2p_l1097_e0f447ecb2_2 = local_t2p_l1097_e0f447ecb2_2._value if not local_t2p_l1097_e0f447ecb2_2._state else local_t2p_l1097_e0f447ecb2_2.get()
        local_t2p_l1098_5d247c8d0c_3 = local_t2p_l1098_5d247c8d0c_3._value if not local_t2p_l1098_5d247c8d0c_3._state else local_t2p_l1098_5d247c8d0c_3.get()
        local_t2p_l1100_f951e1fb31_5 = local_t2p_l1100_f951e1fb31_5._value if not local_t2p_l1100_f951e1fb31_5._state else local_t2p_l1100_f951e1fb31_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d, unit_51fda80c043a, unit_c6a7479416f5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8cd6f190d = True
    try:
        value_7 = local_t2p_l1095_baf5403672_0
        value_8 = local_t2p_l1096_5d05e007d6_1
        value_9 = local_t2p_l1100_f951e1fb31_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1097_e0f447ecb2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1098_5d247c8d0c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1100_f951e1fb31_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value
