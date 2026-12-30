# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce = False
def fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce = True
    try:
        value_6 = local_t2p_l5_b0cb50bf84_4
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_13 = _Vector([], 0)
            local_t2p_l7_cf2c831fd4_13 = _Cell(value_13)
            value_15 = local_t2p_l7_cf2c831fd4_13
            value_16 = value_15
            value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_12, value_16, True)
            value_11 = value_17
        else:
            value_18 = local_t2p_l6_67104717c4_6
            value_11 = value_18
        value_19 = value_11
        local_t2p_l8_73d7c64049_19 = value_19
        value_21 = local_t2p_l4_683efe3e44_3
        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = "function"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
            value_32 = "volatile config cannot contain functions"
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_34], 1)
            local_t2p_l9_48b1474cb7_35 = _Cell(value_35)
            value_37 = local_t2p_l9_48b1474cb7_35
            value_38 = value_37
            value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_31, value_38, True)
            raise _Thrown("_exception_e18b50ad06c684", value_39, True)
        else:
            pass
        value_40 = local_t2p_l4_683efe3e44_3
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_40, value_41, True)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        local_t2p_l10_bfb1783f2d_44 = value_44
        value_46 = local_t2p_l10_bfb1783f2d_44
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_49 = local_t2p_l10_bfb1783f2d_44
            value_48 = value_49
        else:
            value_50 = local_t2p_l4_683efe3e44_3
            value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_50, True)
            value_52 = value_51
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
            value_54 = "object"
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
            value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_53, value_55, True)
            value_57 = not (value_56)
            value_58 = value_57
            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
            value_48 = value_59
        value_60 = value_48
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
        if value_61:
            value_62 = local_t2p_l4_683efe3e44_3
            raise _Return(value_62)
        else:
            pass
        value_63 = local_t2p_l8_73d7c64049_19
        local_t2p_l11_3de17e38ad_63 = value_63
        value_65 = local_t2p_l11_3de17e38ad_63
        value_66 = "has"
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
        local_t2p_l12_ce5cecb714_68 = value_68
        value_70 = local_t2p_l11_3de17e38ad_63
        value_71 = local_t2p_l12_ce5cecb714_68
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
        local_t2p_l13_7c5e0b83ce_72 = value_72
        value_74 = local_t2p_l13_7c5e0b83ce_72
        value_75 = local_t2p_l11_3de17e38ad_63
        value_76 = local_t2p_l12_ce5cecb714_68
        value_77 = local_t2p_l4_683efe3e44_3
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_78], 1)
        local_t2p_l14_1e0578a88a_79 = _Cell(value_79)
        value_81 = local_t2p_l14_1e0578a88a_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_82, True)
        value_84 = value_83
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_86 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
            value_87 = "volatile config cannot contain cycles"
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
            value_89 = _Cell(value_88)
            value_90 = _Vector([value_89], 1)
            local_t2p_l15_c11a0aeb31_90 = _Cell(value_90)
            value_92 = local_t2p_l15_c11a0aeb31_90
            value_93 = value_92
            value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_86, value_93, True)
            raise _Thrown("_exception_e18b50ad06c684", value_94, True)
        else:
            pass
        value_95 = local_t2p_l8_73d7c64049_19
        local_t2p_l16_0ee134e0ea_95 = value_95
        value_97 = local_t2p_l16_0ee134e0ea_95
        value_98 = "add"
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
        value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_97, value_99, True)
        local_t2p_l17_abcbcd630c_100 = value_100
        value_102 = local_t2p_l16_0ee134e0ea_95
        value_103 = local_t2p_l17_abcbcd630c_100
        value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_102, value_103, True)
        local_t2p_l18_8601e4b9fd_104 = value_104
        value_106 = local_t2p_l18_8601e4b9fd_104
        value_107 = local_t2p_l16_0ee134e0ea_95
        value_108 = local_t2p_l17_abcbcd630c_100
        value_109 = local_t2p_l4_683efe3e44_3
        value_110 = _Cell(value_109)
        value_111 = _Vector([value_110], 1)
        local_t2p_l19_4c1a73dcb3_111 = _Cell(value_111)
        value_113 = local_t2p_l19_4c1a73dcb3_111
        value_114 = value_113
        value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_106, value_107, value_108, value_114, True)
        value_116 = value_115
        value_117 = None
        try:
            try:
                value_119 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                local_t2p_l20_414de710bd_119 = value_119
                value_121 = local_t2p_l20_414de710bd_119
                value_122 = "isArray"
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_121, value_123, True)
                local_t2p_l21_5df930dc86_124 = value_124
                value_126 = local_t2p_l20_414de710bd_119
                value_127 = local_t2p_l21_5df930dc86_124
                value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_126, value_127, True)
                local_t2p_l22_ac72df1520_128 = value_128
                value_130 = local_t2p_l22_ac72df1520_128
                value_131 = local_t2p_l20_414de710bd_119
                value_132 = local_t2p_l21_5df930dc86_124
                value_133 = local_t2p_l4_683efe3e44_3
                value_134 = _Cell(value_133)
                value_135 = _Vector([value_134], 1)
                local_t2p_l23_70c7383ef8_135 = _Cell(value_135)
                value_137 = local_t2p_l23_70c7383ef8_135
                value_138 = value_137
                value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_130, value_131, value_132, value_138, True)
                value_140 = value_139
                value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_140, True)
                if value_141:
                    value_142 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l24_80c640f929_142 = value_142
                    value_144 = local_t2p_l24_80c640f929_142
                    value_145 = "freeze"
                    value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                    value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_144, value_146, True)
                    local_t2p_l25_e68f9c066f_147 = value_147
                    value_149 = local_t2p_l24_80c640f929_142
                    value_150 = local_t2p_l25_e68f9c066f_147
                    value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_149, value_150, True)
                    local_t2p_l26_3953cfda15_151 = value_151
                    value_153 = local_t2p_l26_3953cfda15_151
                    value_154 = local_t2p_l24_80c640f929_142
                    value_155 = local_t2p_l25_e68f9c066f_147
                    def value_156():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        value_157 = local_t2p_l4_683efe3e44_3
                        local_t2p_l27_bbe1d21ecf_157 = value_157
                        value_159 = local_t2p_l27_bbe1d21ecf_157
                        value_160 = "map"
                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                        value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_159, value_161, True)
                        local_t2p_l28_fa5f01525c_162 = value_162
                        value_164 = local_t2p_l27_bbe1d21ecf_157
                        value_165 = local_t2p_l28_fa5f01525c_162
                        value_166 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_164, value_165, True)
                        local_t2p_l29_4c5d1997b2_166 = value_166
                        value_168 = local_t2p_l29_4c5d1997b2_166
                        value_169 = local_t2p_l27_bbe1d21ecf_157
                        value_170 = local_t2p_l28_fa5f01525c_162
                        value_171 = local_t2p_l8_73d7c64049_19
                        value_172 = _Cell(value_171)
                        def value_173(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_174 = capture0._value if not capture0._state else capture0.get()
                                value_175 = _storage._copy_e18b50ad06c684(value_174, True)
                                value_176 = _Cell(value_175)
                                return value_173(value_176)
                            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7), (state, capture0,))
                        value_177 = value_173(value_172)
                        value_178 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_177, True)
                        value_179 = _Cell(value_178)
                        value_180 = _Vector([value_179], 1)
                        local_t2p_l30_f4b3324412_180 = _Cell(value_180)
                        value_182 = local_t2p_l30_f4b3324412_180
                        value_183 = value_182
                        value_184 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_168, value_169, value_170, value_183, True)
                        value_185 = value_184
                        value_186 = _Cell(value_185)
                        value_187 = _Vector([value_186], 1)
                        local_t2p_l31_c45a39a612_187 = _Cell(value_187)
                        value_189 = local_t2p_l31_c45a39a612_187
                        value_190 = value_189
                        return value_190
                    value_191 = value_156()
                    value_192 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_153, value_154, value_155, value_191, True)
                    value_193 = value_192
                    raise _Return(value_193)
                else:
                    pass
                value_194 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l32_adacdc6612_194 = value_194
                value_196 = local_t2p_l32_adacdc6612_194
                value_197 = "getPrototypeOf"
                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                value_199 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_196, value_198, True)
                local_t2p_l33_2273933e52_199 = value_199
                value_201 = local_t2p_l32_adacdc6612_194
                value_202 = local_t2p_l33_2273933e52_199
                value_203 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_201, value_202, True)
                local_t2p_l34_ff37ecc8ca_203 = value_203
                value_205 = local_t2p_l34_ff37ecc8ca_203
                value_206 = local_t2p_l32_adacdc6612_194
                value_207 = local_t2p_l33_2273933e52_199
                def value_208():
                    nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                    value_209 = local_t2p_l4_683efe3e44_3
                    value_210 = _Cell(value_209)
                    value_211 = _Vector([value_210], 1)
                    local_t2p_l35_b2aa569bbd_211 = _Cell(value_211)
                    value_213 = local_t2p_l35_b2aa569bbd_211
                    value_214 = value_213
                    return value_214
                value_215 = value_208()
                value_216 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_205, value_206, value_207, value_215, True)
                value_217 = value_216
                value_218 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_218, "prototype", True)
                value_220 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_217, value_219, True)
                value_221 = not (value_220)
                value_222 = value_221
                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_222,))
                local_t2p_l36_817f2a98e4_223 = value_223
                value_225 = local_t2p_l36_817f2a98e4_223
                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_225, True)
                if value_226:
                    value_228 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l37_91a9f6584d_228 = value_228
                    value_230 = local_t2p_l37_91a9f6584d_228
                    value_231 = "getPrototypeOf"
                    value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                    value_233 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_230, value_232, True)
                    local_t2p_l38_1ba6fabe56_233 = value_233
                    value_235 = local_t2p_l37_91a9f6584d_228
                    value_236 = local_t2p_l38_1ba6fabe56_233
                    value_237 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_235, value_236, True)
                    local_t2p_l39_f5e4bdac94_237 = value_237
                    value_239 = local_t2p_l39_f5e4bdac94_237
                    value_240 = local_t2p_l37_91a9f6584d_228
                    value_241 = local_t2p_l38_1ba6fabe56_233
                    def value_242():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        value_243 = local_t2p_l4_683efe3e44_3
                        value_244 = _Cell(value_243)
                        value_245 = _Vector([value_244], 1)
                        local_t2p_l40_8779ef86a9_245 = _Cell(value_245)
                        value_247 = local_t2p_l40_8779ef86a9_245
                        value_248 = value_247
                        return value_248
                    value_249 = value_242()
                    value_250 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_239, value_240, value_241, value_249, True)
                    value_251 = value_250
                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_253 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_251, value_252, True)
                    value_254 = not (value_253)
                    value_255 = value_254
                    value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_255,))
                    value_227 = value_256
                else:
                    value_257 = local_t2p_l36_817f2a98e4_223
                    value_227 = value_257
                value_258 = value_227
                value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_258, True)
                if value_259:
                    value_260 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
                    value_261 = "volatile config objects must be plain objects or arrays"
                    value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                    value_263 = _Cell(value_262)
                    value_264 = _Vector([value_263], 1)
                    local_t2p_l41_2e65edf862_264 = _Cell(value_264)
                    value_266 = local_t2p_l41_2e65edf862_264
                    value_267 = value_266
                    value_268 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_260, value_267, True)
                    raise _Thrown("_exception_e18b50ad06c684", value_268, True)
                else:
                    pass
                value_269 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l42_cf6373f4d7_269 = value_269
                value_271 = local_t2p_l42_cf6373f4d7_269
                value_272 = "freeze"
                value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                value_274 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_271, value_273, True)
                local_t2p_l43_afdf41e8b9_274 = value_274
                value_276 = local_t2p_l42_cf6373f4d7_269
                value_277 = local_t2p_l43_afdf41e8b9_274
                value_278 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_276, value_277, True)
                local_t2p_l44_98e87f3811_278 = value_278
                value_280 = local_t2p_l44_98e87f3811_278
                value_281 = local_t2p_l42_cf6373f4d7_269
                value_282 = local_t2p_l43_afdf41e8b9_274
                def value_283():
                    nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                    value_284 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l45_43479e4ff3_284 = value_284
                    value_286 = local_t2p_l45_43479e4ff3_284
                    value_287 = "fromEntries"
                    value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                    value_289 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_286, value_288, True)
                    local_t2p_l46_1d7e83e9bb_289 = value_289
                    value_291 = local_t2p_l45_43479e4ff3_284
                    value_292 = local_t2p_l46_1d7e83e9bb_289
                    value_293 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_291, value_292, True)
                    local_t2p_l47_e24738c294_293 = value_293
                    value_295 = local_t2p_l47_e24738c294_293
                    value_296 = local_t2p_l45_43479e4ff3_284
                    value_297 = local_t2p_l46_1d7e83e9bb_289
                    value_298 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l48_6e13c3f6c3_298 = value_298
                    value_300 = local_t2p_l48_6e13c3f6c3_298
                    value_301 = "entries"
                    value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_301,))
                    value_303 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_300, value_302, True)
                    local_t2p_l49_dfa465f779_303 = value_303
                    value_305 = local_t2p_l48_6e13c3f6c3_298
                    value_306 = local_t2p_l49_dfa465f779_303
                    value_307 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_305, value_306, True)
                    local_t2p_l50_a93244f920_307 = value_307
                    value_309 = local_t2p_l50_a93244f920_307
                    value_310 = local_t2p_l48_6e13c3f6c3_298
                    value_311 = local_t2p_l49_dfa465f779_303
                    value_312 = local_t2p_l4_683efe3e44_3
                    value_313 = _Cell(value_312)
                    value_314 = _Vector([value_313], 1)
                    local_t2p_l51_495981ac44_314 = _Cell(value_314)
                    value_316 = local_t2p_l51_495981ac44_314
                    value_317 = value_316
                    value_318 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_309, value_310, value_311, value_317, True)
                    value_319 = value_318
                    local_t2p_l52_4223434bf1_319 = value_319
                    value_321 = local_t2p_l52_4223434bf1_319
                    value_322 = "map"
                    value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                    value_324 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_321, value_323, True)
                    local_t2p_l53_5fc9cb59f5_324 = value_324
                    value_326 = local_t2p_l52_4223434bf1_319
                    value_327 = local_t2p_l53_5fc9cb59f5_324
                    value_328 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_326, value_327, True)
                    local_t2p_l54_0591951947_328 = value_328
                    value_330 = local_t2p_l54_0591951947_328
                    value_331 = local_t2p_l52_4223434bf1_319
                    value_332 = local_t2p_l53_5fc9cb59f5_324
                    value_333 = local_t2p_l8_73d7c64049_19
                    value_334 = _Cell(value_333)
                    def value_335(capture0):
                        def invoke(argument1, argument2, argument3, argument4):
                            return fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_336 = capture0._value if not capture0._state else capture0.get()
                            value_337 = _storage._copy_e18b50ad06c684(value_336, True)
                            value_338 = _Cell(value_337)
                            return value_335(value_338)
                        return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c), (state, capture0,))
                    value_339 = value_335(value_334)
                    value_340 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_339, True)
                    value_341 = _Cell(value_340)
                    value_342 = _Vector([value_341], 1)
                    local_t2p_l55_88de113ff7_342 = _Cell(value_342)
                    value_344 = local_t2p_l55_88de113ff7_342
                    value_345 = value_344
                    value_346 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_330, value_331, value_332, value_345, True)
                    value_347 = value_346
                    value_348 = _Cell(value_347)
                    value_349 = _Vector([value_348], 1)
                    local_t2p_l56_3eec12e389_349 = _Cell(value_349)
                    value_351 = local_t2p_l56_3eec12e389_349
                    value_352 = value_351
                    value_353 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_295, value_296, value_297, value_352, True)
                    value_354 = value_353
                    return value_354
                value_355 = value_283()
                value_356 = _Cell(value_355)
                value_357 = _Vector([value_356], 1)
                local_t2p_l57_b6d032597d_357 = _Cell(value_357)
                value_359 = local_t2p_l57_b6d032597d_357
                value_360 = value_359
                value_361 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_280, value_281, value_282, value_360, True)
                value_362 = value_361
                raise _Return(value_362)
            except _Thrown as value_118:
                raise
        except BaseException as value_118:
            value_117 = value_118
        if not isinstance(value_117, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_117):
                    value_363 = local_t2p_l8_73d7c64049_19
                    local_t2p_l58_6c79e4146d_363 = value_363
                    value_365 = local_t2p_l58_6c79e4146d_363
                    value_366 = "delete"
                    value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_366,))
                    value_368 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_365, value_367, True)
                    local_t2p_l59_1390630493_368 = value_368
                    value_370 = local_t2p_l58_6c79e4146d_363
                    value_371 = local_t2p_l59_1390630493_368
                    value_372 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_370, value_371, True)
                    local_t2p_l60_9f8a8b22eb_372 = value_372
                    value_374 = local_t2p_l60_9f8a8b22eb_372
                    value_375 = local_t2p_l58_6c79e4146d_363
                    value_376 = local_t2p_l59_1390630493_368
                    value_377 = local_t2p_l4_683efe3e44_3
                    value_378 = _Cell(value_377)
                    value_379 = _Vector([value_378], 1)
                    local_t2p_l61_2f58a2b6a6_379 = _Cell(value_379)
                    value_381 = local_t2p_l61_2f58a2b6a6_379
                    value_382 = value_381
                    value_383 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_374, value_375, value_376, value_382, True)
                    value_384 = value_383
            except BaseException as value_118:
                value_117 = value_118
        if value_117 is not None:
            raise value_117
        value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_385)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d = False
def fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d"
    if not _by_value:
        local_t2p_l65_f9c133897b_3 = local_t2p_l65_f9c133897b_3._value if not local_t2p_l65_f9c133897b_3._state else local_t2p_l65_f9c133897b_3.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "current", True, True)
        local_t2p_l66_5e235f308e_5 = value_5
        value_7 = local_t2p_l66_5e235f308e_5
        def value_8():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_8()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94), (state, ))
        value_9 = value_8()
        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_volatile_ts:662", "snapshot", 1.0, "", True, True, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l65_f9c133897b_3
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l67_c324e1f797_14 = _Cell(value_14)
        value_16 = local_t2p_l67_c324e1f797_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_17, "snapshot", True, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_18, True)
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l68_7c1e8a52bd_20 = value_20
        value_22 = local_t2p_l68_7c1e8a52bd_20
        value_23 = "freeze"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l69_b7c6e616fa_25 = value_25
        value_27 = local_t2p_l68_7c1e8a52bd_20
        value_28 = local_t2p_l69_b7c6e616fa_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l70_df915044d4_29 = value_29
        value_31 = local_t2p_l70_df915044d4_29
        value_32 = local_t2p_l68_7c1e8a52bd_20
        value_33 = local_t2p_l69_b7c6e616fa_25
        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l71_410ee583b3_34 = value_34
        value_36 = local_t2p_l71_410ee583b3_34
        value_37 = local_t2p_l66_5e235f308e_5
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                return value_39(value_41)
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62), (state, capture0,))
        value_42 = value_39(value_38)
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "", False, True, value_42, True)
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "get", value_43, True)
        value_45 = local_t2p_l71_410ee583b3_34
        value_46 = state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_46, "write", True)
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_47, True)
        value_49 = local_t2p_l66_5e235f308e_5
        value_50 = _Cell(value_49)
        def value_51(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                return value_51(value_53)
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a), (state, capture0,))
        value_54 = value_51(value_50)
        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_54, True)
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27(state, value_45, value_48, value_55, "value", True)
        value_57 = local_t2p_l71_410ee583b3_34
        value_58 = value_57
        value_59 = _Cell(value_58)
        value_60 = _Vector([value_59], 1)
        local_t2p_l72_8a8b358134_60 = _Cell(value_60)
        value_62 = local_t2p_l72_8a8b358134_60
        value_63 = value_62
        value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_63, True)
        value_65 = value_64
        return value_65
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_66
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768 = False
def fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2, local_t2p_l76_7abea40ec6_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768"
    if not _by_value:
        local_t2p_l76_7abea40ec6_3 = local_t2p_l76_7abea40ec6_3._value if not local_t2p_l76_7abea40ec6_3._state else local_t2p_l76_7abea40ec6_3.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768 = True
    try:
        value_5 = local_t2p_l76_7abea40ec6_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "object"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l77_93acd82ba8_13 = _Cell(value_13)
        while True:
            value_15 = True
            if not value_15:
                break
            try:
                value_16 = local_t2p_l77_93acd82ba8_13._value if not local_t2p_l77_93acd82ba8_13._state else local_t2p_l77_93acd82ba8_13.get()
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
                if value_17:
                    value_18 = local_t2p_l76_7abea40ec6_3
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_19, True)
                    value_21 = not (value_20)
                    value_22 = value_21
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                    local_t2p_l77_93acd82ba8_13._value = value_23
                    local_t2p_l77_93acd82ba8_13._state = 0
                else:
                    raise _Break()
                value_24 = local_t2p_l77_93acd82ba8_13._value if not local_t2p_l77_93acd82ba8_13._state else local_t2p_l77_93acd82ba8_13.get()
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
                if value_25:
                    value_26 = local_t2p_l76_7abea40ec6_3
                    value_27 = state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284
                    value_27 = value_27._value if not value_27._state else value_27.get()
                    value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_27, "write", True)
                    value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_26, value_28, True)
                    value_30 = value_29
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                    local_t2p_l77_93acd82ba8_13._value = value_31
                    local_t2p_l77_93acd82ba8_13._state = 0
                else:
                    raise _Break()
                raise _Break()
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
        value_32 = local_t2p_l77_93acd82ba8_13._value if not local_t2p_l77_93acd82ba8_13._state else local_t2p_l77_93acd82ba8_13.get()
        value_33 = value_32
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26 = False
def fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26"
    if not _by_value:
        local_t2p_l81_ac80d6242e_3 = local_t2p_l81_ac80d6242e_3._value if not local_t2p_l81_ac80d6242e_3._state else local_t2p_l81_ac80d6242e_3.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "visit", True, True)
        local_t2p_l82_620cd159b2_5 = value_5
        value_7 = local_t2p_l82_620cd159b2_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ancestors", False, True)
        local_t2p_l83_8862fa430a_10 = value_10
        value_12 = local_t2p_l82_620cd159b2_5
        value_13 = local_t2p_l83_8862fa430a_10
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l82_620cd159b2_5
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                return value_17(value_19, value_21)
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de), (state, capture0, capture1,))
        value_22 = value_17(value_14, value_16)
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "visit", 2.0, "", True, True, value_22, True)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_12, value_23, True)
        value_25 = local_t2p_l83_8862fa430a_10
        value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_27 = _Vector([], 0)
        local_t2p_l84_b80febd6a6_27 = _Cell(value_27)
        value_29 = local_t2p_l84_b80febd6a6_27
        value_30 = value_29
        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_26, value_30, True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_31, True)
        value_33 = local_t2p_l82_620cd159b2_5
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = local_t2p_l81_ac80d6242e_3
        value_37 = _Cell(value_36)
        value_38 = _Vector([], 0)
        local_t2p_l85_d19e62c43f_38 = _Cell(value_38)
        value_40 = local_t2p_l85_d19e62c43f_38
        value_41 = value_40
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_41, True)
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_37, value_43], 2)
        local_t2p_l86_e42fdd540d_44 = _Cell(value_44)
        value_46 = local_t2p_l86_e42fdd540d_44
        value_47 = value_46
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_35, value_47, "visit", True, True)
        return value_48
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb = False
def fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3, local_t2p_l91_73f9084c56_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb"
    if not _by_value:
        local_t2p_l90_7eadb0def4_3 = local_t2p_l90_7eadb0def4_3._value if not local_t2p_l90_7eadb0def4_3._state else local_t2p_l90_7eadb0def4_3.get()
        local_t2p_l91_73f9084c56_4 = local_t2p_l91_73f9084c56_4._value if not local_t2p_l91_73f9084c56_4._state else local_t2p_l91_73f9084c56_4.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb = True
    try:
        value_6 = local_t2p_l90_7eadb0def4_3
        local_t2p_l92_887e886a3b_6 = value_6
        value_8 = local_t2p_l92_887e886a3b_6
        value_9 = state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "write", True)
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l93_bae8f70828_11 = value_11
        value_13 = local_t2p_l92_887e886a3b_6
        value_14 = local_t2p_l93_bae8f70828_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l94_457d2acd90_15 = value_15
        value_17 = local_t2p_l94_457d2acd90_15
        value_18 = local_t2p_l92_887e886a3b_6
        value_19 = local_t2p_l93_bae8f70828_11
        value_20 = local_t2p_l91_73f9084c56_4
        local_t2p_l95_83189293b8_20 = value_20
        value_22 = local_t2p_l95_83189293b8_20
        value_23 = "get"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l96_15cb31a92e_25 = value_25
        value_27 = local_t2p_l95_83189293b8_20
        value_28 = local_t2p_l96_15cb31a92e_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l97_710aa6b62f_29 = value_29
        value_31 = local_t2p_l97_710aa6b62f_29
        value_32 = local_t2p_l95_83189293b8_20
        value_33 = local_t2p_l96_15cb31a92e_25
        value_34 = _Vector([], 0)
        local_t2p_l98_fb80d8a83a_34 = _Cell(value_34)
        value_36 = local_t2p_l98_fb80d8a83a_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_37, True)
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l99_92f082e013_41 = _Cell(value_41)
        value_43 = local_t2p_l99_92f082e013_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_44, True)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_volatile_ts_write_86_e79a749284
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l100_b145b592de_2 = value_2
        value_4 = local_t2p_l100_b145b592de_2
        value_5 = "for"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_4, value_6, True)
        local_t2p_l101_11840e347f_7 = value_7
        value_9 = local_t2p_l100_b145b592de_2
        value_10 = local_t2p_l101_11840e347f_7
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_9, value_10, True)
        local_t2p_l102_cfdbf1cea5_11 = value_11
        value_13 = local_t2p_l102_cfdbf1cea5_11
        value_14 = local_t2p_l100_b145b592de_2
        value_15 = local_t2p_l101_11840e347f_7
        value_16 = "cosmokit.volatile.write"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l103_c6600a5705_19 = _Cell(value_19)
        value_21 = local_t2p_l103_c6600a5705_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_22, True)
        value_24 = value_23
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_24, True)
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l104_7e36effbcb_1 = _Cell(value_1)
        value_3 = local_t2p_l104_7e36effbcb_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_38357bf71f = True
    try:
        value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c = True
    try:
        value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "createVolatile", value_1, "createVolatile_1743", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02(state)
            def clone():
                return value_7()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isVolatile", value_6, "isVolatile_2149", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c(state)
            def clone():
                return value_12()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "volatileEntries", value_11, "volatileEntries_2585", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "updateVolatile", value_16, "updateVolatile_3505", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_5, value_10, value_15, value_20], 4)
        local_t2p_l105_94afa48e74_21 = _Cell(value_21)
        value_23 = local_t2p_l105_94afa48e74_21
        return value_23
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l106_ce297db04e_1 = _Cell(value_1)
        value_3 = local_t2p_l106_ce297db04e_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94"
    if not _by_value:
        local_t2p_l107_4e12ac27c8_0 = local_t2p_l107_4e12ac27c8_0._value if not local_t2p_l107_4e12ac27c8_0._state else local_t2p_l107_4e12ac27c8_0.get()
        local_t2p_l108_d9cd7b3475_1 = local_t2p_l108_d9cd7b3475_1._value if not local_t2p_l108_d9cd7b3475_1._state else local_t2p_l108_d9cd7b3475_1.get()
        local_t2p_l110_ea352cdc7a_3 = local_t2p_l110_ea352cdc7a_3._value if not local_t2p_l110_ea352cdc7a_3._state else local_t2p_l110_ea352cdc7a_3.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94 = True
    try:
        value_5 = local_t2p_l108_d9cd7b3475_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l110_ea352cdc7a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l107_4e12ac27c8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l110_ea352cdc7a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l110_ea352cdc7a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_volatile_ts_snapshot_c877c161ce(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, local_t2p_l115_7d3eede67d_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l115_7d3eede67d_4 = local_t2p_l115_7d3eede67d_4._value if not local_t2p_l115_7d3eede67d_4._state else local_t2p_l115_7d3eede67d_4.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_volatile_ts:662", "snapshot", 1.0, "", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l115_7d3eede67d_4
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l111_90fcc95819_0
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l116_1b5eaeac14_14 = _Cell(value_14)
        value_16 = local_t2p_l116_1b5eaeac14_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_17, "snapshot", True, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3, local_t2p_l121_e79894b9e9_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7"
    if not _by_value:
        local_t2p_l117_eddef7ff3e_0 = local_t2p_l117_eddef7ff3e_0._value if not local_t2p_l117_eddef7ff3e_0._state else local_t2p_l117_eddef7ff3e_0.get()
        local_t2p_l118_0f6ac37989_1 = local_t2p_l118_0f6ac37989_1._value if not local_t2p_l118_0f6ac37989_1._state else local_t2p_l118_0f6ac37989_1.get()
        local_t2p_l119_ee62bc8e3f_2 = local_t2p_l119_ee62bc8e3f_2._value if not local_t2p_l119_ee62bc8e3f_2._state else local_t2p_l119_ee62bc8e3f_2.get()
        local_t2p_l121_e79894b9e9_4 = local_t2p_l121_e79894b9e9_4._value if not local_t2p_l121_e79894b9e9_4._state else local_t2p_l121_e79894b9e9_4.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_46f19b24f7 = True
    try:
        value_6 = local_t2p_l117_eddef7ff3e_0
        value_7 = local_t2p_l121_e79894b9e9_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l118_0f6ac37989_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l119_ee62bc8e3f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l121_e79894b9e9_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b5a6ec8a47(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, local_t2p_l126_a538c967b7_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
        local_t2p_l126_a538c967b7_4 = local_t2p_l126_a538c967b7_4._value if not local_t2p_l126_a538c967b7_4._state else local_t2p_l126_a538c967b7_4.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce = True
    try:
        value_6 = local_t2p_l126_a538c967b7_4
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_6, True)
        local_t2p_l127_ca7e0756c7_7 = value_7
        local_t2p_l128_3a025aedb1_8 = _Cell(None, False)
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l127_ca7e0756c7_7
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_12, 0.0, True)
                local_t2p_l128_3a025aedb1_8._value = value_13
                local_t2p_l128_3a025aedb1_8._state = 0
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l129_56603719a4_13 = _Cell(value_11.value)
                    value_15 = None
                    try:
                        try:
                            def value_17():
                                nonlocal local_t2p_l122_6062ad4e09_0, local_t2p_l126_a538c967b7_4
                                value_18 = None
                                try:
                                    try:
                                        value_20 = local_t2p_l127_ca7e0756c7_7
                                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_20, True)
                                    except _Thrown as value_19:
                                        if value_19.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l130_57da4bd172_21 = _Cell(value_19.value)
                                        else:
                                            raise
                                except BaseException as value_19:
                                    value_18 = value_19
                                if not isinstance(value_18, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_18):
                                            pass
                                    except BaseException as value_19:
                                        value_18 = value_19
                                if value_18 is not None:
                                    raise value_18
                            value_17()
                        except _Thrown as value_16:
                            if value_16.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l131_8161343142_22 = _Cell(value_16.value)
                            else:
                                raise
                    except BaseException as value_16:
                        value_15 = value_16
                    if not isinstance(value_15, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_15):
                                pass
                        except BaseException as value_16:
                            value_15 = value_16
                    if value_15 is not None:
                        raise value_15
                    value_24 = local_t2p_l129_56603719a4_13._value if not local_t2p_l129_56603719a4_13._state else local_t2p_l129_56603719a4_13.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_24, True)
                else:
                    raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    pass
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        value_25 = local_t2p_l128_3a025aedb1_8._value if not local_t2p_l128_3a025aedb1_8._state else local_t2p_l128_3a025aedb1_8.get()
        value_26 = value_25
        local_t2p_l132_5f21fb8a24_26 = value_26
        local_t2p_l133_93c8fd8dd5_27 = _Cell(None, False)
        value_29 = None
        try:
            try:
                value_31 = local_t2p_l127_ca7e0756c7_7
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_31, 1.0, True)
                local_t2p_l133_93c8fd8dd5_27._value = value_32
                local_t2p_l133_93c8fd8dd5_27._state = 0
            except _Thrown as value_30:
                if value_30.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l134_a802cd0be7_32 = _Cell(value_30.value)
                    value_34 = None
                    try:
                        try:
                            def value_36():
                                nonlocal local_t2p_l122_6062ad4e09_0, local_t2p_l126_a538c967b7_4
                                value_37 = None
                                try:
                                    try:
                                        value_39 = local_t2p_l127_ca7e0756c7_7
                                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_39, True)
                                    except _Thrown as value_38:
                                        if value_38.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l135_096085a258_40 = _Cell(value_38.value)
                                        else:
                                            raise
                                except BaseException as value_38:
                                    value_37 = value_38
                                if not isinstance(value_37, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_37):
                                            pass
                                    except BaseException as value_38:
                                        value_37 = value_38
                                if value_37 is not None:
                                    raise value_37
                            value_36()
                        except _Thrown as value_35:
                            if value_35.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l136_ae846fa7aa_41 = _Cell(value_35.value)
                            else:
                                raise
                    except BaseException as value_35:
                        value_34 = value_35
                    if not isinstance(value_34, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_34):
                                pass
                        except BaseException as value_35:
                            value_34 = value_35
                    if value_34 is not None:
                        raise value_34
                    value_43 = local_t2p_l134_a802cd0be7_32._value if not local_t2p_l134_a802cd0be7_32._state else local_t2p_l134_a802cd0be7_32.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_43, True)
                else:
                    raise
        except BaseException as value_30:
            value_29 = value_30
        if not isinstance(value_29, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_29):
                    pass
            except BaseException as value_30:
                value_29 = value_30
        if value_29 is not None:
            raise value_29
        value_44 = local_t2p_l133_93c8fd8dd5_27._value if not local_t2p_l133_93c8fd8dd5_27._state else local_t2p_l133_93c8fd8dd5_27.get()
        value_45 = value_44
        local_t2p_l137_81d478ef98_45 = value_45
        value_47 = local_t2p_l127_ca7e0756c7_7
        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_47, 2.0, True)
        value_49 = local_t2p_l132_5f21fb8a24_26
        value_50 = _Cell(value_49)
        def value_51():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_51()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4f6385cf94), (state, ))
        value_52 = value_51()
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_volatile_ts:662", "snapshot", 1.0, "", True, True, value_52, True)
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_55 = local_t2p_l137_81d478ef98_45
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l122_6062ad4e09_0
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_56, value_58], 2)
        local_t2p_l138_ca7e7b6362_59 = _Cell(value_59)
        value_61 = local_t2p_l138_ca7e7b6362_59
        value_62 = value_61
        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_53, value_54, value_62, "snapshot", True, True)
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_50, value_64], 2)
        local_t2p_l139_5521bc3a57_65 = _Cell(value_65)
        value_67 = local_t2p_l139_5521bc3a57_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_68, True)
        raise _Return(value_69)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
        local_t2p_l142_7614050236_2 = local_t2p_l142_7614050236_2._value if not local_t2p_l142_7614050236_2._state else local_t2p_l142_7614050236_2.get()
        local_t2p_l144_afba9a0f90_4 = local_t2p_l144_afba9a0f90_4._value if not local_t2p_l144_afba9a0f90_4._state else local_t2p_l144_afba9a0f90_4.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_be7000ca0c = True
    try:
        value_6 = local_t2p_l140_e536a2cffc_0
        value_7 = local_t2p_l144_afba9a0f90_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l141_870182163f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l142_7614050236_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l144_afba9a0f90_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_b16858bcce(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_0 = local_t2p_l145_0cd52f4c23_0._value if not local_t2p_l145_0cd52f4c23_0._state else local_t2p_l145_0cd52f4c23_0.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a, unit_a28d0c353178
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a = True
    try:
        value_5 = local_t2p_l145_0cd52f4c23_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, local_t2p_l152_3241db987f_3, local_t2p_l153_32630c5be0_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_703b5c4e62"
    if not _by_value:
        local_t2p_l149_a3697c3e83_0 = local_t2p_l149_a3697c3e83_0._value if not local_t2p_l149_a3697c3e83_0._state else local_t2p_l149_a3697c3e83_0.get()
        local_t2p_l150_e87f8ce08f_1 = local_t2p_l150_e87f8ce08f_1._value if not local_t2p_l150_e87f8ce08f_1._state else local_t2p_l150_e87f8ce08f_1.get()
        local_t2p_l151_9fc4f6207a_2 = local_t2p_l151_9fc4f6207a_2._value if not local_t2p_l151_9fc4f6207a_2._state else local_t2p_l151_9fc4f6207a_2.get()
        local_t2p_l153_32630c5be0_4 = local_t2p_l153_32630c5be0_4._value if not local_t2p_l153_32630c5be0_4._state else local_t2p_l153_32630c5be0_4.get()
    try:
        value_6 = local_t2p_l149_a3697c3e83_0
        value_7 = local_t2p_l153_32630c5be0_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l150_e87f8ce08f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l151_9fc4f6207a_2
        value_12 = _Cell(value_11)
        value_13 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_a73f2aa42a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3, local_t2p_l158_d72a5b5a82_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd"
    if not _by_value:
        local_t2p_l154_d6377fcd0c_0 = local_t2p_l154_d6377fcd0c_0._value if not local_t2p_l154_d6377fcd0c_0._state else local_t2p_l154_d6377fcd0c_0.get()
        local_t2p_l158_d72a5b5a82_4 = local_t2p_l158_d72a5b5a82_4._value if not local_t2p_l158_d72a5b5a82_4._state else local_t2p_l158_d72a5b5a82_4.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd = True
    try:
        value_6 = local_t2p_l158_d72a5b5a82_4
        local_t2p_l159_6525af1b89_6 = value_6
        value_8 = local_t2p_l154_d6377fcd0c_0
        value_9 = local_t2p_l159_6525af1b89_6
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_8, value_9, True)
        value_11 = local_t2p_l159_6525af1b89_6
        value_12 = value_11
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a"
    if not _by_value:
        local_t2p_l160_dba3228c45_0 = local_t2p_l160_dba3228c45_0._value if not local_t2p_l160_dba3228c45_0._state else local_t2p_l160_dba3228c45_0.get()
        local_t2p_l161_56399994a4_1 = local_t2p_l161_56399994a4_1._value if not local_t2p_l161_56399994a4_1._state else local_t2p_l161_56399994a4_1.get()
        local_t2p_l162_8080691cd2_2 = local_t2p_l162_8080691cd2_2._value if not local_t2p_l162_8080691cd2_2._state else local_t2p_l162_8080691cd2_2.get()
        local_t2p_l164_eedf7b2887_4 = local_t2p_l164_eedf7b2887_4._value if not local_t2p_l164_eedf7b2887_4._state else local_t2p_l164_eedf7b2887_4.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_c2db062e5a = True
    try:
        value_6 = local_t2p_l160_dba3228c45_0
        value_7 = local_t2p_l164_eedf7b2887_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l161_56399994a4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l162_8080691cd2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l164_eedf7b2887_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_1_c858bd63dd(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_0 = local_t2p_l165_e9f40e69ab_0._value if not local_t2p_l165_e9f40e69ab_0._state else local_t2p_l165_e9f40e69ab_0.get()
        local_t2p_l166_17780fbaaa_1 = local_t2p_l166_17780fbaaa_1._value if not local_t2p_l166_17780fbaaa_1._state else local_t2p_l166_17780fbaaa_1.get()
        local_t2p_l168_b0cb593167_3 = local_t2p_l168_b0cb593167_3._value if not local_t2p_l168_b0cb593167_3._state else local_t2p_l168_b0cb593167_3.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b = True
    try:
        value_5 = local_t2p_l166_17780fbaaa_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l168_b0cb593167_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l165_e9f40e69ab_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l168_b0cb593167_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_volatile_ts_isVolati_79edb8d768(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9"
    if not _by_value:
        local_t2p_l169_cfb1510321_0 = local_t2p_l169_cfb1510321_0._value if not local_t2p_l169_cfb1510321_0._state else local_t2p_l169_cfb1510321_0.get()
        local_t2p_l170_ee05324780_1 = local_t2p_l170_ee05324780_1._value if not local_t2p_l170_ee05324780_1._state else local_t2p_l170_ee05324780_1.get()
        local_t2p_l174_40543aba3e_5 = local_t2p_l174_40543aba3e_5._value if not local_t2p_l174_40543aba3e_5._state else local_t2p_l174_40543aba3e_5.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9 = True
    try:
        value_7 = local_t2p_l174_40543aba3e_5
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_7, True)
        local_t2p_l175_9a4619eb6b_8 = value_8
        local_t2p_l176_e12fe5541c_9 = _Cell(None, False)
        value_11 = None
        try:
            try:
                value_13 = local_t2p_l175_9a4619eb6b_8
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_13, 0.0, True)
                local_t2p_l176_e12fe5541c_9._value = value_14
                local_t2p_l176_e12fe5541c_9._state = 0
            except _Thrown as value_12:
                if value_12.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l177_6943ff4e80_14 = _Cell(value_12.value)
                    value_16 = None
                    try:
                        try:
                            def value_18():
                                nonlocal local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l174_40543aba3e_5
                                value_19 = None
                                try:
                                    try:
                                        value_21 = local_t2p_l175_9a4619eb6b_8
                                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_21, True)
                                    except _Thrown as value_20:
                                        if value_20.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l178_3fae759af4_22 = _Cell(value_20.value)
                                        else:
                                            raise
                                except BaseException as value_20:
                                    value_19 = value_20
                                if not isinstance(value_19, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_19):
                                            pass
                                    except BaseException as value_20:
                                        value_19 = value_20
                                if value_19 is not None:
                                    raise value_19
                            value_18()
                        except _Thrown as value_17:
                            if value_17.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l179_3f91bb9e57_23 = _Cell(value_17.value)
                            else:
                                raise
                    except BaseException as value_17:
                        value_16 = value_17
                    if not isinstance(value_16, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_16):
                                pass
                        except BaseException as value_17:
                            value_16 = value_17
                    if value_16 is not None:
                        raise value_16
                    value_25 = local_t2p_l177_6943ff4e80_14._value if not local_t2p_l177_6943ff4e80_14._state else local_t2p_l177_6943ff4e80_14.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_25, True)
                else:
                    raise
        except BaseException as value_12:
            value_11 = value_12
        if not isinstance(value_11, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_11):
                    pass
            except BaseException as value_12:
                value_11 = value_12
        if value_11 is not None:
            raise value_11
        value_26 = local_t2p_l176_e12fe5541c_9._value if not local_t2p_l176_e12fe5541c_9._state else local_t2p_l176_e12fe5541c_9.get()
        value_27 = value_26
        local_t2p_l180_1b5db7117d_27 = value_27
        local_t2p_l181_d33c509333_28 = _Cell(None, False)
        value_30 = None
        try:
            try:
                value_32 = local_t2p_l175_9a4619eb6b_8
                value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_32, 1.0, True)
                local_t2p_l181_d33c509333_28._value = value_33
                local_t2p_l181_d33c509333_28._state = 0
            except _Thrown as value_31:
                if value_31.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l182_cadb927072_33 = _Cell(value_31.value)
                    value_35 = None
                    try:
                        try:
                            def value_37():
                                nonlocal local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l174_40543aba3e_5
                                value_38 = None
                                try:
                                    try:
                                        value_40 = local_t2p_l175_9a4619eb6b_8
                                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_40, True)
                                    except _Thrown as value_39:
                                        if value_39.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l183_c8ce4b4dfb_41 = _Cell(value_39.value)
                                        else:
                                            raise
                                except BaseException as value_39:
                                    value_38 = value_39
                                if not isinstance(value_38, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_38):
                                            pass
                                    except BaseException as value_39:
                                        value_38 = value_39
                                if value_38 is not None:
                                    raise value_38
                            value_37()
                        except _Thrown as value_36:
                            if value_36.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l184_b59a86a168_42 = _Cell(value_36.value)
                            else:
                                raise
                    except BaseException as value_36:
                        value_35 = value_36
                    if not isinstance(value_35, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_35):
                                pass
                        except BaseException as value_36:
                            value_35 = value_36
                    if value_35 is not None:
                        raise value_35
                    value_44 = local_t2p_l182_cadb927072_33._value if not local_t2p_l182_cadb927072_33._state else local_t2p_l182_cadb927072_33.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_44, True)
                else:
                    raise
        except BaseException as value_31:
            value_30 = value_31
        if not isinstance(value_30, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_30):
                    pass
            except BaseException as value_31:
                value_30 = value_31
        if value_30 is not None:
            raise value_30
        value_45 = local_t2p_l181_d33c509333_28._value if not local_t2p_l181_d33c509333_28._state else local_t2p_l181_d33c509333_28.get()
        value_46 = value_45
        local_t2p_l185_cf50a3ed13_46 = value_46
        value_48 = local_t2p_l175_9a4619eb6b_8
        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_48, 2.0, True)
        value_50 = local_t2p_l169_cfb1510321_0
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_53 = local_t2p_l185_cf50a3ed13_46
        value_54 = _Cell(value_53)
        value_55 = _Vector([], 0)
        local_t2p_l186_9ff616a9ae_55 = _Cell(value_55)
        value_57 = local_t2p_l186_9ff616a9ae_55
        value_58 = local_t2p_l170_ee05324780_1
        value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_57, value_58, True)
        value_60 = local_t2p_l186_9ff616a9ae_55._value if not local_t2p_l186_9ff616a9ae_55._state else local_t2p_l186_9ff616a9ae_55.get()
        value_61 = local_t2p_l180_1b5db7117d_27
        value_62 = value_60.capacity
        try:
            value_60.cells.append(_Cell(value_61))
            value_63 = len(value_60.cells)
            value_60.capacity = value_62 if value_63 <= value_62 else max(value_63, max(1, value_62 * 2))
            if value_60.capacity != value_62:
                value_60.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_64 = local_t2p_l186_9ff616a9ae_55
        value_65 = value_64
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_65, True)
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_54, value_67], 2)
        local_t2p_l187_a8ac76b31e_68 = _Cell(value_68)
        value_70 = local_t2p_l187_a8ac76b31e_68
        value_71 = value_70
        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_51, value_52, value_71, "visit", True, True)
        raise _Return(value_72)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4, local_t2p_l193_447a231ebb_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
        local_t2p_l190_f685e4f0ec_2 = local_t2p_l190_f685e4f0ec_2._value if not local_t2p_l190_f685e4f0ec_2._state else local_t2p_l190_f685e4f0ec_2.get()
        local_t2p_l191_cb775d94fb_3 = local_t2p_l191_cb775d94fb_3._value if not local_t2p_l191_cb775d94fb_3._state else local_t2p_l191_cb775d94fb_3.get()
        local_t2p_l193_447a231ebb_5 = local_t2p_l193_447a231ebb_5._value if not local_t2p_l193_447a231ebb_5._state else local_t2p_l193_447a231ebb_5.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f = True
    try:
        value_7 = local_t2p_l188_42f5e9db0d_0
        value_8 = local_t2p_l189_8a5c294126_1
        value_9 = local_t2p_l193_447a231ebb_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l190_f685e4f0ec_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l191_cb775d94fb_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l193_447a231ebb_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_3_b272b289e9(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa"
    if not _by_value:
        local_t2p_l194_cfeac37c04_0 = local_t2p_l194_cfeac37c04_0._value if not local_t2p_l194_cfeac37c04_0._state else local_t2p_l194_cfeac37c04_0.get()
        local_t2p_l195_c327a541d6_1 = local_t2p_l195_c327a541d6_1._value if not local_t2p_l195_c327a541d6_1._state else local_t2p_l195_c327a541d6_1.get()
        local_t2p_l200_41909c15b8_6 = local_t2p_l200_41909c15b8_6._value if not local_t2p_l200_41909c15b8_6._state else local_t2p_l200_41909c15b8_6.get()
        local_t2p_l201_6cec617665_7 = local_t2p_l201_6cec617665_7._value if not local_t2p_l201_6cec617665_7._state else local_t2p_l201_6cec617665_7.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa = True
    try:
        def value_9():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_9()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b), (state, ))
        value_10 = value_9()
        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_volatile_ts:2149", "isVolatile", 1.0, "", True, True, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l200_41909c15b8_6
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l202_29620d5fd4_15 = _Cell(value_15)
        value_17 = local_t2p_l202_29620d5fd4_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "isVolatile", True, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l203_4e0e49947a_21 = value_21
            value_23 = local_t2p_l203_4e0e49947a_21
            value_24 = local_t2p_l201_6cec617665_7
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "path", value_24, True)
            value_26 = local_t2p_l203_4e0e49947a_21
            value_27 = local_t2p_l200_41909c15b8_6
            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "ref", value_27, True)
            value_29 = local_t2p_l203_4e0e49947a_21
            value_30 = value_29
            value_31 = _Cell(value_30)
            value_32 = _Vector([value_31], 1)
            local_t2p_l204_5d2babe075_32 = _Cell(value_32)
            value_34 = local_t2p_l204_5d2babe075_32
            value_35 = value_34
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_35, True)
            raise _Return(value_36)
        else:
            pass
        value_37 = local_t2p_l200_41909c15b8_6
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        value_39 = not (value_38)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
        local_t2p_l205_1523613f66_41 = _Cell(value_41)
        while True:
            value_43 = True
            if not value_43:
                break
            try:
                value_44 = local_t2p_l205_1523613f66_41._value if not local_t2p_l205_1523613f66_41._state else local_t2p_l205_1523613f66_41.get()
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
                value_46 = not (value_45)
                if value_46:
                    def value_47():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        value_48 = local_t2p_l200_41909c15b8_6
                        value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_48, True)
                        value_50 = value_49
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        value_52 = "object"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_51, value_53, True)
                        value_55 = not (value_54)
                        value_56 = value_55
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                        local_t2p_l205_1523613f66_41._value = value_57
                        local_t2p_l205_1523613f66_41._state = 0
                    value_47()
                else:
                    def value_58():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        raise _Break()
                    value_58()
                value_59 = local_t2p_l205_1523613f66_41._value if not local_t2p_l205_1523613f66_41._state else local_t2p_l205_1523613f66_41.get()
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
                value_61 = not (value_60)
                if value_61:
                    def value_62():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        value_63 = local_t2p_l194_cfeac37c04_0
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
                        local_t2p_l206_5d7f623191_64 = value_64
                        value_66 = local_t2p_l206_5d7f623191_64
                        value_67 = "has"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_66, value_68, True)
                        local_t2p_l207_f203ca8f52_69 = value_69
                        value_71 = local_t2p_l206_5d7f623191_64
                        value_72 = local_t2p_l207_f203ca8f52_69
                        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_71, value_72, True)
                        local_t2p_l208_22c452a454_73 = value_73
                        value_75 = local_t2p_l208_22c452a454_73
                        value_76 = local_t2p_l206_5d7f623191_64
                        value_77 = local_t2p_l207_f203ca8f52_69
                        value_78 = local_t2p_l200_41909c15b8_6
                        value_79 = _Cell(value_78)
                        value_80 = _Vector([value_79], 1)
                        local_t2p_l209_724b6680cc_80 = _Cell(value_80)
                        value_82 = local_t2p_l209_724b6680cc_80
                        value_83 = value_82
                        value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_75, value_76, value_77, value_83, True)
                        value_85 = value_84
                        local_t2p_l205_1523613f66_41._value = value_85
                        local_t2p_l205_1523613f66_41._state = 0
                    value_62()
                else:
                    def value_86():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        raise _Break()
                    value_86()
                raise _Break()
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
        value_87 = local_t2p_l205_1523613f66_41._value if not local_t2p_l205_1523613f66_41._state else local_t2p_l205_1523613f66_41.get()
        value_88 = value_87
        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
        if value_89:
            value_90 = _Vector([], 0)
            local_t2p_l210_0f00f135c2_90 = _Cell(value_90)
            value_92 = local_t2p_l210_0f00f135c2_90
            value_93 = value_92
            value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_93, True)
            raise _Return(value_94)
        else:
            pass
        value_95 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l211_804722c2e7_95 = value_95
        value_97 = local_t2p_l211_804722c2e7_95
        value_98 = "isArray"
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
        value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_97, value_99, True)
        local_t2p_l212_c44a312e45_100 = value_100
        value_102 = local_t2p_l211_804722c2e7_95
        value_103 = local_t2p_l212_c44a312e45_100
        value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_102, value_103, True)
        local_t2p_l213_82c75efeee_104 = value_104
        value_106 = local_t2p_l213_82c75efeee_104
        value_107 = local_t2p_l211_804722c2e7_95
        value_108 = local_t2p_l212_c44a312e45_100
        value_109 = local_t2p_l200_41909c15b8_6
        value_110 = _Cell(value_109)
        value_111 = _Vector([value_110], 1)
        local_t2p_l214_0cab2ba1c0_111 = _Cell(value_111)
        value_113 = local_t2p_l214_0cab2ba1c0_111
        value_114 = value_113
        value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_106, value_107, value_108, value_114, True)
        value_116 = value_115
        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_116, True)
        value_118 = not (value_117)
        value_119 = value_118
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_119,))
        local_t2p_l215_d22d0faa12_120 = _Cell(value_120)
        while True:
            value_122 = True
            if not value_122:
                break
            try:
                value_123 = local_t2p_l215_d22d0faa12_120._value if not local_t2p_l215_d22d0faa12_120._state else local_t2p_l215_d22d0faa12_120.get()
                value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_123, True)
                if value_124:
                    def value_125():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        value_126 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                        local_t2p_l216_8c17a7d239_126 = value_126
                        value_128 = local_t2p_l216_8c17a7d239_126
                        value_129 = "getPrototypeOf"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                        value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_128, value_130, True)
                        local_t2p_l217_b4ca42f6f8_131 = value_131
                        value_133 = local_t2p_l216_8c17a7d239_126
                        value_134 = local_t2p_l217_b4ca42f6f8_131
                        value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_133, value_134, True)
                        local_t2p_l218_d0778f7314_135 = value_135
                        value_137 = local_t2p_l218_d0778f7314_135
                        value_138 = local_t2p_l216_8c17a7d239_126
                        value_139 = local_t2p_l217_b4ca42f6f8_131
                        value_140 = local_t2p_l200_41909c15b8_6
                        value_141 = _Cell(value_140)
                        value_142 = _Vector([value_141], 1)
                        local_t2p_l219_02df5149c4_142 = _Cell(value_142)
                        value_144 = local_t2p_l219_02df5149c4_142
                        value_145 = value_144
                        value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_137, value_138, value_139, value_145, True)
                        value_147 = value_146
                        value_148 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                        value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_148, "prototype", True)
                        value_150 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_147, value_149, True)
                        value_151 = not (value_150)
                        value_152 = value_151
                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_152,))
                        local_t2p_l215_d22d0faa12_120._value = value_153
                        local_t2p_l215_d22d0faa12_120._state = 0
                    value_125()
                else:
                    def value_154():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        raise _Break()
                    value_154()
                value_155 = local_t2p_l215_d22d0faa12_120._value if not local_t2p_l215_d22d0faa12_120._state else local_t2p_l215_d22d0faa12_120.get()
                value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_155, True)
                if value_156:
                    def value_157():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        value_158 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                        local_t2p_l220_e44eb8cb0e_158 = value_158
                        value_160 = local_t2p_l220_e44eb8cb0e_158
                        value_161 = "getPrototypeOf"
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_160, value_162, True)
                        local_t2p_l221_d6c300ab65_163 = value_163
                        value_165 = local_t2p_l220_e44eb8cb0e_158
                        value_166 = local_t2p_l221_d6c300ab65_163
                        value_167 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_165, value_166, True)
                        local_t2p_l222_6f0d581dde_167 = value_167
                        value_169 = local_t2p_l222_6f0d581dde_167
                        value_170 = local_t2p_l220_e44eb8cb0e_158
                        value_171 = local_t2p_l221_d6c300ab65_163
                        value_172 = local_t2p_l200_41909c15b8_6
                        value_173 = _Cell(value_172)
                        value_174 = _Vector([value_173], 1)
                        local_t2p_l223_5ab93ccfa9_174 = _Cell(value_174)
                        value_176 = local_t2p_l223_5ab93ccfa9_174
                        value_177 = value_176
                        value_178 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_169, value_170, value_171, value_177, True)
                        value_179 = value_178
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_181 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_179, value_180, True)
                        value_182 = not (value_181)
                        value_183 = value_182
                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
                        local_t2p_l215_d22d0faa12_120._value = value_184
                        local_t2p_l215_d22d0faa12_120._state = 0
                    value_157()
                else:
                    def value_185():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                        raise _Break()
                    value_185()
                raise _Break()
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
        value_186 = local_t2p_l215_d22d0faa12_120._value if not local_t2p_l215_d22d0faa12_120._state else local_t2p_l215_d22d0faa12_120.get()
        value_187 = value_186
        value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_187, True)
        if value_188:
            value_189 = _Vector([], 0)
            local_t2p_l224_cf6aece5de_189 = _Cell(value_189)
            value_191 = local_t2p_l224_cf6aece5de_189
            value_192 = value_191
            value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_192, True)
            raise _Return(value_193)
        else:
            pass
        value_194 = local_t2p_l194_cfeac37c04_0
        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194, True)
        local_t2p_l225_a8efe57cb0_195 = value_195
        value_197 = local_t2p_l225_a8efe57cb0_195
        value_198 = "add"
        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
        value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_197, value_199, True)
        local_t2p_l226_6c9e9c148d_200 = value_200
        value_202 = local_t2p_l225_a8efe57cb0_195
        value_203 = local_t2p_l226_6c9e9c148d_200
        value_204 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_202, value_203, True)
        local_t2p_l227_2d4d13c241_204 = value_204
        value_206 = local_t2p_l227_2d4d13c241_204
        value_207 = local_t2p_l225_a8efe57cb0_195
        value_208 = local_t2p_l226_6c9e9c148d_200
        value_209 = local_t2p_l200_41909c15b8_6
        value_210 = _Cell(value_209)
        value_211 = _Vector([value_210], 1)
        local_t2p_l228_6a7fb1bc94_211 = _Cell(value_211)
        value_213 = local_t2p_l228_6a7fb1bc94_211
        value_214 = value_213
        value_215 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_206, value_207, value_208, value_214, True)
        value_216 = value_215
        value_217 = None
        try:
            try:
                value_219 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l229_5aaa784563_219 = value_219
                value_221 = local_t2p_l229_5aaa784563_219
                value_222 = "entries"
                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                value_224 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_221, value_223, True)
                local_t2p_l230_8e22a7c75d_224 = value_224
                value_226 = local_t2p_l229_5aaa784563_219
                value_227 = local_t2p_l230_8e22a7c75d_224
                value_228 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_226, value_227, True)
                local_t2p_l231_a364d5672e_228 = value_228
                value_230 = local_t2p_l231_a364d5672e_228
                value_231 = local_t2p_l229_5aaa784563_219
                value_232 = local_t2p_l230_8e22a7c75d_224
                def value_233():
                    nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l200_41909c15b8_6, local_t2p_l201_6cec617665_7
                    value_234 = local_t2p_l200_41909c15b8_6
                    value_235 = _Cell(value_234)
                    value_236 = _Vector([value_235], 1)
                    local_t2p_l232_30d45adcf1_236 = _Cell(value_236)
                    value_238 = local_t2p_l232_30d45adcf1_236
                    value_239 = value_238
                    return value_239
                value_240 = value_233()
                value_241 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_230, value_231, value_232, value_240, True)
                value_242 = value_241
                local_t2p_l233_e0ea624ee3_242 = value_242
                value_244 = local_t2p_l233_e0ea624ee3_242
                value_245 = "flatMap"
                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                value_247 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_244, value_246, True)
                local_t2p_l234_99f8724dff_247 = value_247
                value_249 = local_t2p_l233_e0ea624ee3_242
                value_250 = local_t2p_l234_99f8724dff_247
                value_251 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_249, value_250, True)
                local_t2p_l235_26c22d455c_251 = value_251
                value_253 = local_t2p_l235_26c22d455c_251
                value_254 = local_t2p_l233_e0ea624ee3_242
                value_255 = local_t2p_l234_99f8724dff_247
                value_256 = local_t2p_l195_c327a541d6_1
                value_257 = _Cell(value_256)
                value_258 = local_t2p_l201_6cec617665_7
                value_259 = _Cell(value_258)
                def value_260(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_261 = capture0._value if not capture0._state else capture0.get()
                        value_262 = _Cell(value_261)
                        value_263 = capture1._value if not capture1._state else capture1.get()
                        value_264 = _storage._copy_e18b50ad06c684(value_263, True)
                        value_265 = _Cell(value_264)
                        return value_260(value_262, value_265)
                    return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_f07f543e7f), (state, capture0, capture1,))
                value_266 = value_260(value_257, value_259)
                value_267 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_266, True)
                value_268 = _Cell(value_267)
                value_269 = _Vector([value_268], 1)
                local_t2p_l236_fe30b3e5b5_269 = _Cell(value_269)
                value_271 = local_t2p_l236_fe30b3e5b5_269
                value_272 = value_271
                value_273 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_253, value_254, value_255, value_272, True)
                value_274 = value_273
                raise _Return(value_274)
            except _Thrown as value_218:
                raise
        except BaseException as value_218:
            value_217 = value_218
        if not isinstance(value_217, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_217):
                    value_275 = local_t2p_l194_cfeac37c04_0
                    value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275, True)
                    local_t2p_l237_c486ecb3d7_276 = value_276
                    value_278 = local_t2p_l237_c486ecb3d7_276
                    value_279 = "delete"
                    value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                    value_281 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_278, value_280, True)
                    local_t2p_l238_82cc8a8f4f_281 = value_281
                    value_283 = local_t2p_l237_c486ecb3d7_276
                    value_284 = local_t2p_l238_82cc8a8f4f_281
                    value_285 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_283, value_284, True)
                    local_t2p_l239_4a1fc9c484_285 = value_285
                    value_287 = local_t2p_l239_4a1fc9c484_285
                    value_288 = local_t2p_l237_c486ecb3d7_276
                    value_289 = local_t2p_l238_82cc8a8f4f_281
                    value_290 = local_t2p_l200_41909c15b8_6
                    value_291 = _Cell(value_290)
                    value_292 = _Vector([value_291], 1)
                    local_t2p_l240_b2de68daa3_292 = _Cell(value_292)
                    value_294 = local_t2p_l240_b2de68daa3_292
                    value_295 = value_294
                    value_296 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_287, value_288, value_289, value_295, True)
                    value_297 = value_296
            except BaseException as value_218:
                value_217 = value_218
        if value_217 is not None:
            raise value_217
        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_298)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de"
    if not _by_value:
        local_t2p_l241_ea025e53d8_0 = local_t2p_l241_ea025e53d8_0._value if not local_t2p_l241_ea025e53d8_0._state else local_t2p_l241_ea025e53d8_0.get()
        local_t2p_l242_b6edf2537f_1 = local_t2p_l242_b6edf2537f_1._value if not local_t2p_l242_b6edf2537f_1._state else local_t2p_l242_b6edf2537f_1.get()
        local_t2p_l243_ca8ea9adc4_2 = local_t2p_l243_ca8ea9adc4_2._value if not local_t2p_l243_ca8ea9adc4_2._state else local_t2p_l243_ca8ea9adc4_2.get()
        local_t2p_l244_a1c0e986e2_3 = local_t2p_l244_a1c0e986e2_3._value if not local_t2p_l244_a1c0e986e2_3._state else local_t2p_l244_a1c0e986e2_3.get()
        local_t2p_l245_2dbae27358_4 = local_t2p_l245_2dbae27358_4._value if not local_t2p_l245_2dbae27358_4._state else local_t2p_l245_2dbae27358_4.get()
        local_t2p_l246_0cb76d6b74_5 = local_t2p_l246_0cb76d6b74_5._value if not local_t2p_l246_0cb76d6b74_5._state else local_t2p_l246_0cb76d6b74_5.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_a094e120de = True
    try:
        value_7 = local_t2p_l241_ea025e53d8_0
        value_8 = local_t2p_l242_b6edf2537f_1
        value_9 = local_t2p_l246_0cb76d6b74_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l243_ca8ea9adc4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l244_a1c0e986e2_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l245_2dbae27358_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l246_0cb76d6b74_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l246_0cb76d6b74_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = fn_vendor_cosmokit_src_volatile_ts_t2p_fn_2_1aee9b98aa(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a"
    if not _by_value:
        local_t2p_l247_8ba40fafca_0 = local_t2p_l247_8ba40fafca_0._value if not local_t2p_l247_8ba40fafca_0._state else local_t2p_l247_8ba40fafca_0.get()
        local_t2p_l248_babe08786a_1 = local_t2p_l248_babe08786a_1._value if not local_t2p_l248_babe08786a_1._state else local_t2p_l248_babe08786a_1.get()
        local_t2p_l250_56655f14ae_3 = local_t2p_l250_56655f14ae_3._value if not local_t2p_l250_56655f14ae_3._state else local_t2p_l250_56655f14ae_3.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a = True
    try:
        value_5 = local_t2p_l248_babe08786a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l250_56655f14ae_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l247_8ba40fafca_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l250_56655f14ae_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_volatile_ts_createVo_f660bf308d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_f06906444e(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_f06906444e"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_5c591d4dbf = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_693d20311a), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_volatile_ts:1743", "createVolatile", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_f0a8895c02 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_9f0b6ae03b), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_volatile_ts:2149", "isVolatile", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded(state, local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2, local_t2p_l254_9eb1c5a67d_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded"
    if not _by_value:
        local_t2p_l251_ee109d0e5e_0 = local_t2p_l251_ee109d0e5e_0._value if not local_t2p_l251_ee109d0e5e_0._state else local_t2p_l251_ee109d0e5e_0.get()
        local_t2p_l252_8ef0626be3_1 = local_t2p_l252_8ef0626be3_1._value if not local_t2p_l252_8ef0626be3_1._state else local_t2p_l252_8ef0626be3_1.get()
        local_t2p_l254_9eb1c5a67d_3 = local_t2p_l254_9eb1c5a67d_3._value if not local_t2p_l254_9eb1c5a67d_3._state else local_t2p_l254_9eb1c5a67d_3.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded = True
    try:
        value_5 = local_t2p_l252_8ef0626be3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l254_9eb1c5a67d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l251_ee109d0e5e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l254_9eb1c5a67d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_volatile_ts_volatile_206490fe26(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_ad1117ba6c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_4cb7481ded), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_volatile_ts:2585", "volatileEntries", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, local_t2p_l258_e93f55970c_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
        local_t2p_l256_f6bd75e590_1 = local_t2p_l256_f6bd75e590_1._value if not local_t2p_l256_f6bd75e590_1._state else local_t2p_l256_f6bd75e590_1.get()
        local_t2p_l258_e93f55970c_3 = local_t2p_l258_e93f55970c_3._value if not local_t2p_l258_e93f55970c_3._state else local_t2p_l258_e93f55970c_3.get()
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d = True
    try:
        value_5 = local_t2p_l256_f6bd75e590_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l258_e93f55970c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l255_f3b5395029_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l258_e93f55970c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l258_e93f55970c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_vendor_cosmokit_src_volatile_ts_updateVo_ea26848eeb(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028 = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_expo_afd4eed028 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_call_7b1562e64d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_volatile_ts:3505", "updateVolatile", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1 = False
def fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1"
    global _linked_fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_a0ba4b3e62), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_04833615d7), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_b71172fd6c), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd, invoke, clone, state._function_code(fn_vendor_cosmokit_src_volatile_ts_t2p_modu_4e0f11f5fd), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cosmokit/src/volatile.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5 = False
def fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_write_86_7461910ac5 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "write", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f = False
def fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f(state):
    "Generated function: fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f"
    global _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_volatile_ts_t2p_modu_e9f5c8fc1f = True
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

def fn_vendor_cosmokit_src_volatile_ts__initial_2a303eb404(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_volatile_ts__initial_2a303eb404"
    try:
        value_1 = fn_vendor_cosmokit_src_volatile_ts__initial_f9d5411ed1(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
