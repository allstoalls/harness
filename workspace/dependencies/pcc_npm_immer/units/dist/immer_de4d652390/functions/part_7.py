# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_3 = local_t2p_l35_b2aa569bbd_3._value if not local_t2p_l35_b2aa569bbd_3._state else local_t2p_l35_b2aa569bbd_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991, unit_014911dcc996, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ccb05c991 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proto", False, True)
        local_t2p_l36_817f2a98e4_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Ctor", False, True)
        local_t2p_l37_91a9f6584d_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctorString", True, True)
        local_t2p_l38_1ba6fabe56_9 = value_9
        value_11 = local_t2p_l35_b2aa569bbd_3
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        value_13 = not (value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        local_t2p_l39_f5e4bdac94_15 = value_15
        value_17 = local_t2p_l39_f5e4bdac94_15
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_20 = local_t2p_l39_f5e4bdac94_15
            value_19 = value_20
        else:
            value_21 = local_t2p_l35_b2aa569bbd_3
            value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_21, True)
            value_23 = value_22
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = "object"
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_26, True)
            value_28 = not (value_27)
            value_29 = value_28
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
            value_19 = value_30
        value_31 = value_19
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_33 = False
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
            return value_34
        else:
            pass
        value_35 = local_t2p_l36_817f2a98e4_5
        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l40_8779ef86a9_36 = value_36
        value_38 = local_t2p_l40_8779ef86a9_36
        value_39 = "getPrototypeOf"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l41_2e65edf862_41 = value_41
        value_43 = local_t2p_l40_8779ef86a9_36
        value_44 = local_t2p_l41_2e65edf862_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l42_cf6373f4d7_45 = value_45
        value_47 = local_t2p_l42_cf6373f4d7_45
        value_48 = local_t2p_l40_8779ef86a9_36
        value_49 = local_t2p_l41_2e65edf862_41
        value_50 = local_t2p_l35_b2aa569bbd_3
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l43_afdf41e8b9_52 = _Cell(value_52)
        value_54 = local_t2p_l43_afdf41e8b9_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_55, True)
        value_57 = value_56
        value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_57, True)
        value_59 = local_t2p_l36_817f2a98e4_5
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_60, value_61, True)
        value_63 = value_62
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
        local_t2p_l44_98e87f3811_64 = value_64
        value_66 = local_t2p_l44_98e87f3811_64
        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66, True)
        if value_67:
            value_69 = local_t2p_l44_98e87f3811_64
            value_68 = value_69
        else:
            value_70 = local_t2p_l36_817f2a98e4_5
            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
            value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "prototype", True)
            value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_71, value_73, True)
            value_75 = value_74
            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
            value_68 = value_76
        value_77 = value_68
        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_77, True)
        if value_78:
            value_79 = True
            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
            return value_80
        else:
            pass
        value_81 = local_t2p_l37_91a9f6584d_7
        value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "hasOwnProperty", True)
        local_t2p_l45_43479e4ff3_83 = value_83
        value_85 = local_t2p_l45_43479e4ff3_83
        value_86 = "call"
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
        value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_85, value_87, True)
        local_t2p_l46_1d7e83e9bb_88 = value_88
        value_90 = local_t2p_l45_43479e4ff3_83
        value_91 = local_t2p_l46_1d7e83e9bb_88
        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_90, value_91, True)
        local_t2p_l47_e24738c294_92 = value_92
        value_94 = local_t2p_l47_e24738c294_92
        value_95 = local_t2p_l45_43479e4ff3_83
        value_96 = local_t2p_l46_1d7e83e9bb_88
        value_97 = local_t2p_l36_817f2a98e4_5
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = _Cell(value_98)
        value_100 = "constructor"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = _Cell(value_101)
        value_103 = _Vector([value_99, value_102], 2)
        local_t2p_l48_6e13c3f6c3_103 = _Cell(value_103)
        value_105 = local_t2p_l48_6e13c3f6c3_103
        value_106 = value_105
        value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_94, value_95, value_96, value_106, True)
        value_108 = value_107
        local_t2p_l49_dfa465f779_108 = value_108
        value_110 = local_t2p_l49_dfa465f779_108
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
        if value_111:
            value_113 = local_t2p_l36_817f2a98e4_5
            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "constructor", True)
            value_112 = value_115
        else:
            value_116 = local_t2p_l49_dfa465f779_108
            value_112 = value_116
        value_117 = value_112
        value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_117, True)
        value_119 = local_t2p_l37_91a9f6584d_7
        value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119, True)
        value_121 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_122 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_120, value_121, True)
        value_123 = value_122
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
        if value_125:
            value_126 = True
            value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
            return value_127
        else:
            pass
        value_128 = local_t2p_l37_91a9f6584d_7
        value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128, True)
        value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_129, True)
        value_131 = value_130
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
        value_133 = "function"
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
        value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_132, value_134, True)
        value_136 = not (value_135)
        value_137 = value_136
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_137,))
        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138, True)
        if value_139:
            value_140 = False
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_140,))
            return value_141
        else:
            pass
        value_142 = local_t2p_l38_1ba6fabe56_9
        value_143 = state.global____npm_cache_packages_77ff974cddf37ce0f2_baa2ea0370
        value_143 = value_143._value if not value_143._state else value_143.get()
        value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_143, "cachedCtorStrings", True)
        local_t2p_l50_a93244f920_144 = value_144
        value_146 = local_t2p_l50_a93244f920_144
        value_147 = "get"
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
        value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_146, value_148, True)
        local_t2p_l51_495981ac44_149 = value_149
        value_151 = local_t2p_l50_a93244f920_144
        value_152 = local_t2p_l51_495981ac44_149
        value_153 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_151, value_152, True)
        local_t2p_l52_4223434bf1_153 = value_153
        value_155 = local_t2p_l52_4223434bf1_153
        value_156 = local_t2p_l50_a93244f920_144
        value_157 = local_t2p_l51_495981ac44_149
        value_158 = local_t2p_l37_91a9f6584d_7
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        value_160 = _Cell(value_159)
        value_161 = _Vector([value_160], 1)
        local_t2p_l53_5fc9cb59f5_161 = _Cell(value_161)
        value_163 = local_t2p_l53_5fc9cb59f5_161
        value_164 = value_163
        value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_155, value_156, value_157, value_164, True)
        value_166 = value_165
        value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_142, value_166, True)
        value_168 = local_t2p_l38_1ba6fabe56_9
        value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168, True)
        value_170 = 0.0
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_170,))
        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_173 = value_172
        value_174 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_169, value_173, True)
        value_175 = value_174
        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_175,))
        value_177 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_176, True)
        if value_177:
            value_178 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Function", True, True)
            value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, "toString", True)
            local_t2p_l54_0591951947_179 = value_179
            value_181 = local_t2p_l54_0591951947_179
            value_182 = "call"
            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
            value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_181, value_183, True)
            local_t2p_l55_88de113ff7_184 = value_184
            value_186 = local_t2p_l54_0591951947_179
            value_187 = local_t2p_l55_88de113ff7_184
            value_188 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_186, value_187, True)
            local_t2p_l56_3eec12e389_188 = value_188
            value_190 = local_t2p_l56_3eec12e389_188
            value_191 = local_t2p_l54_0591951947_179
            value_192 = local_t2p_l55_88de113ff7_184
            value_193 = local_t2p_l37_91a9f6584d_7
            value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193, True)
            value_195 = _Cell(value_194)
            value_196 = _Vector([value_195], 1)
            local_t2p_l57_b6d032597d_196 = _Cell(value_196)
            value_198 = local_t2p_l57_b6d032597d_196
            value_199 = value_198
            value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_190, value_191, value_192, value_199, True)
            value_201 = value_200
            local_t2p_l58_6c79e4146d_201 = value_201
            value_203 = local_t2p_l38_1ba6fabe56_9
            value_204 = local_t2p_l58_6c79e4146d_201
            value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_203, value_204, True)
            value_206 = local_t2p_l58_6c79e4146d_201
            value_207 = value_206
            value_208 = value_207
            value_209 = state.global____npm_cache_packages_77ff974cddf37ce0f2_baa2ea0370
            value_209 = value_209._value if not value_209._state else value_209.get()
            value_210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_209, "cachedCtorStrings", True)
            local_t2p_l59_1390630493_210 = value_210
            value_212 = local_t2p_l59_1390630493_210
            value_213 = "set"
            value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
            value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_212, value_214, True)
            local_t2p_l60_9f8a8b22eb_215 = value_215
            value_217 = local_t2p_l59_1390630493_210
            value_218 = local_t2p_l60_9f8a8b22eb_215
            value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_217, value_218, True)
            local_t2p_l61_2f58a2b6a6_219 = value_219
            value_221 = local_t2p_l61_2f58a2b6a6_219
            value_222 = local_t2p_l59_1390630493_210
            value_223 = local_t2p_l60_9f8a8b22eb_215
            value_224 = local_t2p_l37_91a9f6584d_7
            value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224, True)
            value_226 = _Cell(value_225)
            value_227 = local_t2p_l38_1ba6fabe56_9
            value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227, True)
            value_229 = _Cell(value_228)
            value_230 = _Vector([value_226, value_229], 2)
            local_t2p_l62_b3013a9588_230 = _Cell(value_230)
            value_232 = local_t2p_l62_b3013a9588_230
            value_233 = value_232
            value_234 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_221, value_222, value_223, value_233, True)
            value_235 = value_234
        else:
            pass
        value_236 = local_t2p_l38_1ba6fabe56_9
        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
        value_238 = state.global____npm_cache_packages_77ff974cddf37ce0f2_dad38cebab
        value_238 = value_238._value if not value_238._state else value_238.get()
        value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_238, "objectCtorString", True)
        value_240 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_237, value_239, True)
        value_241 = value_240
        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_241,))
        return value_242
        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_243
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, local_t2p_l74_dfd2936577_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424"
    if not _by_value:
        local_t2p_l72_8a8b358134_3 = local_t2p_l72_8a8b358134_3._value if not local_t2p_l72_8a8b358134_3._state else local_t2p_l72_8a8b358134_3.get()
        local_t2p_l73_0c46b7f83c_4 = local_t2p_l73_0c46b7f83c_4._value if not local_t2p_l73_0c46b7f83c_4._state else local_t2p_l73_0c46b7f83c_4.get()
        local_t2p_l74_dfd2936577_5 = local_t2p_l74_dfd2936577_5._value if not local_t2p_l74_dfd2936577_5._state else local_t2p_l74_dfd2936577_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424, unit_2bc0b27e3f94, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424 = True
    try:
        value_7 = local_t2p_l74_dfd2936577_5
        local_t2p_l75_8904cfc5f1_7 = value_7
        value_9 = local_t2p_l75_8904cfc5f1_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = True
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
            value_12 = value_14
        else:
            value_15 = local_t2p_l75_8904cfc5f1_7
            value_12 = value_15
        value_16 = value_12
        local_t2p_l76_7abea40ec6_16 = value_16
        def value_18():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_18()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
        value_19 = value_18()
        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701", "getArchtype", 1.0, "", True, True, value_19, True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = local_t2p_l72_8a8b358134_3
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l77_93acd82ba8_24 = _Cell(value_24)
        value_26 = local_t2p_l77_93acd82ba8_24
        value_27 = value_26
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_27, "getArchtype", True, True)
        value_29 = 0.0
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_30, True)
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keys", False, True)
            local_t2p_l78_74f2c69a00_35 = value_35
            value_37 = local_t2p_l78_74f2c69a00_35
            value_38 = local_t2p_l76_7abea40ec6_16
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
            if value_39:
                value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                local_t2p_l79_e582939d8a_41 = value_41
                value_43 = local_t2p_l79_e582939d8a_41
                value_44 = "ownKeys"
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
                local_t2p_l80_57d75c6e32_46 = value_46
                value_48 = local_t2p_l79_e582939d8a_41
                value_49 = local_t2p_l80_57d75c6e32_46
                value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
                local_t2p_l81_ac80d6242e_50 = value_50
                value_52 = local_t2p_l81_ac80d6242e_50
                value_53 = local_t2p_l79_e582939d8a_41
                value_54 = local_t2p_l80_57d75c6e32_46
                value_55 = local_t2p_l72_8a8b358134_3
                value_56 = _Cell(value_55)
                value_57 = _Vector([value_56], 1)
                local_t2p_l82_620cd159b2_57 = _Cell(value_57)
                value_59 = local_t2p_l82_620cd159b2_57
                value_60 = value_59
                value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_60, True)
                value_62 = value_61
                value_40 = value_62
            else:
                value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l83_8862fa430a_63 = value_63
                value_65 = local_t2p_l83_8862fa430a_63
                value_66 = "keys"
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
                local_t2p_l84_b80febd6a6_68 = value_68
                value_70 = local_t2p_l83_8862fa430a_63
                value_71 = local_t2p_l84_b80febd6a6_68
                value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
                local_t2p_l85_d19e62c43f_72 = value_72
                value_74 = local_t2p_l85_d19e62c43f_72
                value_75 = local_t2p_l83_8862fa430a_63
                value_76 = local_t2p_l84_b80febd6a6_68
                value_77 = local_t2p_l72_8a8b358134_3
                value_78 = _Cell(value_77)
                value_79 = _Vector([value_78], 1)
                local_t2p_l86_e42fdd540d_79 = _Cell(value_79)
                value_81 = local_t2p_l86_e42fdd540d_79
                value_82 = value_81
                value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_82, True)
                value_84 = value_83
                value_40 = value_84
            value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_40, True)
            value_86 = local_t2p_l78_74f2c69a00_35
            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
            local_t2p_l87_b8501ed3b0_87 = value_87
            value_89 = local_t2p_l87_b8501ed3b0_87
            value_90 = "forEach"
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
            local_t2p_l88_53a4f681e3_92 = value_92
            value_94 = local_t2p_l87_b8501ed3b0_87
            value_95 = local_t2p_l88_53a4f681e3_92
            value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
            local_t2p_l89_8ab40717a2_96 = value_96
            value_98 = local_t2p_l89_8ab40717a2_96
            value_99 = local_t2p_l87_b8501ed3b0_87
            value_100 = local_t2p_l88_53a4f681e3_92
            value_101 = local_t2p_l72_8a8b358134_3
            value_102 = _Cell(value_101)
            value_103 = local_t2p_l73_0c46b7f83c_4
            value_104 = _Cell(value_103)
            def value_105(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_106 = capture0._value if not capture0._state else capture0.get()
                    value_107 = _storage._copy_e18b50ad06c684(value_106, True)
                    value_108 = _Cell(value_107)
                    value_109 = capture1._value if not capture1._state else capture1.get()
                    value_110 = _storage._copy_e18b50ad06c684(value_109, True)
                    value_111 = _Cell(value_110)
                    return value_105(value_108, value_111)
                return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4), (state, capture0, capture1,))
            value_112 = value_105(value_102, value_104)
            value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_112, True)
            value_114 = _Cell(value_113)
            value_115 = _Vector([value_114], 1)
            local_t2p_l90_7eadb0def4_115 = _Cell(value_115)
            value_117 = local_t2p_l90_7eadb0def4_115
            value_118 = value_117
            value_119 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_118, True)
            value_120 = value_119
        else:
            value_121 = local_t2p_l72_8a8b358134_3
            local_t2p_l91_73f9084c56_121 = value_121
            value_123 = local_t2p_l91_73f9084c56_121
            value_124 = "forEach"
            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
            value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_123, value_125, True)
            local_t2p_l92_887e886a3b_126 = value_126
            value_128 = local_t2p_l91_73f9084c56_121
            value_129 = local_t2p_l92_887e886a3b_126
            value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_128, value_129, True)
            local_t2p_l93_bae8f70828_130 = value_130
            value_132 = local_t2p_l93_bae8f70828_130
            value_133 = local_t2p_l91_73f9084c56_121
            value_134 = local_t2p_l92_887e886a3b_126
            value_135 = local_t2p_l72_8a8b358134_3
            value_136 = _Cell(value_135)
            value_137 = local_t2p_l73_0c46b7f83c_4
            value_138 = _Cell(value_137)
            def value_139(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_140 = capture0._value if not capture0._state else capture0.get()
                    value_141 = _storage._copy_e18b50ad06c684(value_140, True)
                    value_142 = _Cell(value_141)
                    value_143 = capture1._value if not capture1._state else capture1.get()
                    value_144 = _storage._copy_e18b50ad06c684(value_143, True)
                    value_145 = _Cell(value_144)
                    return value_139(value_142, value_145)
                return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de), (state, capture0, capture1,))
            value_146 = value_139(value_136, value_138)
            value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_146, True)
            value_148 = _Cell(value_147)
            value_149 = _Vector([value_148], 1)
            local_t2p_l94_457d2acd90_149 = _Cell(value_149)
            value_151 = local_t2p_l94_457d2acd90_149
            value_152 = value_151
            value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_132, value_133, value_134, value_152, True)
            value_154 = value_153
        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_155
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_3 = local_t2p_l109_9cb708f1bd_3._value if not local_t2p_l109_9cb708f1bd_3._state else local_t2p_l109_9cb708f1bd_3.get()
        local_t2p_l110_ea352cdc7a_4 = local_t2p_l110_ea352cdc7a_4._value if not local_t2p_l110_ea352cdc7a_4._state else local_t2p_l110_ea352cdc7a_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9efdf695ef3d, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701", "getArchtype", 1.0, "", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l109_9cb708f1bd_3
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l111_90fcc95819_12 = _Cell(value_12)
        value_14 = local_t2p_l111_90fcc95819_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "getArchtype", True, True)
        value_17 = 2.0
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_16, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_24 = local_t2p_l109_9cb708f1bd_3
            local_t2p_l112_d2555c70f0_24 = value_24
            value_26 = local_t2p_l112_d2555c70f0_24
            value_27 = "has"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
            local_t2p_l113_2af19f2002_29 = value_29
            value_31 = local_t2p_l112_d2555c70f0_24
            value_32 = local_t2p_l113_2af19f2002_29
            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
            local_t2p_l114_c1b047f1d0_33 = value_33
            value_35 = local_t2p_l114_c1b047f1d0_33
            value_36 = local_t2p_l112_d2555c70f0_24
            value_37 = local_t2p_l113_2af19f2002_29
            value_38 = local_t2p_l110_ea352cdc7a_4
            value_39 = _Cell(value_38)
            value_40 = _Vector([value_39], 1)
            local_t2p_l115_7d3eede67d_40 = _Cell(value_40)
            value_42 = local_t2p_l115_7d3eede67d_40
            value_43 = value_42
            value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_43, True)
            value_45 = value_44
            value_23 = value_45
        else:
            value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "prototype", True)
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "hasOwnProperty", True)
            local_t2p_l116_1b5eaeac14_48 = value_48
            value_50 = local_t2p_l116_1b5eaeac14_48
            value_51 = "call"
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
            value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
            local_t2p_l117_eddef7ff3e_53 = value_53
            value_55 = local_t2p_l116_1b5eaeac14_48
            value_56 = local_t2p_l117_eddef7ff3e_53
            value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
            local_t2p_l118_0f6ac37989_57 = value_57
            value_59 = local_t2p_l118_0f6ac37989_57
            value_60 = local_t2p_l116_1b5eaeac14_48
            value_61 = local_t2p_l117_eddef7ff3e_53
            value_62 = local_t2p_l109_9cb708f1bd_3
            value_63 = _Cell(value_62)
            value_64 = local_t2p_l110_ea352cdc7a_4
            value_65 = _Cell(value_64)
            value_66 = _Vector([value_63, value_65], 2)
            local_t2p_l119_ee62bc8e3f_66 = _Cell(value_66)
            value_68 = local_t2p_l119_ee62bc8e3f_66
            value_69 = value_68
            value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_69, True)
            value_71 = value_70
            value_23 = value_71
        return value_23
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f(state, local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f"
    if not _by_value:
        local_t2p_l548_ea772ff224_3 = local_t2p_l548_ea772ff224_3._value if not local_t2p_l548_ea772ff224_3._state else local_t2p_l548_ea772ff224_3.get()
        local_t2p_l549_ee579b0f4e_4 = local_t2p_l549_ee579b0f4e_4._value if not local_t2p_l549_ee579b0f4e_4._state else local_t2p_l549_ee579b0f4e_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f, unit_014911dcc996, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6866aae31f = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proto", True, True)
        local_t2p_l550_f2642d36b1_6 = value_6
        value_8 = local_t2p_l548_ea772ff224_3
        value_9 = local_t2p_l549_ee579b0f4e_4
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_8, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = 0.0
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = value_20
            return value_21
        else:
            pass
        value_22 = local_t2p_l550_f2642d36b1_6
        value_23 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, "getPrototypeOf", True)
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = local_t2p_l548_ea772ff224_3
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l551_4aa9d21e64_28 = _Cell(value_28)
        value_30 = local_t2p_l551_4aa9d21e64_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_24, value_25, value_31, "getPrototypeOf", True, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_32, True)
        while True:
            value_34 = local_t2p_l550_f2642d36b1_6
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
            value_37 = value_36
            if not value_37:
                break
            try:
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
                local_t2p_l552_26016538c9_38 = value_38
                value_40 = local_t2p_l552_26016538c9_38
                value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l553_2a47907632_41 = value_41
                value_43 = local_t2p_l553_2a47907632_41
                value_44 = "getOwnPropertyDescriptor"
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
                local_t2p_l554_0f472eb6b2_46 = value_46
                value_48 = local_t2p_l553_2a47907632_41
                value_49 = local_t2p_l554_0f472eb6b2_46
                value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
                local_t2p_l555_dfdcbc3755_50 = value_50
                value_52 = local_t2p_l555_dfdcbc3755_50
                value_53 = local_t2p_l553_2a47907632_41
                value_54 = local_t2p_l554_0f472eb6b2_46
                value_55 = local_t2p_l550_f2642d36b1_6
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
                value_57 = _Cell(value_56)
                value_58 = local_t2p_l549_ee579b0f4e_4
                value_59 = _Cell(value_58)
                value_60 = _Vector([value_57, value_59], 2)
                local_t2p_l556_15b400df29_60 = _Cell(value_60)
                value_62 = local_t2p_l556_15b400df29_60
                value_63 = value_62
                value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_63, True)
                value_65 = value_64
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_65, True)
                value_67 = local_t2p_l552_26016538c9_38
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68, True)
                if value_69:
                    value_70 = local_t2p_l552_26016538c9_38
                    value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
                    return value_71
                else:
                    pass
                value_72 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175
                value_72 = value_72._value if not value_72._state else value_72.get()
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, "getPrototypeOf", True)
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_75 = local_t2p_l550_f2642d36b1_6
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
                value_77 = _Cell(value_76)
                value_78 = _Vector([value_77], 1)
                local_t2p_l557_e2803761bd_78 = _Cell(value_78)
                value_80 = local_t2p_l557_e2803761bd_78
                value_81 = value_80
                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_73, value_74, value_81, "getPrototypeOf", True, True)
                local_t2p_l558_a50ee4c0e6_82 = value_82
                value_84 = local_t2p_l550_f2642d36b1_6
                value_85 = local_t2p_l558_a50ee4c0e6_82
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_84, value_85, True)
                value_87 = local_t2p_l558_a50ee4c0e6_82
                value_88 = value_87
                value_89 = value_88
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
        value_90 = 0.0
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_90,))
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_93 = value_92
        return value_93
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_94
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l729_b24802e782_1 = _Cell(value_1)
        value_3 = local_t2p_l729_b24802e782_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l731_e461b371ea_1 = _Cell(value_1)
        value_3 = local_t2p_l731_e461b371ea_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365"
    if not _by_value:
        local_t2p_l793_344a959441_0 = local_t2p_l793_344a959441_0._value if not local_t2p_l793_344a959441_0._state else local_t2p_l793_344a959441_0.get()
        local_t2p_l794_27b0d47a26_1 = local_t2p_l794_27b0d47a26_1._value if not local_t2p_l794_27b0d47a26_1._state else local_t2p_l794_27b0d47a26_1.get()
        local_t2p_l796_5bc983b448_3 = local_t2p_l796_5bc983b448_3._value if not local_t2p_l796_5bc983b448_3._state else local_t2p_l796_5bc983b448_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365 = True
    try:
        value_5 = local_t2p_l794_27b0d47a26_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l796_5bc983b448_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l793_344a959441_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l796_5bc983b448_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l796_5bc983b448_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_13, 1.0, True)
        value_15 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_c07ddd0e55(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, local_t2p_l855_9448e4b991_2, local_t2p_l856_5b0935ece8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8"
    if not _by_value:
        local_t2p_l853_a16b08583d_0 = local_t2p_l853_a16b08583d_0._value if not local_t2p_l853_a16b08583d_0._state else local_t2p_l853_a16b08583d_0.get()
        local_t2p_l854_15d1a88b43_1 = local_t2p_l854_15d1a88b43_1._value if not local_t2p_l854_15d1a88b43_1._state else local_t2p_l854_15d1a88b43_1.get()
        local_t2p_l856_5b0935ece8_3 = local_t2p_l856_5b0935ece8_3._value if not local_t2p_l856_5b0935ece8_3._state else local_t2p_l856_5b0935ece8_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, unit_51fda80c043a, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8 = True
    try:
        value_5 = local_t2p_l854_15d1a88b43_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l856_5b0935ece8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l853_a16b08583d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l856_5b0935ece8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_a66038e3b4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42(state, local_t2p_l869_068c6b426f_0, local_t2p_l870_1c97df3b8c_1, local_t2p_l871_93477ab4a2_2, local_t2p_l872_b37558516d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42"
    if not _by_value:
        local_t2p_l869_068c6b426f_0 = local_t2p_l869_068c6b426f_0._value if not local_t2p_l869_068c6b426f_0._state else local_t2p_l869_068c6b426f_0.get()
        local_t2p_l870_1c97df3b8c_1 = local_t2p_l870_1c97df3b8c_1._value if not local_t2p_l870_1c97df3b8c_1._state else local_t2p_l870_1c97df3b8c_1.get()
        local_t2p_l872_b37558516d_3 = local_t2p_l872_b37558516d_3._value if not local_t2p_l872_b37558516d_3._state else local_t2p_l872_b37558516d_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42, unit_51fda80c043a, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42 = True
    try:
        value_5 = local_t2p_l870_1c97df3b8c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l872_b37558516d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l869_068c6b426f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l872_b37558516d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_a4d87e9e5f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, local_t2p_l881_b4a7eb71be_0, local_t2p_l882_9d551eadc5_1, local_t2p_l883_04753322ef_2, local_t2p_l884_c044311f5f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94"
    if not _by_value:
        local_t2p_l881_b4a7eb71be_0 = local_t2p_l881_b4a7eb71be_0._value if not local_t2p_l881_b4a7eb71be_0._state else local_t2p_l881_b4a7eb71be_0.get()
        local_t2p_l882_9d551eadc5_1 = local_t2p_l882_9d551eadc5_1._value if not local_t2p_l882_9d551eadc5_1._state else local_t2p_l882_9d551eadc5_1.get()
        local_t2p_l884_c044311f5f_3 = local_t2p_l884_c044311f5f_3._value if not local_t2p_l884_c044311f5f_3._state else local_t2p_l884_c044311f5f_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94 = True
    try:
        value_5 = local_t2p_l882_9d551eadc5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l884_c044311f5f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l881_b4a7eb71be_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l884_c044311f5f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l884_c044311f5f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l884_c044311f5f_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn____npm_cache_packages_77ff974cddf37ce0f2_ed3b03d424(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f(state, local_t2p_l959_2bb5b029e5_0, local_t2p_l960_822107ecc4_1, local_t2p_l961_2d46d8b4ae_2, local_t2p_l962_0bd80b9ec5_3, local_t2p_l963_56f6105e34_4, local_t2p_l964_7a71a6f838_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f"
    if not _by_value:
        local_t2p_l963_56f6105e34_4 = local_t2p_l963_56f6105e34_4._value if not local_t2p_l963_56f6105e34_4._state else local_t2p_l963_56f6105e34_4.get()
        local_t2p_l964_7a71a6f838_5 = local_t2p_l964_7a71a6f838_5._value if not local_t2p_l964_7a71a6f838_5._state else local_t2p_l964_7a71a6f838_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f, unit_014911dcc996, unit_29c5323b51b8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_76991e6ba1af, unit_96befe66df6e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e2be5241c219, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dcc1b79d9f = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "source", False, True)
        local_t2p_l965_1be1a4cd78_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l966_8e3c83d514_9 = value_9
        value_11 = local_t2p_l964_7a71a6f838_5
        value_12 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_12, "DRAFT_STATE", True)
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_13, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = local_t2p_l963_56f6105e34_4
            return value_18
        else:
            pass
        value_19 = local_t2p_l965_1be1a4cd78_7
        def value_20():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_20()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_21 = value_20()
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_21, True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = local_t2p_l963_56f6105e34_4
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l967_d5ebaad8cd_26 = _Cell(value_26)
        value_28 = local_t2p_l967_d5ebaad8cd_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_29, "latest", True, True)
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_30, True)
        def value_32():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_32()
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
        value_33 = value_32()
        value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913", "has", 2.0, "", True, True, value_33, True)
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = local_t2p_l965_1be1a4cd78_7
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l964_7a71a6f838_5
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_38, value_40], 2)
        local_t2p_l968_65a52202e9_41 = _Cell(value_41)
        value_43 = local_t2p_l968_65a52202e9_41
        value_44 = value_43
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_35, value_44, "has", True, True)
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        value_47 = not (value_46)
        value_48 = value_47
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
        if value_50:
            def value_51():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_51()
                return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_32d93cf971), (state, ))
            value_52 = value_51()
            value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16124", "readPropFromProto", 3.0, "", True, True, value_52, True)
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_55 = local_t2p_l963_56f6105e34_4
            value_56 = _Cell(value_55)
            value_57 = local_t2p_l965_1be1a4cd78_7
            value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
            value_59 = _Cell(value_58)
            value_60 = local_t2p_l964_7a71a6f838_5
            value_61 = _Cell(value_60)
            value_62 = _Vector([value_56, value_59, value_61], 3)
            local_t2p_l969_1e297a988f_62 = _Cell(value_62)
            value_64 = local_t2p_l969_1e297a988f_62
            value_65 = value_64
            value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_53, value_54, value_65, "readPropFromProto", True, True)
            return value_66
        else:
            pass
        value_67 = local_t2p_l966_8e3c83d514_9
        value_68 = local_t2p_l965_1be1a4cd78_7
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        value_70 = local_t2p_l964_7a71a6f838_5
        value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_69, value_70, True)
        value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_71, True)
        value_73 = local_t2p_l963_56f6105e34_4
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "finalized_", True)
        local_t2p_l970_28eefd140d_74 = value_74
        value_76 = local_t2p_l970_28eefd140d_74
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
        if value_77:
            value_79 = local_t2p_l970_28eefd140d_74
            value_78 = value_79
        else:
            def value_80():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_80()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
            value_81 = value_80()
            value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_81, True)
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_84 = local_t2p_l966_8e3c83d514_9
            value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84, True)
            value_86 = _Cell(value_85)
            value_87 = _Vector([value_86], 1)
            local_t2p_l971_7d5ffef7e2_87 = _Cell(value_87)
            value_89 = local_t2p_l971_7d5ffef7e2_87
            value_90 = value_89
            value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_82, value_83, value_90, "isDraftable", True, True)
            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
            value_93 = not (value_92)
            value_94 = value_93
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
            value_78 = value_95
        value_96 = value_78
        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_96, True)
        if value_97:
            value_98 = local_t2p_l966_8e3c83d514_9
            value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
            return value_99
        else:
            pass
        value_100 = local_t2p_l966_8e3c83d514_9
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
        def value_102():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_102()
            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565), (state, ))
        value_103 = value_102()
        value_104 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:15986", "peek", 2.0, "", True, True, value_103, True)
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_106 = local_t2p_l963_56f6105e34_4
        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "base_", True)
        value_108 = _Cell(value_107)
        value_109 = local_t2p_l964_7a71a6f838_5
        value_110 = _Cell(value_109)
        value_111 = _Vector([value_108, value_110], 2)
        local_t2p_l972_aad8dd7193_111 = _Cell(value_111)
        value_113 = local_t2p_l972_aad8dd7193_111
        value_114 = value_113
        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_104, value_105, value_114, "peek", True, True)
        value_116 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_101, value_115, True)
        value_117 = value_116
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_117,))
        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_118, True)
        if value_119:
            def value_120():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_120()
                return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8), (state, ))
            value_121 = value_120()
            value_122 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16922", "prepareCopy", 1.0, "", True, True, value_121, True)
            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_124 = local_t2p_l963_56f6105e34_4
            value_125 = _Cell(value_124)
            value_126 = _Vector([value_125], 1)
            local_t2p_l973_88efa1536a_126 = _Cell(value_126)
            value_128 = local_t2p_l973_88efa1536a_126
            value_129 = value_128
            value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_122, value_123, value_129, "prepareCopy", True, True)
            value_131 = local_t2p_l963_56f6105e34_4
            value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, "copy_", True)
            local_t2p_l974_6c445a6902_132 = value_132
            value_134 = local_t2p_l964_7a71a6f838_5
            local_t2p_l975_343ca477a0_134 = value_134
            def value_136():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_136()
                return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57), (state, ))
            value_137 = value_136()
            value_138 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22449", "createProxy", 2.0, "", True, True, value_137, True)
            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_140 = local_t2p_l966_8e3c83d514_9
            value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
            value_142 = _Cell(value_141)
            value_143 = local_t2p_l963_56f6105e34_4
            value_144 = _Cell(value_143)
            value_145 = _Vector([value_142, value_144], 2)
            local_t2p_l976_f1addb610b_145 = _Cell(value_145)
            value_147 = local_t2p_l976_f1addb610b_145
            value_148 = value_147
            value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_138, value_139, value_148, "createProxy", True, True)
            local_t2p_l977_5ddcbbd744_149 = value_149
            value_151 = local_t2p_l974_6c445a6902_132
            value_152 = local_t2p_l975_343ca477a0_134
            value_153 = local_t2p_l977_5ddcbbd744_149
            value_154 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_151, value_152, value_153, True, True)
            value_155 = local_t2p_l977_5ddcbbd744_149
            value_156 = value_155
            value_157 = value_156
            return value_157
        else:
            pass
        value_158 = local_t2p_l966_8e3c83d514_9
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        return value_159
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_160
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3(state, local_t2p_l989_7163d6439f_0, local_t2p_l990_71e5d6f3a1_1, local_t2p_l991_c63456b38a_2, local_t2p_l992_84ffb169fd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3"
    if not _by_value:
        local_t2p_l989_7163d6439f_0 = local_t2p_l989_7163d6439f_0._value if not local_t2p_l989_7163d6439f_0._state else local_t2p_l989_7163d6439f_0.get()
        local_t2p_l990_71e5d6f3a1_1 = local_t2p_l990_71e5d6f3a1_1._value if not local_t2p_l990_71e5d6f3a1_1._state else local_t2p_l990_71e5d6f3a1_1.get()
        local_t2p_l991_c63456b38a_2 = local_t2p_l991_c63456b38a_2._value if not local_t2p_l991_c63456b38a_2._state else local_t2p_l991_c63456b38a_2.get()
        local_t2p_l992_84ffb169fd_3 = local_t2p_l992_84ffb169fd_3._value if not local_t2p_l992_84ffb169fd_3._state else local_t2p_l992_84ffb169fd_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3, unit_51fda80c043a, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3 = True
    try:
        value_5 = local_t2p_l992_84ffb169fd_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l989_7163d6439f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l990_71e5d6f3a1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l991_c63456b38a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l992_84ffb169fd_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l992_84ffb169fd_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_4acca3f6f1(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424(state, local_t2p_l993_41c02d6681_0, local_t2p_l994_e408dcbc06_1, local_t2p_l995_e0740b51c7_2, local_t2p_l996_fe74c5e2ac_3, local_t2p_l997_2b492acdb8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424"
    if not _by_value:
        local_t2p_l997_2b492acdb8_4 = local_t2p_l997_2b492acdb8_4._value if not local_t2p_l997_2b492acdb8_4._state else local_t2p_l997_2b492acdb8_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l998_cf72a4614e_6 = value_6
        value_8 = local_t2p_l998_cf72a4614e_6
        value_9 = "ownKeys"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l999_3cd42adecc_11 = value_11
        value_13 = local_t2p_l998_cf72a4614e_6
        value_14 = local_t2p_l999_3cd42adecc_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1000_690feb8b54_15 = value_15
        value_17 = local_t2p_l1000_690feb8b54_15
        value_18 = local_t2p_l998_cf72a4614e_6
        value_19 = local_t2p_l999_3cd42adecc_11
        def value_20():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_20()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_21 = value_20()
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_21, True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = local_t2p_l997_2b492acdb8_4
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l1001_6a48753693_26 = _Cell(value_26)
        value_28 = local_t2p_l1001_6a48753693_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_29, "latest", True, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l1002_a29de88e82_32 = _Cell(value_32)
        value_34 = local_t2p_l1002_a29de88e82_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_35, True)
        value_37 = value_36
        return value_37
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52(state, local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1, local_t2p_l1021_4bcb4f8976_2, local_t2p_l1022_a0269abee9_3, local_t2p_l1023_c295018892_4, local_t2p_l1024_b77f686448_5, local_t2p_l1025_d9659c70bd_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52"
    if not _by_value:
        local_t2p_l1023_c295018892_4 = local_t2p_l1023_c295018892_4._value if not local_t2p_l1023_c295018892_4._state else local_t2p_l1023_c295018892_4.get()
        local_t2p_l1024_b77f686448_5 = local_t2p_l1024_b77f686448_5._value if not local_t2p_l1024_b77f686448_5._state else local_t2p_l1024_b77f686448_5.get()
        local_t2p_l1025_d9659c70bd_6 = local_t2p_l1025_d9659c70bd_6._value if not local_t2p_l1025_d9659c70bd_6._state else local_t2p_l1025_d9659c70bd_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52, unit_014911dcc996, unit_29c5323b51b8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_de913ad79b15, unit_e2be5241c219, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c3068ade52 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
        local_t2p_l1026_e9986fd524_8 = value_8
        value_10 = local_t2p_l1026_e9986fd524_8
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16465", "getDescriptorFromProto", 2.0, "", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_15():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_15()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_16 = value_15()
        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l1023_c295018892_4
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l1027_13f322c0dc_21 = _Cell(value_21)
        value_23 = local_t2p_l1027_13f322c0dc_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_24, "latest", True, True)
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l1024_b77f686448_5
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_26, value_28], 2)
        local_t2p_l1028_479a90378c_29 = _Cell(value_29)
        value_31 = local_t2p_l1028_479a90378c_29
        value_32 = value_31
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_32, "getDescriptorFromProto", True, True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_33, True)
        value_35 = local_t2p_l1026_e9986fd524_8
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        local_t2p_l1029_2426763fb3_36 = value_36
        value_38 = local_t2p_l1029_2426763fb3_36
        value_39 = value_38.tag
        value_40 = value_39 == 0
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l1029_2426763fb3_36
            value_43 = value_42.tag
            value_44 = value_43 == 1
            value_41 = value_44
        if value_41:
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_45 = value_46
        else:
            value_47 = local_t2p_l1029_2426763fb3_36
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "set", True)
            value_45 = value_48
        value_49 = value_45
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
        if value_50:
            value_51 = local_t2p_l1026_e9986fd524_8
            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "set", True)
            local_t2p_l1030_27ce635381_53 = value_53
            value_55 = local_t2p_l1030_27ce635381_53
            value_56 = "call"
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
            value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
            local_t2p_l1031_6529ea265b_58 = value_58
            value_60 = local_t2p_l1030_27ce635381_53
            value_61 = local_t2p_l1031_6529ea265b_58
            value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
            local_t2p_l1032_ef2c76b35d_62 = value_62
            value_64 = local_t2p_l1032_ef2c76b35d_62
            value_65 = local_t2p_l1030_27ce635381_53
            value_66 = local_t2p_l1031_6529ea265b_58
            value_67 = local_t2p_l1023_c295018892_4
            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "draft_", True)
            value_69 = _Cell(value_68)
            value_70 = local_t2p_l1025_d9659c70bd_6
            value_71 = _Cell(value_70)
            value_72 = _Vector([value_69, value_71], 2)
            local_t2p_l1033_2226c52d3e_72 = _Cell(value_72)
            value_74 = local_t2p_l1033_2226c52d3e_72
            value_75 = value_74
            value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_75, True)
            value_77 = value_76
            value_78 = True
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
            return value_79
        else:
            pass
        value_80 = local_t2p_l1023_c295018892_4
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "modified_", True)
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
        value_83 = not (value_82)
        value_84 = value_83
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
        if value_86:
            value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "current2", False, True)
            local_t2p_l1034_89709077ed_87 = value_87
            value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "currentState", False, True)
            local_t2p_l1035_96afe2a29e_89 = value_89
            value_91 = local_t2p_l1034_89709077ed_87
            def value_92():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_92()
                return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_ab64b8d565), (state, ))
            value_93 = value_92()
            value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:15986", "peek", 2.0, "", True, True, value_93, True)
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            def value_96():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_96()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
            value_97 = value_96()
            value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_97, True)
            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_100 = local_t2p_l1023_c295018892_4
            value_101 = _Cell(value_100)
            value_102 = _Vector([value_101], 1)
            local_t2p_l1036_fc230e2556_102 = _Cell(value_102)
            value_104 = local_t2p_l1036_fc230e2556_102
            value_105 = value_104
            value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_98, value_99, value_105, "latest", True, True)
            value_107 = _Cell(value_106)
            value_108 = local_t2p_l1024_b77f686448_5
            value_109 = _Cell(value_108)
            value_110 = _Vector([value_107, value_109], 2)
            local_t2p_l1037_810c09e7d3_110 = _Cell(value_110)
            value_112 = local_t2p_l1037_810c09e7d3_110
            value_113 = value_112
            value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_94, value_95, value_113, "peek", True, True)
            value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_114, True)
            value_116 = local_t2p_l1035_96afe2a29e_89
            value_117 = local_t2p_l1034_89709077ed_87
            value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
            local_t2p_l1038_e517f62b16_118 = value_118
            value_120 = local_t2p_l1038_e517f62b16_118
            value_121 = value_120.tag
            value_122 = value_121 == 0
            value_123 = value_122
            if not value_122:
                value_124 = local_t2p_l1038_e517f62b16_118
                value_125 = value_124.tag
                value_126 = value_125 == 1
                value_123 = value_126
            if value_123:
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_127 = value_128
            else:
                value_129 = local_t2p_l1038_e517f62b16_118
                value_130 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
                value_130 = value_130._value if not value_130._state else value_130.get()
                value_131 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_130, "DRAFT_STATE", True)
                value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_129, value_131, True)
                value_127 = value_132
            value_133 = value_127
            value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_116, value_133, True)
            value_135 = local_t2p_l1035_96afe2a29e_89
            value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135, True)
            local_t2p_l1039_1785849b0e_136 = value_136
            value_138 = local_t2p_l1039_1785849b0e_136
            value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138, True)
            if value_139:
                value_141 = local_t2p_l1035_96afe2a29e_89
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
                value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_142, "base_", True)
                value_144 = local_t2p_l1025_d9659c70bd_6
                value_145 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_143, value_144, True)
                value_146 = value_145
                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_146,))
                value_140 = value_147
            else:
                value_148 = local_t2p_l1039_1785849b0e_136
                value_140 = value_148
            value_149 = value_140
            value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_149, True)
            if value_150:
                value_151 = local_t2p_l1023_c295018892_4
                value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "copy_", True)
                local_t2p_l1040_4a3a623d6b_152 = value_152
                value_154 = local_t2p_l1024_b77f686448_5
                local_t2p_l1041_ac7d1b4b58_154 = value_154
                value_156 = local_t2p_l1025_d9659c70bd_6
                local_t2p_l1042_a61ab5391d_156 = value_156
                value_158 = local_t2p_l1040_4a3a623d6b_152
                value_159 = local_t2p_l1041_ac7d1b4b58_154
                value_160 = local_t2p_l1042_a61ab5391d_156
                value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_158, value_159, value_160, True, True)
                value_162 = local_t2p_l1042_a61ab5391d_156
                value_163 = value_162
                value_164 = value_163
                value_165 = local_t2p_l1023_c295018892_4
                value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_165, "assigned_", True)
                local_t2p_l1043_5ebca06a31_166 = value_166
                value_168 = local_t2p_l1024_b77f686448_5
                local_t2p_l1044_8a09be45bd_168 = value_168
                value_170 = False
                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                local_t2p_l1045_ab2d5a769b_171 = value_171
                value_173 = local_t2p_l1043_5ebca06a31_166
                value_174 = local_t2p_l1044_8a09be45bd_168
                value_175 = local_t2p_l1045_ab2d5a769b_171
                value_176 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_173, value_174, value_175, True, True)
                value_177 = local_t2p_l1045_ab2d5a769b_171
                value_178 = value_177
                value_179 = value_178
                value_180 = True
                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_180,))
                return value_181
            else:
                pass
            def value_182():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_182()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_6cf112d395), (state, ))
            value_183 = value_182()
            value_184 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4405", "is", 2.0, "", True, True, value_183, True)
            value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_186 = local_t2p_l1025_d9659c70bd_6
            value_187 = _Cell(value_186)
            value_188 = local_t2p_l1034_89709077ed_87
            value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
            value_190 = _Cell(value_189)
            value_191 = _Vector([value_187, value_190], 2)
            local_t2p_l1046_8a5979f102_191 = _Cell(value_191)
            value_193 = local_t2p_l1046_8a5979f102_191
            value_194 = value_193
            value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_184, value_185, value_194, "is", True, True)
            local_t2p_l1047_ebda1aa032_195 = value_195
            value_197 = local_t2p_l1047_ebda1aa032_195
            value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_197, True)
            if value_198:
                value_200 = local_t2p_l1025_d9659c70bd_6
                value_201 = 0.0
                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_201,))
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_204 = value_203
                value_205 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_200, value_204, True)
                value_206 = not (value_205)
                value_207 = value_206
                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_207,))
                local_t2p_l1048_766e164b27_208 = value_208
                value_210 = local_t2p_l1048_766e164b27_208
                value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_210, True)
                if value_211:
                    value_213 = local_t2p_l1048_766e164b27_208
                    value_212 = value_213
                else:
                    def value_214():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_214()
                        return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
                    value_215 = value_214()
                    value_216 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913", "has", 2.0, "", True, True, value_215, True)
                    value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_218 = local_t2p_l1023_c295018892_4
                    value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_218, "base_", True)
                    value_220 = _Cell(value_219)
                    value_221 = local_t2p_l1024_b77f686448_5
                    value_222 = _Cell(value_221)
                    value_223 = _Vector([value_220, value_222], 2)
                    local_t2p_l1049_1a0bc7ea77_223 = _Cell(value_223)
                    value_225 = local_t2p_l1049_1a0bc7ea77_223
                    value_226 = value_225
                    value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_216, value_217, value_226, "has", True, True)
                    value_212 = value_227
                value_228 = value_212
                value_199 = value_228
            else:
                value_229 = local_t2p_l1047_ebda1aa032_195
                value_199 = value_229
            value_230 = value_199
            value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_230, True)
            if value_231:
                value_232 = True
                value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_232,))
                return value_233
            else:
                pass
            def value_234():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_234()
                return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8), (state, ))
            value_235 = value_234()
            value_236 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16922", "prepareCopy", 1.0, "", True, True, value_235, True)
            value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_238 = local_t2p_l1023_c295018892_4
            value_239 = _Cell(value_238)
            value_240 = _Vector([value_239], 1)
            local_t2p_l1050_c6e972a369_240 = _Cell(value_240)
            value_242 = local_t2p_l1050_c6e972a369_240
            value_243 = value_242
            value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_236, value_237, value_243, "prepareCopy", True, True)
            def value_245():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_245()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
            value_246 = value_245()
            value_247 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767", "markChanged", 1.0, "", True, True, value_246, True)
            value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_249 = local_t2p_l1023_c295018892_4
            value_250 = _Cell(value_249)
            value_251 = _Vector([value_250], 1)
            local_t2p_l1051_c275c7fbfe_251 = _Cell(value_251)
            value_253 = local_t2p_l1051_c275c7fbfe_251
            value_254 = value_253
            value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_247, value_248, value_254, "markChanged", True, True)
        else:
            pass
        value_256 = local_t2p_l1023_c295018892_4
        value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_256, "copy_", True)
        value_258 = local_t2p_l1024_b77f686448_5
        value_259 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_257, value_258, True)
        value_260 = local_t2p_l1025_d9659c70bd_6
        value_261 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_259, value_260, True)
        value_262 = value_261
        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_262,))
        local_t2p_l1052_78b45c0cec_263 = value_263
        value_265 = local_t2p_l1052_78b45c0cec_263
        value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_265, True)
        if value_266:
            value_268 = local_t2p_l1025_d9659c70bd_6
            value_269 = 0.0
            value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_269,))
            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_272 = value_271
            value_273 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_268, value_272, True)
            value_274 = not (value_273)
            value_275 = value_274
            value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
            local_t2p_l1053_2918442e62_276 = value_276
            value_278 = local_t2p_l1053_2918442e62_276
            value_279 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_278, True)
            if value_279:
                value_281 = local_t2p_l1053_2918442e62_276
                value_280 = value_281
            else:
                value_282 = local_t2p_l1023_c295018892_4
                value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_282, "copy_", True)
                value_284 = local_t2p_l1024_b77f686448_5
                value_285 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_283, value_284, True)
                value_286 = value_285
                value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_286,))
                value_280 = value_287
            value_288 = value_280
            value_267 = value_288
        else:
            value_289 = local_t2p_l1052_78b45c0cec_263
            value_267 = value_289
        value_290 = value_267
        local_t2p_l1054_6d22659b4b_290 = value_290
        value_292 = local_t2p_l1054_6d22659b4b_290
        value_293 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_292, True)
        if value_293:
            value_295 = local_t2p_l1054_6d22659b4b_290
            value_294 = value_295
        else:
            value_296 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
            local_t2p_l1055_c754651b30_296 = value_296
            value_298 = local_t2p_l1055_c754651b30_296
            value_299 = "isNaN"
            value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
            value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_298, value_300, True)
            local_t2p_l1056_07a6cac437_301 = value_301
            value_303 = local_t2p_l1055_c754651b30_296
            value_304 = local_t2p_l1056_07a6cac437_301
            value_305 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_303, value_304, True)
            local_t2p_l1057_38a370793d_305 = value_305
            value_307 = local_t2p_l1057_38a370793d_305
            value_308 = local_t2p_l1055_c754651b30_296
            value_309 = local_t2p_l1056_07a6cac437_301
            value_310 = local_t2p_l1025_d9659c70bd_6
            value_311 = _Cell(value_310)
            value_312 = _Vector([value_311], 1)
            local_t2p_l1058_45c2ad1b1e_312 = _Cell(value_312)
            value_314 = local_t2p_l1058_45c2ad1b1e_312
            value_315 = value_314
            value_316 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_307, value_308, value_309, value_315, True)
            value_317 = value_316
            local_t2p_l1059_28710943fe_317 = value_317
            value_319 = local_t2p_l1059_28710943fe_317
            value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_319, True)
            if value_320:
                value_322 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                local_t2p_l1060_b52a25be5c_322 = value_322
                value_324 = local_t2p_l1060_b52a25be5c_322
                value_325 = "isNaN"
                value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
                value_327 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_324, value_326, True)
                local_t2p_l1061_5e89641294_327 = value_327
                value_329 = local_t2p_l1060_b52a25be5c_322
                value_330 = local_t2p_l1061_5e89641294_327
                value_331 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_329, value_330, True)
                local_t2p_l1062_6b4fc901c6_331 = value_331
                value_333 = local_t2p_l1062_6b4fc901c6_331
                value_334 = local_t2p_l1060_b52a25be5c_322
                value_335 = local_t2p_l1061_5e89641294_327
                value_336 = local_t2p_l1023_c295018892_4
                value_337 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_336, "copy_", True)
                value_338 = local_t2p_l1024_b77f686448_5
                value_339 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_337, value_338, True)
                value_340 = _Cell(value_339)
                value_341 = _Vector([value_340], 1)
                local_t2p_l1063_0832bcb60b_341 = _Cell(value_341)
                value_343 = local_t2p_l1063_0832bcb60b_341
                value_344 = value_343
                value_345 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_333, value_334, value_335, value_344, True)
                value_346 = value_345
                value_321 = value_346
            else:
                value_347 = local_t2p_l1059_28710943fe_317
                value_321 = value_347
            value_348 = value_321
            value_294 = value_348
        value_349 = value_294
        value_350 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_349, True)
        if value_350:
            value_351 = True
            value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_351,))
            return value_352
        else:
            pass
        value_353 = local_t2p_l1023_c295018892_4
        value_354 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_353, "copy_", True)
        local_t2p_l1064_86bb99a3f7_354 = value_354
        value_356 = local_t2p_l1024_b77f686448_5
        local_t2p_l1065_b6437e2bdf_356 = value_356
        value_358 = local_t2p_l1025_d9659c70bd_6
        local_t2p_l1066_a9cef2f0ee_358 = value_358
        value_360 = local_t2p_l1064_86bb99a3f7_354
        value_361 = local_t2p_l1065_b6437e2bdf_356
        value_362 = local_t2p_l1066_a9cef2f0ee_358
        value_363 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_360, value_361, value_362, True, True)
        value_364 = local_t2p_l1066_a9cef2f0ee_358
        value_365 = value_364
        value_366 = value_365
        value_367 = local_t2p_l1023_c295018892_4
        value_368 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_367, "assigned_", True)
        local_t2p_l1067_c3e4b71e2a_368 = value_368
        value_370 = local_t2p_l1024_b77f686448_5
        local_t2p_l1068_9c6f4a6a20_370 = value_370
        value_372 = True
        value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_372,))
        local_t2p_l1069_35e641afb9_373 = value_373
        value_375 = local_t2p_l1067_c3e4b71e2a_368
        value_376 = local_t2p_l1068_9c6f4a6a20_370
        value_377 = local_t2p_l1069_35e641afb9_373
        value_378 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_375, value_376, value_377, True, True)
        value_379 = local_t2p_l1069_35e641afb9_373
        value_380 = value_379
        value_381 = value_380
        value_382 = True
        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_382,))
        return value_383
        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_384
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58(state, local_t2p_l1138_803c20f5a9_0, local_t2p_l1139_adc0719576_1, local_t2p_l1140_d1dba124eb_2, local_t2p_l1141_7fa8b14fcb_3, local_t2p_l1142_1894439895_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58"
    if not _by_value:
        local_t2p_l1138_803c20f5a9_0 = local_t2p_l1138_803c20f5a9_0._value if not local_t2p_l1138_803c20f5a9_0._state else local_t2p_l1138_803c20f5a9_0.get()
        local_t2p_l1139_adc0719576_1 = local_t2p_l1139_adc0719576_1._value if not local_t2p_l1139_adc0719576_1._state else local_t2p_l1139_adc0719576_1.get()
        local_t2p_l1142_1894439895_4 = local_t2p_l1142_1894439895_4._value if not local_t2p_l1142_1894439895_4._state else local_t2p_l1142_1894439895_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arguments", True, True)
        local_t2p_l1143_8eebfb4069_6 = value_6
        value_8 = local_t2p_l1143_8eebfb4069_6
        value_9 = local_t2p_l1139_adc0719576_1
        value_10 = _Vector([], 0)
        local_t2p_l1144_c87b11c899_10 = _Cell(value_10)
        value_12 = local_t2p_l1144_c87b11c899_10
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_9, value_13, True, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_15, True)
        value_17 = local_t2p_l1143_8eebfb4069_6
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_17, "arguments", True)
        local_t2p_l1145_410750a4d8_18 = value_18
        value_20 = 0.0
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
        local_t2p_l1146_cfff42b6f7_21 = value_21
        value_23 = local_t2p_l1143_8eebfb4069_6
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, "arguments", True)
        value_25 = 0.0
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
        value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_24, value_26, True)
        value_28 = 0.0
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
        value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_27, value_29, True)
        local_t2p_l1147_0f0441cc3f_30 = value_30
        value_32 = local_t2p_l1145_410750a4d8_18
        value_33 = local_t2p_l1146_cfff42b6f7_21
        value_34 = local_t2p_l1147_0f0441cc3f_30
        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_32, value_33, value_34, True, True)
        value_36 = local_t2p_l1147_0f0441cc3f_30
        value_37 = value_36
        value_38 = value_37
        value_39 = local_t2p_l1138_803c20f5a9_0
        local_t2p_l1148_47a2de92d5_39 = value_39
        value_41 = local_t2p_l1148_47a2de92d5_39
        value_42 = "apply"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
        local_t2p_l1149_9821e3a5c3_44 = value_44
        value_46 = local_t2p_l1148_47a2de92d5_39
        value_47 = local_t2p_l1149_9821e3a5c3_44
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
        local_t2p_l1150_5c304d2740_48 = value_48
        value_50 = local_t2p_l1150_5c304d2740_48
        value_51 = local_t2p_l1148_47a2de92d5_39
        value_52 = local_t2p_l1149_9821e3a5c3_44
        value_53 = local_t2p_l1142_1894439895_4
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l1143_8eebfb4069_6
        value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_55, "arguments", True)
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_54, value_57], 2)
        local_t2p_l1151_df4acaaa09_58 = _Cell(value_58)
        value_60 = local_t2p_l1151_df4acaaa09_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_61, True)
        value_63 = value_62
        return value_63
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8"
    if not _by_value:
        local_t2p_l1237_51684aa8a9_0 = local_t2p_l1237_51684aa8a9_0._value if not local_t2p_l1237_51684aa8a9_0._state else local_t2p_l1237_51684aa8a9_0.get()
        local_t2p_l1238_cfe46f1cdd_1 = local_t2p_l1238_cfe46f1cdd_1._value if not local_t2p_l1238_cfe46f1cdd_1._state else local_t2p_l1238_cfe46f1cdd_1.get()
        local_t2p_l1240_56958605a0_3 = local_t2p_l1240_56958605a0_3._value if not local_t2p_l1240_56958605a0_3._state else local_t2p_l1240_56958605a0_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8, unit_2bc0b27e3f94, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8 = True
    try:
        value_5 = local_t2p_l1238_cfe46f1cdd_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1240_56958605a0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1237_51684aa8a9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1240_56958605a0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1240_56958605a0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_3803c300d2(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9(state, local_t2p_l1475_3ec11760ae_0, local_t2p_l1476_18da7eec56_1, local_t2p_l1477_e6f7eae089_2, local_t2p_l1478_9de4f182bf_3, local_t2p_l1479_a540d97b25_4, local_t2p_l1480_981f205935_5, local_t2p_l1481_4fb054f1df_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9"
    if not _by_value:
        local_t2p_l1475_3ec11760ae_0 = local_t2p_l1475_3ec11760ae_0._value if not local_t2p_l1475_3ec11760ae_0._state else local_t2p_l1475_3ec11760ae_0.get()
        local_t2p_l1476_18da7eec56_1 = local_t2p_l1476_18da7eec56_1._value if not local_t2p_l1476_18da7eec56_1._state else local_t2p_l1476_18da7eec56_1.get()
        local_t2p_l1477_e6f7eae089_2 = local_t2p_l1477_e6f7eae089_2._value if not local_t2p_l1477_e6f7eae089_2._state else local_t2p_l1477_e6f7eae089_2.get()
        local_t2p_l1478_9de4f182bf_3 = local_t2p_l1478_9de4f182bf_3._value if not local_t2p_l1478_9de4f182bf_3._state else local_t2p_l1478_9de4f182bf_3.get()
        local_t2p_l1479_a540d97b25_4 = local_t2p_l1479_a540d97b25_4._value if not local_t2p_l1479_a540d97b25_4._state else local_t2p_l1479_a540d97b25_4.get()
        local_t2p_l1481_4fb054f1df_6 = local_t2p_l1481_4fb054f1df_6._value if not local_t2p_l1481_4fb054f1df_6._state else local_t2p_l1481_4fb054f1df_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a29d5636a9 = True
    try:
        value_8 = local_t2p_l1475_3ec11760ae_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1476_18da7eec56_1
        value_11 = local_t2p_l1477_e6f7eae089_2
        value_12 = local_t2p_l1481_4fb054f1df_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1478_9de4f182bf_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1479_a540d97b25_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1481_4fb054f1df_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = local_t2p_l1481_4fb054f1df_6
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_7870e785dc(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d(state, local_t2p_l1671_6371ac42f6_0, local_t2p_l1672_81284dc594_1, local_t2p_l1673_422f307572_2, local_t2p_l1674_9f13339adc_3, local_t2p_l1675_fb8b5f4f14_4, local_t2p_l1676_cd24b91367_5, local_t2p_l1677_ab66f141b7_6, local_t2p_l1678_c6eacc41ab_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d"
    if not _by_value:
        local_t2p_l1671_6371ac42f6_0 = local_t2p_l1671_6371ac42f6_0._value if not local_t2p_l1671_6371ac42f6_0._state else local_t2p_l1671_6371ac42f6_0.get()
        local_t2p_l1672_81284dc594_1 = local_t2p_l1672_81284dc594_1._value if not local_t2p_l1672_81284dc594_1._state else local_t2p_l1672_81284dc594_1.get()
        local_t2p_l1673_422f307572_2 = local_t2p_l1673_422f307572_2._value if not local_t2p_l1673_422f307572_2._state else local_t2p_l1673_422f307572_2.get()
        local_t2p_l1674_9f13339adc_3 = local_t2p_l1674_9f13339adc_3._value if not local_t2p_l1674_9f13339adc_3._state else local_t2p_l1674_9f13339adc_3.get()
        local_t2p_l1675_fb8b5f4f14_4 = local_t2p_l1675_fb8b5f4f14_4._value if not local_t2p_l1675_fb8b5f4f14_4._state else local_t2p_l1675_fb8b5f4f14_4.get()
        local_t2p_l1676_cd24b91367_5 = local_t2p_l1676_cd24b91367_5._value if not local_t2p_l1676_cd24b91367_5._state else local_t2p_l1676_cd24b91367_5.get()
        local_t2p_l1677_ab66f141b7_6 = local_t2p_l1677_ab66f141b7_6._value if not local_t2p_l1677_ab66f141b7_6._state else local_t2p_l1677_ab66f141b7_6.get()
        local_t2p_l1678_c6eacc41ab_7 = local_t2p_l1678_c6eacc41ab_7._value if not local_t2p_l1678_c6eacc41ab_7._state else local_t2p_l1678_c6eacc41ab_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d, unit_51fda80c043a, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e81381d14d = True
    try:
        value_9 = local_t2p_l1671_6371ac42f6_0
        value_10 = local_t2p_l1672_81284dc594_1
        value_11 = local_t2p_l1673_422f307572_2
        value_12 = local_t2p_l1674_9f13339adc_3
        value_13 = local_t2p_l1678_c6eacc41ab_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1675_fb8b5f4f14_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1676_cd24b91367_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1677_ab66f141b7_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1678_c6eacc41ab_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = local_t2p_l1678_c6eacc41ab_7
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 1.0, True)
        value_25 = local_t2p_l1678_c6eacc41ab_7
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 2.0, True)
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l1678_c6eacc41ab_7
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_28, 3.0, True)
        value_30 = _Cell(value_29)
        value_31 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_142eddfa2a(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_27, value_30, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f(state, local_t2p_l1872_ea13bd2ce0_0, local_t2p_l1873_5d89422a0c_1, local_t2p_l1874_3c5f62cc84_2, local_t2p_l1875_b917b22da8_3, local_t2p_l1876_600a8ef9d1_4, local_t2p_l1877_7db9bedb31_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f"
    if not _by_value:
        local_t2p_l1872_ea13bd2ce0_0 = local_t2p_l1872_ea13bd2ce0_0._value if not local_t2p_l1872_ea13bd2ce0_0._state else local_t2p_l1872_ea13bd2ce0_0.get()
        local_t2p_l1873_5d89422a0c_1 = local_t2p_l1873_5d89422a0c_1._value if not local_t2p_l1873_5d89422a0c_1._state else local_t2p_l1873_5d89422a0c_1.get()
        local_t2p_l1874_3c5f62cc84_2 = local_t2p_l1874_3c5f62cc84_2._value if not local_t2p_l1874_3c5f62cc84_2._state else local_t2p_l1874_3c5f62cc84_2.get()
        local_t2p_l1875_b917b22da8_3 = local_t2p_l1875_b917b22da8_3._value if not local_t2p_l1875_b917b22da8_3._state else local_t2p_l1875_b917b22da8_3.get()
        local_t2p_l1876_600a8ef9d1_4 = local_t2p_l1876_600a8ef9d1_4._value if not local_t2p_l1876_600a8ef9d1_4._state else local_t2p_l1876_600a8ef9d1_4.get()
        local_t2p_l1877_7db9bedb31_5 = local_t2p_l1877_7db9bedb31_5._value if not local_t2p_l1877_7db9bedb31_5._state else local_t2p_l1877_7db9bedb31_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f, unit_51fda80c043a, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d238539b9f = True
    try:
        value_7 = local_t2p_l1872_ea13bd2ce0_0
        value_8 = local_t2p_l1873_5d89422a0c_1
        value_9 = local_t2p_l1877_7db9bedb31_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1874_3c5f62cc84_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1875_b917b22da8_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1876_600a8ef9d1_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1877_7db9bedb31_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l1877_7db9bedb31_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = local_t2p_l1877_7db9bedb31_5
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 2.0, True)
        value_23 = local_t2p_l1877_7db9bedb31_5
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 3.0, True)
        value_25 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_29f2049a12(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d(state, local_t2p_l2132_a3de062bdb_0, local_t2p_l2133_a1f614e70a_1, local_t2p_l2134_d72e05915b_2, local_t2p_l2135_a8c0a85d66_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d"
    if not _by_value:
        local_t2p_l2132_a3de062bdb_0 = local_t2p_l2132_a3de062bdb_0._value if not local_t2p_l2132_a3de062bdb_0._state else local_t2p_l2132_a3de062bdb_0.get()
        local_t2p_l2133_a1f614e70a_1 = local_t2p_l2133_a1f614e70a_1._value if not local_t2p_l2133_a1f614e70a_1._state else local_t2p_l2133_a1f614e70a_1.get()
        local_t2p_l2134_d72e05915b_2 = local_t2p_l2134_d72e05915b_2._value if not local_t2p_l2134_d72e05915b_2._state else local_t2p_l2134_d72e05915b_2.get()
        local_t2p_l2135_a8c0a85d66_3 = local_t2p_l2135_a8c0a85d66_3._value if not local_t2p_l2135_a8c0a85d66_3._state else local_t2p_l2135_a8c0a85d66_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d, unit_51fda80c043a, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa7320ab2d = True
    try:
        value_5 = local_t2p_l2135_a8c0a85d66_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2132_a3de062bdb_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2133_a1f614e70a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2134_d72e05915b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2135_a8c0a85d66_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_7ce2d8b477(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a(state, local_t2p_l2278_1ac2de322d_0, local_t2p_l2279_cf686790b4_1, local_t2p_l2280_3e4f9a1b51_2, local_t2p_l2281_1e151c0f9a_3, local_t2p_l2282_669bd9c4bd_4, local_t2p_l2283_2dbf54724d_5, local_t2p_l2284_7efd6eda57_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a"
    if not _by_value:
        local_t2p_l2279_cf686790b4_1 = local_t2p_l2279_cf686790b4_1._value if not local_t2p_l2279_cf686790b4_1._state else local_t2p_l2279_cf686790b4_1.get()
        local_t2p_l2280_3e4f9a1b51_2 = local_t2p_l2280_3e4f9a1b51_2._value if not local_t2p_l2280_3e4f9a1b51_2._state else local_t2p_l2280_3e4f9a1b51_2.get()
        local_t2p_l2281_1e151c0f9a_3 = local_t2p_l2281_1e151c0f9a_3._value if not local_t2p_l2281_1e151c0f9a_3._state else local_t2p_l2281_1e151c0f9a_3.get()
        local_t2p_l2283_2dbf54724d_5 = local_t2p_l2283_2dbf54724d_5._value if not local_t2p_l2283_2dbf54724d_5._state else local_t2p_l2283_2dbf54724d_5.get()
        local_t2p_l2284_7efd6eda57_6 = local_t2p_l2284_7efd6eda57_6._value if not local_t2p_l2284_7efd6eda57_6._state else local_t2p_l2284_7efd6eda57_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2285_cb2d10ff71_8 = value_8
        value_10 = local_t2p_l2285_cb2d10ff71_8
        value_11 = local_t2p_l2281_1e151c0f9a_3
        value_12 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_12, "DRAFT_STATE", True)
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_14, True)
        value_16 = local_t2p_l2280_3e4f9a1b51_2
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l2285_cb2d10ff71_8
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l2286_8007a5bccd_22 = _Cell(value_22)
        value_24 = local_t2p_l2286_8007a5bccd_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_25, "assertUnrevoked", True, True)
        def value_27():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_27()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_28 = value_27()
        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_28, True)
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = local_t2p_l2285_cb2d10ff71_8
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l2287_275f1999bb_34 = _Cell(value_34)
        value_36 = local_t2p_l2287_275f1999bb_34
        value_37 = value_36
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_29, value_30, value_37, "latest", True, True)
        local_t2p_l2288_a507475d5f_38 = value_38
        value_40 = local_t2p_l2288_a507475d5f_38
        value_41 = "has"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l2289_1cf227b0d9_43 = value_43
        value_45 = local_t2p_l2288_a507475d5f_38
        value_46 = local_t2p_l2289_1cf227b0d9_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l2290_6d1b98ad54_47 = value_47
        value_49 = local_t2p_l2290_6d1b98ad54_47
        value_50 = local_t2p_l2288_a507475d5f_38
        value_51 = local_t2p_l2289_1cf227b0d9_43
        value_52 = local_t2p_l2283_2dbf54724d_5
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l2291_f043f8c07b_54 = _Cell(value_54)
        value_56 = local_t2p_l2291_f043f8c07b_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_57, True)
        value_59 = value_58
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        value_61 = not (value_60)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        local_t2p_l2292_b2ab7afeb7_63 = value_63
        value_65 = local_t2p_l2292_b2ab7afeb7_63
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
        if value_66:
            value_68 = local_t2p_l2292_b2ab7afeb7_63
            value_67 = value_68
        else:
            def value_69():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_69()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
            value_70 = value_69()
            value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_70, True)
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_73 = local_t2p_l2285_cb2d10ff71_8
            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
            value_75 = _Cell(value_74)
            value_76 = _Vector([value_75], 1)
            local_t2p_l2293_7ff8aea2ec_76 = _Cell(value_76)
            value_78 = local_t2p_l2293_7ff8aea2ec_76
            value_79 = value_78
            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_71, value_72, value_79, "latest", True, True)
            local_t2p_l2294_fa6268923a_80 = value_80
            value_82 = local_t2p_l2294_fa6268923a_80
            value_83 = "get"
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
            value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_82, value_84, True)
            local_t2p_l2295_2ec9f2604d_85 = value_85
            value_87 = local_t2p_l2294_fa6268923a_80
            value_88 = local_t2p_l2295_2ec9f2604d_85
            value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_87, value_88, True)
            local_t2p_l2296_d3d0ec5a00_89 = value_89
            value_91 = local_t2p_l2296_d3d0ec5a00_89
            value_92 = local_t2p_l2294_fa6268923a_80
            value_93 = local_t2p_l2295_2ec9f2604d_85
            value_94 = local_t2p_l2283_2dbf54724d_5
            value_95 = _Cell(value_94)
            value_96 = _Vector([value_95], 1)
            local_t2p_l2297_0ef6dc4434_96 = _Cell(value_96)
            value_98 = local_t2p_l2297_0ef6dc4434_96
            value_99 = value_98
            value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_91, value_92, value_93, value_99, True)
            value_101 = value_100
            value_102 = local_t2p_l2284_7efd6eda57_6
            value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_101, value_102, True)
            value_104 = not (value_103)
            value_105 = value_104
            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
            value_67 = value_106
        value_107 = value_67
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
        if value_108:
            value_109 = local_t2p_l2279_cf686790b4_1
            value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_112 = local_t2p_l2285_cb2d10ff71_8
            value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
            value_114 = _Cell(value_113)
            value_115 = _Vector([value_114], 1)
            local_t2p_l2298_63e6832a76_115 = _Cell(value_115)
            value_117 = local_t2p_l2298_63e6832a76_115
            value_118 = value_117
            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_110, value_111, value_118, "prepareMapCopy", True, True)
            def value_120():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_120()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
            value_121 = value_120()
            value_122 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767", "markChanged", 1.0, "", True, True, value_121, True)
            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_124 = local_t2p_l2285_cb2d10ff71_8
            value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
            value_126 = _Cell(value_125)
            value_127 = _Vector([value_126], 1)
            local_t2p_l2299_4284c996c6_127 = _Cell(value_127)
            value_129 = local_t2p_l2299_4284c996c6_127
            value_130 = value_129
            value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_122, value_123, value_130, "markChanged", True, True)
            value_132 = local_t2p_l2285_cb2d10ff71_8
            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132, True)
            value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "assigned_", True)
            local_t2p_l2300_4d77deacbf_134 = value_134
            value_136 = local_t2p_l2300_4d77deacbf_134
            value_137 = "set"
            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
            value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_136, value_138, True)
            local_t2p_l2301_c96c311476_139 = value_139
            value_141 = local_t2p_l2300_4d77deacbf_134
            value_142 = local_t2p_l2301_c96c311476_139
            value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_141, value_142, True)
            local_t2p_l2302_1c26a75962_143 = value_143
            value_145 = local_t2p_l2302_1c26a75962_143
            value_146 = local_t2p_l2300_4d77deacbf_134
            value_147 = local_t2p_l2301_c96c311476_139
            value_148 = local_t2p_l2283_2dbf54724d_5
            value_149 = _Cell(value_148)
            value_150 = True
            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_150,))
            value_152 = _Cell(value_151)
            value_153 = _Vector([value_149, value_152], 2)
            local_t2p_l2303_3138060387_153 = _Cell(value_153)
            value_155 = local_t2p_l2303_3138060387_153
            value_156 = value_155
            value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_145, value_146, value_147, value_156, True)
            value_158 = value_157
            value_159 = local_t2p_l2285_cb2d10ff71_8
            value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
            value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_160, "copy_", True)
            local_t2p_l2304_d2981250c3_161 = value_161
            value_163 = local_t2p_l2304_d2981250c3_161
            value_164 = "set"
            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
            value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_163, value_165, True)
            local_t2p_l2305_2b7feb29ae_166 = value_166
            value_168 = local_t2p_l2304_d2981250c3_161
            value_169 = local_t2p_l2305_2b7feb29ae_166
            value_170 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_168, value_169, True)
            local_t2p_l2306_b959f12cc5_170 = value_170
            value_172 = local_t2p_l2306_b959f12cc5_170
            value_173 = local_t2p_l2304_d2981250c3_161
            value_174 = local_t2p_l2305_2b7feb29ae_166
            value_175 = local_t2p_l2283_2dbf54724d_5
            value_176 = _Cell(value_175)
            value_177 = local_t2p_l2284_7efd6eda57_6
            value_178 = _Cell(value_177)
            value_179 = _Vector([value_176, value_178], 2)
            local_t2p_l2307_84702502d9_179 = _Cell(value_179)
            value_181 = local_t2p_l2307_84702502d9_179
            value_182 = value_181
            value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_172, value_173, value_174, value_182, True)
            value_184 = value_183
            value_185 = local_t2p_l2285_cb2d10ff71_8
            value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185, True)
            value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_186, "assigned_", True)
            local_t2p_l2308_5d6e7580c6_187 = value_187
            value_189 = local_t2p_l2308_5d6e7580c6_187
            value_190 = "set"
            value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
            value_192 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_189, value_191, True)
            local_t2p_l2309_38f76ef0db_192 = value_192
            value_194 = local_t2p_l2308_5d6e7580c6_187
            value_195 = local_t2p_l2309_38f76ef0db_192
            value_196 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_194, value_195, True)
            local_t2p_l2310_c8dde78b63_196 = value_196
            value_198 = local_t2p_l2310_c8dde78b63_196
            value_199 = local_t2p_l2308_5d6e7580c6_187
            value_200 = local_t2p_l2309_38f76ef0db_192
            value_201 = local_t2p_l2283_2dbf54724d_5
            value_202 = _Cell(value_201)
            value_203 = True
            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
            value_205 = _Cell(value_204)
            value_206 = _Vector([value_202, value_205], 2)
            local_t2p_l2311_e24e86dba7_206 = _Cell(value_206)
            value_208 = local_t2p_l2311_e24e86dba7_206
            value_209 = value_208
            value_210 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_198, value_199, value_200, value_209, True)
            value_211 = value_210
        else:
            pass
        value_212 = local_t2p_l2281_1e151c0f9a_3
        return value_212
        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_213
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1(state, local_t2p_l2318_98d28950ba_0, local_t2p_l2319_1924a1e5c4_1, local_t2p_l2320_6cf7db83e5_2, local_t2p_l2321_3677a5889c_3, local_t2p_l2322_7ee6a8643f_4, local_t2p_l2323_73a0d0e405_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1"
    if not _by_value:
        local_t2p_l2319_1924a1e5c4_1 = local_t2p_l2319_1924a1e5c4_1._value if not local_t2p_l2319_1924a1e5c4_1._state else local_t2p_l2319_1924a1e5c4_1.get()
        local_t2p_l2320_6cf7db83e5_2 = local_t2p_l2320_6cf7db83e5_2._value if not local_t2p_l2320_6cf7db83e5_2._state else local_t2p_l2320_6cf7db83e5_2.get()
        local_t2p_l2321_3677a5889c_3 = local_t2p_l2321_3677a5889c_3._value if not local_t2p_l2321_3677a5889c_3._state else local_t2p_l2321_3677a5889c_3.get()
        local_t2p_l2323_73a0d0e405_5 = local_t2p_l2323_73a0d0e405_5._value if not local_t2p_l2323_73a0d0e405_5._state else local_t2p_l2323_73a0d0e405_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_21c7e53ec1 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2324_3ca9a449fc_7 = value_7
        value_9 = local_t2p_l2321_3677a5889c_3
        local_t2p_l2325_789cbcde28_9 = value_9
        value_11 = local_t2p_l2325_789cbcde28_9
        value_12 = "has"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l2326_9b686c294e_14 = value_14
        value_16 = local_t2p_l2325_789cbcde28_9
        value_17 = local_t2p_l2326_9b686c294e_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l2327_98267f3242_18 = value_18
        value_20 = local_t2p_l2327_98267f3242_18
        value_21 = local_t2p_l2325_789cbcde28_9
        value_22 = local_t2p_l2326_9b686c294e_14
        value_23 = local_t2p_l2323_73a0d0e405_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l2328_da0195a850_25 = _Cell(value_25)
        value_27 = local_t2p_l2328_da0195a850_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        value_32 = not (value_31)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_36 = False
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
            return value_37
        else:
            pass
        value_38 = local_t2p_l2324_3ca9a449fc_7
        value_39 = local_t2p_l2321_3677a5889c_3
        value_40 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_40, "DRAFT_STATE", True)
        value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_39, value_41, True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_42, True)
        value_44 = local_t2p_l2320_6cf7db83e5_2
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_47 = local_t2p_l2324_3ca9a449fc_7
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l2329_8e6d2ee034_50 = _Cell(value_50)
        value_52 = local_t2p_l2329_8e6d2ee034_50
        value_53 = value_52
        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_45, value_46, value_53, "assertUnrevoked", True, True)
        value_55 = local_t2p_l2319_1924a1e5c4_1
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_58 = local_t2p_l2324_3ca9a449fc_7
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_60], 1)
        local_t2p_l2330_255b5c6196_61 = _Cell(value_61)
        value_63 = local_t2p_l2330_255b5c6196_61
        value_64 = value_63
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_56, value_57, value_64, "prepareMapCopy", True, True)
        def value_66():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_66()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
        value_67 = value_66()
        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767", "markChanged", 1.0, "", True, True, value_67, True)
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_70 = local_t2p_l2324_3ca9a449fc_7
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_72], 1)
        local_t2p_l2331_76127f7e43_73 = _Cell(value_73)
        value_75 = local_t2p_l2331_76127f7e43_73
        value_76 = value_75
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_68, value_69, value_76, "markChanged", True, True)
        value_78 = local_t2p_l2324_3ca9a449fc_7
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "base_", True)
        local_t2p_l2332_e339670bfa_80 = value_80
        value_82 = local_t2p_l2332_e339670bfa_80
        value_83 = "has"
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_82, value_84, True)
        local_t2p_l2333_92c1e304d8_85 = value_85
        value_87 = local_t2p_l2332_e339670bfa_80
        value_88 = local_t2p_l2333_92c1e304d8_85
        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_87, value_88, True)
        local_t2p_l2334_7c5c646add_89 = value_89
        value_91 = local_t2p_l2334_7c5c646add_89
        value_92 = local_t2p_l2332_e339670bfa_80
        value_93 = local_t2p_l2333_92c1e304d8_85
        value_94 = local_t2p_l2323_73a0d0e405_5
        value_95 = _Cell(value_94)
        value_96 = _Vector([value_95], 1)
        local_t2p_l2335_208d976d6f_96 = _Cell(value_96)
        value_98 = local_t2p_l2335_208d976d6f_96
        value_99 = value_98
        value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_91, value_92, value_93, value_99, True)
        value_101 = value_100
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_101, True)
        if value_102:
            value_103 = local_t2p_l2324_3ca9a449fc_7
            value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "assigned_", True)
            local_t2p_l2336_749f3353a0_105 = value_105
            value_107 = local_t2p_l2336_749f3353a0_105
            value_108 = "set"
            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
            value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_107, value_109, True)
            local_t2p_l2337_9ad04fbb3f_110 = value_110
            value_112 = local_t2p_l2336_749f3353a0_105
            value_113 = local_t2p_l2337_9ad04fbb3f_110
            value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_112, value_113, True)
            local_t2p_l2338_8fc45c7d22_114 = value_114
            value_116 = local_t2p_l2338_8fc45c7d22_114
            value_117 = local_t2p_l2336_749f3353a0_105
            value_118 = local_t2p_l2337_9ad04fbb3f_110
            value_119 = local_t2p_l2323_73a0d0e405_5
            value_120 = _Cell(value_119)
            value_121 = False
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
            value_123 = _Cell(value_122)
            value_124 = _Vector([value_120, value_123], 2)
            local_t2p_l2339_171167be62_124 = _Cell(value_124)
            value_126 = local_t2p_l2339_171167be62_124
            value_127 = value_126
            value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_116, value_117, value_118, value_127, True)
            value_129 = value_128
        else:
            value_130 = local_t2p_l2324_3ca9a449fc_7
            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
            value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, "assigned_", True)
            local_t2p_l2340_8fa05b7b78_132 = value_132
            value_134 = local_t2p_l2340_8fa05b7b78_132
            value_135 = "delete"
            value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
            value_137 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_134, value_136, True)
            local_t2p_l2341_083491e715_137 = value_137
            value_139 = local_t2p_l2340_8fa05b7b78_132
            value_140 = local_t2p_l2341_083491e715_137
            value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_139, value_140, True)
            local_t2p_l2342_2f737e7ace_141 = value_141
            value_143 = local_t2p_l2342_2f737e7ace_141
            value_144 = local_t2p_l2340_8fa05b7b78_132
            value_145 = local_t2p_l2341_083491e715_137
            value_146 = local_t2p_l2323_73a0d0e405_5
            value_147 = _Cell(value_146)
            value_148 = _Vector([value_147], 1)
            local_t2p_l2343_dd5209a7e6_148 = _Cell(value_148)
            value_150 = local_t2p_l2343_dd5209a7e6_148
            value_151 = value_150
            value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_143, value_144, value_145, value_151, True)
            value_153 = value_152
        value_154 = local_t2p_l2324_3ca9a449fc_7
        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
        value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, "copy_", True)
        local_t2p_l2344_70d877a1d5_156 = value_156
        value_158 = local_t2p_l2344_70d877a1d5_156
        value_159 = "delete"
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
        value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_158, value_160, True)
        local_t2p_l2345_cd29fafb41_161 = value_161
        value_163 = local_t2p_l2344_70d877a1d5_156
        value_164 = local_t2p_l2345_cd29fafb41_161
        value_165 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_163, value_164, True)
        local_t2p_l2346_a1a331084c_165 = value_165
        value_167 = local_t2p_l2346_a1a331084c_165
        value_168 = local_t2p_l2344_70d877a1d5_156
        value_169 = local_t2p_l2345_cd29fafb41_161
        value_170 = local_t2p_l2323_73a0d0e405_5
        value_171 = _Cell(value_170)
        value_172 = _Vector([value_171], 1)
        local_t2p_l2347_7bbaf5969e_172 = _Cell(value_172)
        value_174 = local_t2p_l2347_7bbaf5969e_172
        value_175 = value_174
        value_176 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_167, value_168, value_169, value_175, True)
        value_177 = value_176
        value_178 = True
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
        return value_179
        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_180
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259(state, local_t2p_l2817_95189fc10e_0, local_t2p_l2818_1ece93c328_1, local_t2p_l2819_d2f4277c5f_2, local_t2p_l2820_10ff7550bc_3, local_t2p_l2821_4a8e970189_4, local_t2p_l2822_87e959a3f5_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259"
    if not _by_value:
        local_t2p_l2817_95189fc10e_0 = local_t2p_l2817_95189fc10e_0._value if not local_t2p_l2817_95189fc10e_0._state else local_t2p_l2817_95189fc10e_0.get()
        local_t2p_l2818_1ece93c328_1 = local_t2p_l2818_1ece93c328_1._value if not local_t2p_l2818_1ece93c328_1._state else local_t2p_l2818_1ece93c328_1.get()
        local_t2p_l2819_d2f4277c5f_2 = local_t2p_l2819_d2f4277c5f_2._value if not local_t2p_l2819_d2f4277c5f_2._state else local_t2p_l2819_d2f4277c5f_2.get()
        local_t2p_l2820_10ff7550bc_3 = local_t2p_l2820_10ff7550bc_3._value if not local_t2p_l2820_10ff7550bc_3._state else local_t2p_l2820_10ff7550bc_3.get()
        local_t2p_l2821_4a8e970189_4 = local_t2p_l2821_4a8e970189_4._value if not local_t2p_l2821_4a8e970189_4._state else local_t2p_l2821_4a8e970189_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_12ae4e4259 = True
    try:
        value_7 = local_t2p_l2817_95189fc10e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2818_1ece93c328_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2819_d2f4277c5f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2821_4a8e970189_4
        value_14 = local_t2p_l2820_10ff7550bc_3
        value_15 = _Cell(value_14)
        value_16 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_726f3c6b68(state, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf(state, local_t2p_l2832_bc805943a5_0, local_t2p_l2833_48273588a6_1, local_t2p_l2834_9e271826bf_2, local_t2p_l2835_b54cb63013_3, local_t2p_l2836_8b350e58bf_4, local_t2p_l2837_08f82a80b7_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf"
    if not _by_value:
        local_t2p_l2832_bc805943a5_0 = local_t2p_l2832_bc805943a5_0._value if not local_t2p_l2832_bc805943a5_0._state else local_t2p_l2832_bc805943a5_0.get()
        local_t2p_l2833_48273588a6_1 = local_t2p_l2833_48273588a6_1._value if not local_t2p_l2833_48273588a6_1._state else local_t2p_l2833_48273588a6_1.get()
        local_t2p_l2834_9e271826bf_2 = local_t2p_l2834_9e271826bf_2._value if not local_t2p_l2834_9e271826bf_2._state else local_t2p_l2834_9e271826bf_2.get()
        local_t2p_l2835_b54cb63013_3 = local_t2p_l2835_b54cb63013_3._value if not local_t2p_l2835_b54cb63013_3._state else local_t2p_l2835_b54cb63013_3.get()
        local_t2p_l2836_8b350e58bf_4 = local_t2p_l2836_8b350e58bf_4._value if not local_t2p_l2836_8b350e58bf_4._state else local_t2p_l2836_8b350e58bf_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf, unit_36bf0d881db7
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fd28155abf = True
    try:
        value_7 = local_t2p_l2832_bc805943a5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2833_48273588a6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2834_9e271826bf_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2836_8b350e58bf_4
        value_14 = local_t2p_l2835_b54cb63013_3
        value_15 = _Cell(value_14)
        value_16 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_a453a23934(state, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_325694c031
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755(state, local_t2p_l2898_8ce9f2b924_0, local_t2p_l2899_da4f491e27_1, local_t2p_l2900_6ede755032_2, local_t2p_l2901_d47f5c823d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755"
    if not _by_value:
        local_t2p_l2898_8ce9f2b924_0 = local_t2p_l2898_8ce9f2b924_0._value if not local_t2p_l2898_8ce9f2b924_0._state else local_t2p_l2898_8ce9f2b924_0.get()
        local_t2p_l2899_da4f491e27_1 = local_t2p_l2899_da4f491e27_1._value if not local_t2p_l2899_da4f491e27_1._state else local_t2p_l2899_da4f491e27_1.get()
        local_t2p_l2901_d47f5c823d_3 = local_t2p_l2901_d47f5c823d_3._value if not local_t2p_l2901_d47f5c823d_3._state else local_t2p_l2901_d47f5c823d_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755, unit_51fda80c043a, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_500a398755 = True
    try:
        value_5 = local_t2p_l2899_da4f491e27_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2901_d47f5c823d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2898_8ce9f2b924_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2901_d47f5c823d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c8d09766e0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3a09e55de4 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "errors", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9546bc745f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "immer", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3fad0efda8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "applyPatches", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5e8d2914bf = True
    try:
        value_1 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
