# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb = False
def fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb, unit_00eb3e0eb282, unit_232313f05355, unit_2b3d16df7014, unit_3fe9f79533a7, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_9afd73769868, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_npm_zod.units.v4.classic import iso_464b8f7965 as unit_3fe9f79533a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1155_4e1c5f6b6a_2 = value_2
        value_4 = local_t2p_l1155_4e1c5f6b6a_2
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_4, value_6, True)
        value_8 = local_t2p_l1155_4e1c5f6b6a_2
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9, True)
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_8, value_10, True)
        value_12 = local_t2p_l1155_4e1c5f6b6a_2
        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_13, True)
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "iso", value_14, True)
        value_16 = local_t2p_l1155_4e1c5f6b6a_2
        value_17 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_17, True)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_a5883a048e
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_21 = "$schema"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = "$ref"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = "$defs"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = _Cell(value_28)
        value_30 = "definitions"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = _Cell(value_31)
        value_33 = "$id"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = _Cell(value_34)
        value_36 = "id"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = _Cell(value_37)
        value_39 = "$comment"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = _Cell(value_40)
        value_42 = "$anchor"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = _Cell(value_43)
        value_45 = "$vocabulary"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = _Cell(value_46)
        value_48 = "$dynamicRef"
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = _Cell(value_49)
        value_51 = "$dynamicAnchor"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = _Cell(value_52)
        value_54 = "type"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = _Cell(value_55)
        value_57 = "enum"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = _Cell(value_58)
        value_60 = "const"
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
        value_62 = _Cell(value_61)
        value_63 = "anyOf"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = _Cell(value_64)
        value_66 = "oneOf"
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = _Cell(value_67)
        value_69 = "allOf"
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
        value_71 = _Cell(value_70)
        value_72 = "not"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = _Cell(value_73)
        value_75 = "properties"
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
        value_77 = _Cell(value_76)
        value_78 = "required"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = _Cell(value_79)
        value_81 = "additionalProperties"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = _Cell(value_82)
        value_84 = "patternProperties"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = _Cell(value_85)
        value_87 = "propertyNames"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = _Cell(value_88)
        value_90 = "minProperties"
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
        value_92 = _Cell(value_91)
        value_93 = "maxProperties"
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
        value_95 = _Cell(value_94)
        value_96 = "items"
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
        value_98 = _Cell(value_97)
        value_99 = "prefixItems"
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
        value_101 = _Cell(value_100)
        value_102 = "additionalItems"
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        value_104 = _Cell(value_103)
        value_105 = "minItems"
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        value_107 = _Cell(value_106)
        value_108 = "maxItems"
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
        value_110 = _Cell(value_109)
        value_111 = "uniqueItems"
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        value_113 = _Cell(value_112)
        value_114 = "contains"
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
        value_116 = _Cell(value_115)
        value_117 = "minContains"
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
        value_119 = _Cell(value_118)
        value_120 = "maxContains"
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        value_122 = _Cell(value_121)
        value_123 = "minLength"
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
        value_125 = _Cell(value_124)
        value_126 = "maxLength"
        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
        value_128 = _Cell(value_127)
        value_129 = "pattern"
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = _Cell(value_130)
        value_132 = "format"
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
        value_134 = _Cell(value_133)
        value_135 = "minimum"
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
        value_137 = _Cell(value_136)
        value_138 = "maximum"
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = _Cell(value_139)
        value_141 = "exclusiveMinimum"
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
        value_143 = _Cell(value_142)
        value_144 = "exclusiveMaximum"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        value_146 = _Cell(value_145)
        value_147 = "multipleOf"
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
        value_149 = _Cell(value_148)
        value_150 = "description"
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
        value_152 = _Cell(value_151)
        value_153 = "default"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = _Cell(value_154)
        value_156 = "contentEncoding"
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
        value_158 = _Cell(value_157)
        value_159 = "contentMediaType"
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
        value_161 = _Cell(value_160)
        value_162 = "contentSchema"
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
        value_164 = _Cell(value_163)
        value_165 = "unevaluatedItems"
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
        value_167 = _Cell(value_166)
        value_168 = "unevaluatedProperties"
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
        value_170 = _Cell(value_169)
        value_171 = "if"
        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
        value_173 = _Cell(value_172)
        value_174 = "then"
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
        value_176 = _Cell(value_175)
        value_177 = "else"
        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
        value_179 = _Cell(value_178)
        value_180 = "dependentSchemas"
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        value_182 = _Cell(value_181)
        value_183 = "dependentRequired"
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
        value_185 = _Cell(value_184)
        value_186 = "nullable"
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
        value_188 = _Cell(value_187)
        value_189 = "readOnly"
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
        value_191 = _Cell(value_190)
        value_192 = _Vector([value_23, value_26, value_29, value_32, value_35, value_38, value_41, value_44, value_47, value_50, value_53, value_56, value_59, value_62, value_65, value_68, value_71, value_74, value_77, value_80, value_83, value_86, value_89, value_92, value_95, value_98, value_101, value_104, value_107, value_110, value_113, value_116, value_119, value_122, value_125, value_128, value_131, value_134, value_137, value_140, value_143, value_146, value_149, value_152, value_155, value_158, value_161, value_164, value_167, value_170, value_173, value_176, value_179, value_182, value_185, value_188, value_191], 57)
        local_t2p_l1156_b2736ff5fa_192 = _Cell(value_192)
        value_194 = local_t2p_l1156_b2736ff5fa_192
        value_195 = value_194
        value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_195, True)
        value_197 = _Cell(value_196)
        value_198 = _Vector([value_197], 1)
        local_t2p_l1157_6c11c070c5_198 = _Cell(value_198)
        value_200 = local_t2p_l1157_6c11c070c5_198
        value_201 = value_200
        value_202 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_20, value_201, True)
        value_203 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_202, True)
        value_204 = state.global____npm_cache_packages_e149b34141797f1bdf_b4ee6cc531
        value_204 = value_204._value if not value_204._state else value_204.get()
        value_205 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_206 = "items"
        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
        value_208 = _Cell(value_207)
        value_209 = "prefixItems"
        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
        value_211 = _Cell(value_210)
        value_212 = "additionalItems"
        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
        value_214 = _Cell(value_213)
        value_215 = "additionalProperties"
        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
        value_217 = _Cell(value_216)
        value_218 = "contains"
        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
        value_220 = _Cell(value_219)
        value_221 = "propertyNames"
        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
        value_223 = _Cell(value_222)
        value_224 = "not"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = _Cell(value_225)
        value_227 = "if"
        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
        value_229 = _Cell(value_228)
        value_230 = "then"
        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
        value_232 = _Cell(value_231)
        value_233 = "else"
        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
        value_235 = _Cell(value_234)
        value_236 = "allOf"
        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
        value_238 = _Cell(value_237)
        value_239 = "anyOf"
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
        value_241 = _Cell(value_240)
        value_242 = "oneOf"
        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
        value_244 = _Cell(value_243)
        value_245 = "unevaluatedItems"
        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
        value_247 = _Cell(value_246)
        value_248 = "unevaluatedProperties"
        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
        value_250 = _Cell(value_249)
        value_251 = "contentSchema"
        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
        value_253 = _Cell(value_252)
        value_254 = _Vector([value_208, value_211, value_214, value_217, value_220, value_223, value_226, value_229, value_232, value_235, value_238, value_241, value_244, value_247, value_250, value_253], 16)
        local_t2p_l1158_8d21511e14_254 = _Cell(value_254)
        value_256 = local_t2p_l1158_8d21511e14_254
        value_257 = value_256
        value_258 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_257, True)
        value_259 = _Cell(value_258)
        value_260 = _Vector([value_259], 1)
        local_t2p_l1159_12f04476ea_260 = _Cell(value_260)
        value_262 = local_t2p_l1159_12f04476ea_260
        value_263 = value_262
        value_264 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_205, value_263, True)
        value_265 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_204, value_264, True)
        value_266 = state.global____npm_cache_packages_e149b34141797f1bdf_00bcc7a5ea
        value_266 = value_266._value if not value_266._state else value_266.get()
        value_267 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_268 = "properties"
        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
        value_270 = _Cell(value_269)
        value_271 = "patternProperties"
        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
        value_273 = _Cell(value_272)
        value_274 = "dependentSchemas"
        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
        value_276 = _Cell(value_275)
        value_277 = "dependencies"
        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
        value_279 = _Cell(value_278)
        value_280 = "$defs"
        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
        value_282 = _Cell(value_281)
        value_283 = "definitions"
        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
        value_285 = _Cell(value_284)
        value_286 = _Vector([value_270, value_273, value_276, value_279, value_282, value_285], 6)
        local_t2p_l1160_6c8c034605_286 = _Cell(value_286)
        value_288 = local_t2p_l1160_6c8c034605_286
        value_289 = value_288
        value_290 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_289, True)
        value_291 = _Cell(value_290)
        value_292 = _Vector([value_291], 1)
        local_t2p_l1161_eed74e8b28_292 = _Cell(value_292)
        value_294 = local_t2p_l1161_eed74e8b28_292
        value_295 = value_294
        value_296 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_267, value_295, True)
        value_297 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_266, value_296, True)
        value_298 = state.global____npm_cache_packages_e149b34141797f1bdf_975969788b
        value_298 = value_298._value if not value_298._state else value_298.get()
        value_299 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(?:[01]\\d|2[0-3]):[0-5]\\d:[0-5]\\d(?:\\.\\d+)?(?:Z|[+-](?:[01]\\d|2[0-3]):[0-5]\\d)$/", True)
        value_300 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_298, value_299, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f535226d27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f535226d27(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f535226d27"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f535226d27, unit_9afd73769868
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f535226d27:
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f535226d27 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_577441b9dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_577441b9dd(state, local_t2p_l1473_33b15d7068_0, local_t2p_l1474_7692a397d6_1, local_t2p_l1475_3ec11760ae_2, local_t2p_l1476_18da7eec56_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_577441b9dd"
    if not _by_value:
        local_t2p_l1473_33b15d7068_0 = local_t2p_l1473_33b15d7068_0._value if not local_t2p_l1473_33b15d7068_0._state else local_t2p_l1473_33b15d7068_0.get()
        local_t2p_l1474_7692a397d6_1 = local_t2p_l1474_7692a397d6_1._value if not local_t2p_l1474_7692a397d6_1._state else local_t2p_l1474_7692a397d6_1.get()
        local_t2p_l1476_18da7eec56_3 = local_t2p_l1476_18da7eec56_3._value if not local_t2p_l1476_18da7eec56_3._state else local_t2p_l1476_18da7eec56_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_577441b9dd, unit_0b7e5c425d07, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_577441b9dd:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_0 as unit_0b7e5c425d07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_577441b9dd = True
    try:
        value_5 = local_t2p_l1476_18da7eec56_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1473_33b15d7068_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1474_7692a397d6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1476_18da7eec56_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_0b7e5c425d07.fn____npm_cache_packages_e149b34141797f1bdf_dc4e53a34a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c = False
def fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c(state, local_t2p_l1555_c640b6518d_0, local_t2p_l1556_7a531d00b9_1, local_t2p_l1557_d39b357e03_2, local_t2p_l1558_54aa10e485_3, local_t2p_l1559_4bd30f882e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c"
    if not _by_value:
        local_t2p_l1555_c640b6518d_0 = local_t2p_l1555_c640b6518d_0._value if not local_t2p_l1555_c640b6518d_0._state else local_t2p_l1555_c640b6518d_0.get()
        local_t2p_l1556_7a531d00b9_1 = local_t2p_l1556_7a531d00b9_1._value if not local_t2p_l1556_7a531d00b9_1._state else local_t2p_l1556_7a531d00b9_1.get()
        local_t2p_l1557_d39b357e03_2 = local_t2p_l1557_d39b357e03_2._value if not local_t2p_l1557_d39b357e03_2._state else local_t2p_l1557_d39b357e03_2.get()
        local_t2p_l1559_4bd30f882e_4 = local_t2p_l1559_4bd30f882e_4._value if not local_t2p_l1559_4bd30f882e_4._state else local_t2p_l1559_4bd30f882e_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c, unit_51fda80c043a, unit_c6e5a6d30bd6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_c as unit_c6e5a6d30bd6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c = True
    try:
        value_6 = local_t2p_l1555_c640b6518d_0
        value_7 = local_t2p_l1559_4bd30f882e_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1556_7a531d00b9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1557_d39b357e03_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1559_4bd30f882e_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_c6e5a6d30bd6.fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
