# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d91a9847a795, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ac586e5649
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_2, True)
        local_t2p_l1_135d58562b_3 = value_3
        value_5 = local_t2p_l1_135d58562b_3
        value_6 = "_parse"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l2_2f5406a576_8 = value_8
        value_10 = local_t2p_l1_135d58562b_3
        value_11 = local_t2p_l2_2f5406a576_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l3_4724bf89c3_12 = value_12
        value_14 = local_t2p_l3_4724bf89c3_12
        value_15 = local_t2p_l1_135d58562b_3
        value_16 = local_t2p_l2_2f5406a576_8
        value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_17, "ZodRealError", "ZodRealError", True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l4_683efe3e44_20 = _Cell(value_20)
        value_22 = local_t2p_l4_683efe3e44_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_23, True)
        value_25 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_25, True)
        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_1b77ab1101
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28, True)
        local_t2p_l5_b0cb50bf84_29 = value_29
        value_31 = local_t2p_l5_b0cb50bf84_29
        value_32 = "_parseAsync"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l6_67104717c4_34 = value_34
        value_36 = local_t2p_l5_b0cb50bf84_29
        value_37 = local_t2p_l6_67104717c4_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l7_cf2c831fd4_38 = value_38
        value_40 = local_t2p_l7_cf2c831fd4_38
        value_41 = local_t2p_l5_b0cb50bf84_29
        value_42 = local_t2p_l6_67104717c4_34
        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_43, "ZodRealError", "ZodRealError", True)
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l8_73d7c64049_46 = _Cell(value_46)
        value_48 = local_t2p_l8_73d7c64049_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_49, True)
        value_51 = value_50
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_51, True)
        value_53 = state.global____npm_cache_packages_e149b34141797f1bdf_2dd7cb1bc2
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_54, True)
        local_t2p_l9_48b1474cb7_55 = value_55
        value_57 = local_t2p_l9_48b1474cb7_55
        value_58 = "_safeParse"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
        local_t2p_l10_bfb1783f2d_60 = value_60
        value_62 = local_t2p_l9_48b1474cb7_55
        value_63 = local_t2p_l10_bfb1783f2d_60
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
        local_t2p_l11_3de17e38ad_64 = value_64
        value_66 = local_t2p_l11_3de17e38ad_64
        value_67 = local_t2p_l9_48b1474cb7_55
        value_68 = local_t2p_l10_bfb1783f2d_60
        value_69 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_69 = value_69._value if not value_69._state else value_69.get()
        value_70 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_69, "ZodRealError", "ZodRealError", True)
        value_71 = _Cell(value_70)
        value_72 = _Vector([value_71], 1)
        local_t2p_l12_ce5cecb714_72 = _Cell(value_72)
        value_74 = local_t2p_l12_ce5cecb714_72
        value_75 = value_74
        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_75, True)
        value_77 = value_76
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_77, True)
        value_79 = state.global____npm_cache_packages_e149b34141797f1bdf_b3f76ff79b
        value_79 = value_79._value if not value_79._state else value_79.get()
        value_80 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_80 = value_80._value if not value_80._state else value_80.get()
        value_81 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_80, True)
        local_t2p_l13_7c5e0b83ce_81 = value_81
        value_83 = local_t2p_l13_7c5e0b83ce_81
        value_84 = "_safeParseAsync"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
        local_t2p_l14_1e0578a88a_86 = value_86
        value_88 = local_t2p_l13_7c5e0b83ce_81
        value_89 = local_t2p_l14_1e0578a88a_86
        value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
        local_t2p_l15_c11a0aeb31_90 = value_90
        value_92 = local_t2p_l15_c11a0aeb31_90
        value_93 = local_t2p_l13_7c5e0b83ce_81
        value_94 = local_t2p_l14_1e0578a88a_86
        value_95 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_95 = value_95._value if not value_95._state else value_95.get()
        value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_95, "ZodRealError", "ZodRealError", True)
        value_97 = _Cell(value_96)
        value_98 = _Vector([value_97], 1)
        local_t2p_l16_0ee134e0ea_98 = _Cell(value_98)
        value_100 = local_t2p_l16_0ee134e0ea_98
        value_101 = value_100
        value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_101, True)
        value_103 = value_102
        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_103, True)
        value_105 = state.global____npm_cache_packages_e149b34141797f1bdf_d7f5920820
        value_105 = value_105._value if not value_105._state else value_105.get()
        value_106 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_106 = value_106._value if not value_106._state else value_106.get()
        value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_106, True)
        local_t2p_l17_abcbcd630c_107 = value_107
        value_109 = local_t2p_l17_abcbcd630c_107
        value_110 = "_encode"
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_109, value_111, True)
        local_t2p_l18_8601e4b9fd_112 = value_112
        value_114 = local_t2p_l17_abcbcd630c_107
        value_115 = local_t2p_l18_8601e4b9fd_112
        value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_114, value_115, True)
        local_t2p_l19_4c1a73dcb3_116 = value_116
        value_118 = local_t2p_l19_4c1a73dcb3_116
        value_119 = local_t2p_l17_abcbcd630c_107
        value_120 = local_t2p_l18_8601e4b9fd_112
        value_121 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_121 = value_121._value if not value_121._state else value_121.get()
        value_122 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_121, "ZodRealError", "ZodRealError", True)
        value_123 = _Cell(value_122)
        value_124 = _Vector([value_123], 1)
        local_t2p_l20_414de710bd_124 = _Cell(value_124)
        value_126 = local_t2p_l20_414de710bd_124
        value_127 = value_126
        value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_118, value_119, value_120, value_127, True)
        value_129 = value_128
        value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_105, value_129, True)
        value_131 = state.global____npm_cache_packages_e149b34141797f1bdf_04045c50d9
        value_131 = value_131._value if not value_131._state else value_131.get()
        value_132 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_132 = value_132._value if not value_132._state else value_132.get()
        value_133 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_132, True)
        local_t2p_l21_5df930dc86_133 = value_133
        value_135 = local_t2p_l21_5df930dc86_133
        value_136 = "_decode"
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
        value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_135, value_137, True)
        local_t2p_l22_ac72df1520_138 = value_138
        value_140 = local_t2p_l21_5df930dc86_133
        value_141 = local_t2p_l22_ac72df1520_138
        value_142 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_140, value_141, True)
        local_t2p_l23_70c7383ef8_142 = value_142
        value_144 = local_t2p_l23_70c7383ef8_142
        value_145 = local_t2p_l21_5df930dc86_133
        value_146 = local_t2p_l22_ac72df1520_138
        value_147 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_147 = value_147._value if not value_147._state else value_147.get()
        value_148 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_147, "ZodRealError", "ZodRealError", True)
        value_149 = _Cell(value_148)
        value_150 = _Vector([value_149], 1)
        local_t2p_l24_80c640f929_150 = _Cell(value_150)
        value_152 = local_t2p_l24_80c640f929_150
        value_153 = value_152
        value_154 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_144, value_145, value_146, value_153, True)
        value_155 = value_154
        value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_155, True)
        value_157 = state.global____npm_cache_packages_e149b34141797f1bdf_688a176f7f
        value_157 = value_157._value if not value_157._state else value_157.get()
        value_158 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_158 = value_158._value if not value_158._state else value_158.get()
        value_159 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_158, True)
        local_t2p_l25_e68f9c066f_159 = value_159
        value_161 = local_t2p_l25_e68f9c066f_159
        value_162 = "_encodeAsync"
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
        value_164 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_161, value_163, True)
        local_t2p_l26_3953cfda15_164 = value_164
        value_166 = local_t2p_l25_e68f9c066f_159
        value_167 = local_t2p_l26_3953cfda15_164
        value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_166, value_167, True)
        local_t2p_l27_bbe1d21ecf_168 = value_168
        value_170 = local_t2p_l27_bbe1d21ecf_168
        value_171 = local_t2p_l25_e68f9c066f_159
        value_172 = local_t2p_l26_3953cfda15_164
        value_173 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_173 = value_173._value if not value_173._state else value_173.get()
        value_174 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_173, "ZodRealError", "ZodRealError", True)
        value_175 = _Cell(value_174)
        value_176 = _Vector([value_175], 1)
        local_t2p_l28_fa5f01525c_176 = _Cell(value_176)
        value_178 = local_t2p_l28_fa5f01525c_176
        value_179 = value_178
        value_180 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_170, value_171, value_172, value_179, True)
        value_181 = value_180
        value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_157, value_181, True)
        value_183 = state.global____npm_cache_packages_e149b34141797f1bdf_d51884f989
        value_183 = value_183._value if not value_183._state else value_183.get()
        value_184 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_184 = value_184._value if not value_184._state else value_184.get()
        value_185 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_184, True)
        local_t2p_l29_4c5d1997b2_185 = value_185
        value_187 = local_t2p_l29_4c5d1997b2_185
        value_188 = "_decodeAsync"
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
        value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_187, value_189, True)
        local_t2p_l30_f4b3324412_190 = value_190
        value_192 = local_t2p_l29_4c5d1997b2_185
        value_193 = local_t2p_l30_f4b3324412_190
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_192, value_193, True)
        local_t2p_l31_c45a39a612_194 = value_194
        value_196 = local_t2p_l31_c45a39a612_194
        value_197 = local_t2p_l29_4c5d1997b2_185
        value_198 = local_t2p_l30_f4b3324412_190
        value_199 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_199 = value_199._value if not value_199._state else value_199.get()
        value_200 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_199, "ZodRealError", "ZodRealError", True)
        value_201 = _Cell(value_200)
        value_202 = _Vector([value_201], 1)
        local_t2p_l32_adacdc6612_202 = _Cell(value_202)
        value_204 = local_t2p_l32_adacdc6612_202
        value_205 = value_204
        value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_196, value_197, value_198, value_205, True)
        value_207 = value_206
        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_207, True)
        value_209 = state.global____npm_cache_packages_e149b34141797f1bdf_2fb4dae707
        value_209 = value_209._value if not value_209._state else value_209.get()
        value_210 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_210 = value_210._value if not value_210._state else value_210.get()
        value_211 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_210, True)
        local_t2p_l33_2273933e52_211 = value_211
        value_213 = local_t2p_l33_2273933e52_211
        value_214 = "_safeEncode"
        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
        value_216 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_213, value_215, True)
        local_t2p_l34_ff37ecc8ca_216 = value_216
        value_218 = local_t2p_l33_2273933e52_211
        value_219 = local_t2p_l34_ff37ecc8ca_216
        value_220 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_218, value_219, True)
        local_t2p_l35_b2aa569bbd_220 = value_220
        value_222 = local_t2p_l35_b2aa569bbd_220
        value_223 = local_t2p_l33_2273933e52_211
        value_224 = local_t2p_l34_ff37ecc8ca_216
        value_225 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_225 = value_225._value if not value_225._state else value_225.get()
        value_226 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_225, "ZodRealError", "ZodRealError", True)
        value_227 = _Cell(value_226)
        value_228 = _Vector([value_227], 1)
        local_t2p_l36_817f2a98e4_228 = _Cell(value_228)
        value_230 = local_t2p_l36_817f2a98e4_228
        value_231 = value_230
        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_222, value_223, value_224, value_231, True)
        value_233 = value_232
        value_234 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_233, True)
        value_235 = state.global____npm_cache_packages_e149b34141797f1bdf_64db6a5ac4
        value_235 = value_235._value if not value_235._state else value_235.get()
        value_236 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_236 = value_236._value if not value_236._state else value_236.get()
        value_237 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_236, True)
        local_t2p_l37_91a9f6584d_237 = value_237
        value_239 = local_t2p_l37_91a9f6584d_237
        value_240 = "_safeDecode"
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
        value_242 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_239, value_241, True)
        local_t2p_l38_1ba6fabe56_242 = value_242
        value_244 = local_t2p_l37_91a9f6584d_237
        value_245 = local_t2p_l38_1ba6fabe56_242
        value_246 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_244, value_245, True)
        local_t2p_l39_f5e4bdac94_246 = value_246
        value_248 = local_t2p_l39_f5e4bdac94_246
        value_249 = local_t2p_l37_91a9f6584d_237
        value_250 = local_t2p_l38_1ba6fabe56_242
        value_251 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_251 = value_251._value if not value_251._state else value_251.get()
        value_252 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_251, "ZodRealError", "ZodRealError", True)
        value_253 = _Cell(value_252)
        value_254 = _Vector([value_253], 1)
        local_t2p_l40_8779ef86a9_254 = _Cell(value_254)
        value_256 = local_t2p_l40_8779ef86a9_254
        value_257 = value_256
        value_258 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_248, value_249, value_250, value_257, True)
        value_259 = value_258
        value_260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_235, value_259, True)
        value_261 = state.global____npm_cache_packages_e149b34141797f1bdf_05d45a198d
        value_261 = value_261._value if not value_261._state else value_261.get()
        value_262 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_262 = value_262._value if not value_262._state else value_262.get()
        value_263 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_262, True)
        local_t2p_l41_2e65edf862_263 = value_263
        value_265 = local_t2p_l41_2e65edf862_263
        value_266 = "_safeEncodeAsync"
        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
        value_268 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_265, value_267, True)
        local_t2p_l42_cf6373f4d7_268 = value_268
        value_270 = local_t2p_l41_2e65edf862_263
        value_271 = local_t2p_l42_cf6373f4d7_268
        value_272 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_270, value_271, True)
        local_t2p_l43_afdf41e8b9_272 = value_272
        value_274 = local_t2p_l43_afdf41e8b9_272
        value_275 = local_t2p_l41_2e65edf862_263
        value_276 = local_t2p_l42_cf6373f4d7_268
        value_277 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_277 = value_277._value if not value_277._state else value_277.get()
        value_278 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_277, "ZodRealError", "ZodRealError", True)
        value_279 = _Cell(value_278)
        value_280 = _Vector([value_279], 1)
        local_t2p_l44_98e87f3811_280 = _Cell(value_280)
        value_282 = local_t2p_l44_98e87f3811_280
        value_283 = value_282
        value_284 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_274, value_275, value_276, value_283, True)
        value_285 = value_284
        value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_261, value_285, True)
        value_287 = state.global____npm_cache_packages_e149b34141797f1bdf_8b04d1e5d8
        value_287 = value_287._value if not value_287._state else value_287.get()
        value_288 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_288 = value_288._value if not value_288._state else value_288.get()
        value_289 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_288, True)
        local_t2p_l45_43479e4ff3_289 = value_289
        value_291 = local_t2p_l45_43479e4ff3_289
        value_292 = "_safeDecodeAsync"
        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
        value_294 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_291, value_293, True)
        local_t2p_l46_1d7e83e9bb_294 = value_294
        value_296 = local_t2p_l45_43479e4ff3_289
        value_297 = local_t2p_l46_1d7e83e9bb_294
        value_298 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_296, value_297, True)
        local_t2p_l47_e24738c294_298 = value_298
        value_300 = local_t2p_l47_e24738c294_298
        value_301 = local_t2p_l45_43479e4ff3_289
        value_302 = local_t2p_l46_1d7e83e9bb_294
        value_303 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_303 = value_303._value if not value_303._state else value_303.get()
        value_304 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_303, "ZodRealError", "ZodRealError", True)
        value_305 = _Cell(value_304)
        value_306 = _Vector([value_305], 1)
        local_t2p_l48_6e13c3f6c3_306 = _Cell(value_306)
        value_308 = local_t2p_l48_6e13c3f6c3_306
        value_309 = value_308
        value_310 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_300, value_301, value_302, value_309, True)
        value_311 = value_310
        value_312 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_287, value_311, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f, unit_6b5c5ea96b87, unit_d91a9847a795
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l49_dfa465f779_7 = _Cell(value_7)
        value_9 = local_t2p_l49_dfa465f779_7
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071 = False
def fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_484e0f8071 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a = False
def fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_680f33f644(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_680f33f644, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_680f33f644), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "parse", value_1, "parse_99", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325(state)
            def clone():
                return value_7()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "parseAsync", value_6, "parseAsync_163", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_29463677f6(state)
            def clone():
                return value_12()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_29463677f6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_29463677f6), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "safeParse", value_11, "safeParse_237", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_275288a96a(state)
            def clone():
                return value_17()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_275288a96a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_275288a96a), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "safeParseAsync", value_16, "safeParseAsync_309", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853(state)
            def clone():
                return value_21()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "validate", "validate", "../core/index.js", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853(state)
            def clone():
                return value_25()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "validateAsync", "validateAsync", "../core/index.js", value_26, True)
        value_28 = _Cell(value_27)
        value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_29 = value_29._value if not value_29._state else value_29.get()
        def value_30():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce(state)
            def clone():
                return value_30()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce), (state, ))
        value_31 = value_30()
        value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "encode", value_29, "encode_470", value_31, True)
        value_33 = _Cell(value_32)
        value_34 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_34 = value_34._value if not value_34._state else value_34.get()
        def value_35():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9(state)
            def clone():
                return value_35()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9), (state, ))
        value_36 = value_35()
        value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "decode", value_34, "decode_536", value_36, True)
        value_38 = _Cell(value_37)
        value_39 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_39 = value_39._value if not value_39._state else value_39.get()
        def value_40():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768(state)
            def clone():
                return value_40()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768), (state, ))
        value_41 = value_40()
        value_42 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "encodeAsync", value_39, "encodeAsync_602", value_41, True)
        value_43 = _Cell(value_42)
        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_44 = value_44._value if not value_44._state else value_44.get()
        def value_45():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800(state)
            def clone():
                return value_45()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800), (state, ))
        value_46 = value_45()
        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "decodeAsync", value_44, "decodeAsync_678", value_46, True)
        value_48 = _Cell(value_47)
        value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_49 = value_49._value if not value_49._state else value_49.get()
        def value_50():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_78c9915003(state)
            def clone():
                return value_50()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_78c9915003, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_78c9915003), (state, ))
        value_51 = value_50()
        value_52 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "safeEncode", value_49, "safeEncode_754", value_51, True)
        value_53 = _Cell(value_52)
        value_54 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_54 = value_54._value if not value_54._state else value_54.get()
        def value_55():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6(state)
            def clone():
                return value_55()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6), (state, ))
        value_56 = value_55()
        value_57 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "safeDecode", value_54, "safeDecode_828", value_56, True)
        value_58 = _Cell(value_57)
        value_59 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_59 = value_59._value if not value_59._state else value_59.get()
        def value_60():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf(state)
            def clone():
                return value_60()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf), (state, ))
        value_61 = value_60()
        value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "safeEncodeAsync", value_59, "safeEncodeAsync_902", value_61, True)
        value_63 = _Cell(value_62)
        value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_64 = value_64._value if not value_64._state else value_64.get()
        def value_65():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e(state)
            def clone():
                return value_65()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e), (state, ))
        value_66 = value_65()
        value_67 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "safeDecodeAsync", value_64, "safeDecodeAsync_986", value_66, True)
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_5, value_10, value_15, value_20, value_24, value_28, value_33, value_38, value_43, value_48, value_53, value_58, value_63, value_68], 14)
        local_t2p_l50_a93244f920_69 = _Cell(value_69)
        value_71 = local_t2p_l50_a93244f920_69
        return value_71
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285 = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ZodRealError", "./errors.js", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l51_495981ac44_5 = _Cell(value_5)
        value_7 = local_t2p_l51_495981ac44_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853 = False
def fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_41b1b8f853 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657, unit_d91a9847a795
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657:
        from pcc_npm_zod.units.v4.classic import errors_597d1f3f0f as unit_d91a9847a795
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc3454a657 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_05a38b9c1a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_05a38b9c1a"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_680f33f644(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_680f33f644"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ac586e5649
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4cfc57325"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1b77ab1101
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_29463677f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29463677f6"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2dd7cb1bc2
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_275288a96a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_275288a96a"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b3f76ff79b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a45d7683ce"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d7f5920820
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_633dc599c9"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_04045c50d9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b498cc2768"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_688a176f7f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b897c4b800"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d51884f989
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_78c9915003(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78c9915003"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2fb4dae707
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f02f3ae1b6"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64db6a5ac4
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e82756dfdf"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_05d45a198d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_93bdf4c36e"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8b04d1e5d8
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3b5005d77f), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e7e32cea27), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_86da4499d0
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cf06f0a48a), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5f90f94285), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed = False
def fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2a11a57ed = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parse", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed = False
def fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bca0e10fed = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parseAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8283c91258 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8283c91258(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8283c91258"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8283c91258, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8283c91258:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8283c91258 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeParse", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec097da052 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec097da052(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec097da052"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec097da052, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec097da052:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec097da052 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeParseAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30c396ac07 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "encode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c3def6604 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "decode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dba3b0492 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "encodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_727b884543 = False
def fn____npm_cache_packages_e149b34141797f1bdf_727b884543(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_727b884543"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_727b884543, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_727b884543:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_727b884543 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "decodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c61f2cb534 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeEncode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f03e78f639 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeDecode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09f82b20d5 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeEncodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e4f61a52 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeDecodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0377ea9114 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b58aec3993(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b58aec3993"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_0b942765c3(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
