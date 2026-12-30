# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4 = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4:
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72 = False
def fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
        local_t2p_l37_91a9f6584d_2 = local_t2p_l37_91a9f6584d_2._value if not local_t2p_l37_91a9f6584d_2._state else local_t2p_l37_91a9f6584d_2.get()
        local_t2p_l38_1ba6fabe56_3 = local_t2p_l38_1ba6fabe56_3._value if not local_t2p_l38_1ba6fabe56_3._state else local_t2p_l38_1ba6fabe56_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b9f644c79035, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f04bce8feb40, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thisArg", False, True)
        local_t2p_l39_f5e4bdac94_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "name", False, True)
        local_t2p_l40_8779ef86a9_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "filter", False, True)
        local_t2p_l41_2e65edf862_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
        local_t2p_l42_cf6373f4d7_11 = value_11
        value_13 = local_t2p_l39_f5e4bdac94_5
        value_14 = local_t2p_l38_1ba6fabe56_3
        value_15 = 0.0
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_16, True)
        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_17, True)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = "object"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        local_t2p_l43_afdf41e8b9_25 = value_25
        value_27 = local_t2p_l43_afdf41e8b9_25
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_30 = local_t2p_l43_afdf41e8b9_25
            value_29 = value_30
        else:
            value_31 = local_t2p_l38_1ba6fabe56_3
            value_32 = 0.0
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
            value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_31, value_33, True)
            value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_34, True)
            value_36 = value_35
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
            value_38 = "function"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_37, value_39, True)
            value_41 = value_40
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
            value_29 = value_42
        value_43 = value_29
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_46 = local_t2p_l38_1ba6fabe56_3
            local_t2p_l44_98e87f3811_46 = value_46
            value_48 = local_t2p_l44_98e87f3811_46
            value_49 = "shift"
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
            value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_50, True)
            local_t2p_l45_43479e4ff3_51 = value_51
            value_53 = local_t2p_l44_98e87f3811_46
            value_54 = local_t2p_l45_43479e4ff3_51
            value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_54, True)
            local_t2p_l46_1d7e83e9bb_55 = value_55
            value_57 = local_t2p_l46_1d7e83e9bb_55
            value_58 = local_t2p_l44_98e87f3811_46
            value_59 = local_t2p_l45_43479e4ff3_51
            value_60 = _Vector([], 0)
            local_t2p_l47_e24738c294_60 = _Cell(value_60)
            value_62 = local_t2p_l47_e24738c294_60
            value_63 = value_62
            value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_57, value_58, value_59, value_63, True)
            value_65 = value_64
            value_45 = value_65
        else:
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_45 = value_66
        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_45, True)
        value_68 = local_t2p_l40_8779ef86a9_7
        value_69 = local_t2p_l38_1ba6fabe56_3
        local_t2p_l48_6e13c3f6c3_69 = value_69
        value_71 = local_t2p_l48_6e13c3f6c3_69
        value_72 = "shift"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_73, True)
        local_t2p_l49_dfa465f779_74 = value_74
        value_76 = local_t2p_l48_6e13c3f6c3_69
        value_77 = local_t2p_l49_dfa465f779_74
        value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_76, value_77, True)
        local_t2p_l50_a93244f920_78 = value_78
        value_80 = local_t2p_l50_a93244f920_78
        value_81 = local_t2p_l48_6e13c3f6c3_69
        value_82 = local_t2p_l49_dfa465f779_74
        value_83 = _Vector([], 0)
        local_t2p_l51_495981ac44_83 = _Cell(value_83)
        value_85 = local_t2p_l51_495981ac44_83
        value_86 = value_85
        value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_80, value_81, value_82, value_86, True)
        value_88 = value_87
        value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_88, True)
        value_90 = local_t2p_l40_8779ef86a9_7
        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
        value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_91, True)
        value_93 = value_92
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
        value_95 = "string"
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
        value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_94, value_96, True)
        value_98 = not (value_97)
        value_99 = value_98
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
        local_t2p_l52_4223434bf1_100 = value_100
        value_102 = local_t2p_l52_4223434bf1_100
        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_102, True)
        if value_103:
            value_105 = local_t2p_l52_4223434bf1_100
            value_104 = value_105
        else:
            value_106 = local_t2p_l40_8779ef86a9_7
            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
            local_t2p_l53_5fc9cb59f5_107 = value_107
            value_109 = local_t2p_l53_5fc9cb59f5_107
            value_110 = "startsWith"
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_109, value_111, True)
            local_t2p_l54_0591951947_112 = value_112
            value_114 = local_t2p_l53_5fc9cb59f5_107
            value_115 = local_t2p_l54_0591951947_112
            value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_114, value_115, True)
            local_t2p_l55_88de113ff7_116 = value_116
            value_118 = local_t2p_l55_88de113ff7_116
            value_119 = local_t2p_l53_5fc9cb59f5_107
            value_120 = local_t2p_l54_0591951947_112
            value_121 = "internal/"
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
            value_123 = _Cell(value_122)
            value_124 = _Vector([value_123], 1)
            local_t2p_l56_3eec12e389_124 = _Cell(value_124)
            value_126 = local_t2p_l56_3eec12e389_124
            value_127 = value_126
            value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_118, value_119, value_120, value_127, True)
            value_129 = value_128
            value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_129, True)
            value_131 = not (value_130)
            value_132 = value_131
            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
            value_104 = value_133
        value_134 = value_104
        local_t2p_l57_b6d032597d_134 = value_134
        value_136 = local_t2p_l57_b6d032597d_134
        value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_136, True)
        if value_137:
            value_139 = local_t2p_l36_817f2a98e4_1
            value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "_hooks", True)
            value_141 = "internal/dispatch"
            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
            value_143 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_140, value_142, True)
            local_t2p_l58_6c79e4146d_143 = value_143
            value_145 = local_t2p_l58_6c79e4146d_143
            value_146 = value_145.tag
            value_147 = value_146 == 0
            value_148 = value_147
            if not value_147:
                value_149 = local_t2p_l58_6c79e4146d_143
                value_150 = value_149.tag
                value_151 = value_150 == 1
                value_148 = value_151
            if value_148:
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_152 = value_153
            else:
                value_154 = local_t2p_l58_6c79e4146d_143
                value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_154, "length", True)
                value_152 = value_155
            value_156 = value_152
            value_138 = value_156
        else:
            value_157 = local_t2p_l57_b6d032597d_134
            value_138 = value_157
        value_158 = value_138
        value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_158, True)
        if value_159:
            value_160 = local_t2p_l36_817f2a98e4_1
            local_t2p_l59_1390630493_160 = value_160
            value_162 = local_t2p_l59_1390630493_160
            value_163 = "emit"
            value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
            value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_162, value_164, True)
            local_t2p_l60_9f8a8b22eb_165 = value_165
            value_167 = local_t2p_l59_1390630493_160
            value_168 = local_t2p_l60_9f8a8b22eb_165
            value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_167, value_168, True)
            local_t2p_l61_2f58a2b6a6_169 = value_169
            value_171 = local_t2p_l61_2f58a2b6a6_169
            value_172 = local_t2p_l59_1390630493_160
            value_173 = local_t2p_l60_9f8a8b22eb_165
            value_174 = "internal/dispatch"
            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
            value_176 = _Cell(value_175)
            value_177 = local_t2p_l37_91a9f6584d_2
            value_178 = _Cell(value_177)
            value_179 = local_t2p_l40_8779ef86a9_7
            value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
            value_181 = _Cell(value_180)
            value_182 = local_t2p_l38_1ba6fabe56_3
            value_183 = _Cell(value_182)
            value_184 = local_t2p_l39_f5e4bdac94_5
            value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184, True)
            value_186 = _Cell(value_185)
            value_187 = _Vector([value_176, value_178, value_181, value_183, value_186], 5)
            local_t2p_l62_b3013a9588_187 = _Cell(value_187)
            value_189 = local_t2p_l62_b3013a9588_187
            value_190 = value_189
            value_191 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_171, value_172, value_173, value_190, True)
            value_192 = value_191
        else:
            pass
        value_193 = local_t2p_l41_2e65edf862_9
        value_194 = local_t2p_l39_f5e4bdac94_5
        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194, True)
        local_t2p_l63_db453540ac_195 = value_195
        value_197 = local_t2p_l63_db453540ac_195
        value_198 = value_197.tag
        value_199 = value_198 == 0
        value_200 = value_199
        if not value_199:
            value_201 = local_t2p_l63_db453540ac_195
            value_202 = value_201.tag
            value_203 = value_202 == 1
            value_200 = value_203
        if value_200:
            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_204 = value_205
        else:
            value_206 = local_t2p_l63_db453540ac_195
            value_207 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
            value_207 = value_207._value if not value_207._state else value_207.get()
            value_208 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_207, "Context", "Context", True)
            value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_208, "filter", True)
            value_210 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_206, value_209, True)
            value_204 = value_210
        value_211 = value_204
        value_212 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_193, value_211, True)
        value_213 = local_t2p_l42_cf6373f4d7_11
        value_214 = local_t2p_l36_817f2a98e4_1
        value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_214, "_hooks", True)
        value_216 = local_t2p_l40_8779ef86a9_7
        value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216, True)
        value_218 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_215, value_217, True)
        local_t2p_l64_adcd6ff785_218 = value_218
        value_220 = local_t2p_l64_adcd6ff785_218
        value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_220, True)
        if value_221:
            value_223 = local_t2p_l64_adcd6ff785_218
            value_222 = value_223
        else:
            value_224 = _Vector([], 0)
            local_t2p_l65_f9c133897b_224 = _Cell(value_224)
            value_226 = local_t2p_l65_f9c133897b_224
            value_227 = value_226
            value_228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_227, True)
            value_222 = value_228
        value_229 = value_222
        local_t2p_l66_5e235f308e_229 = value_229
        value_231 = local_t2p_l66_5e235f308e_229
        value_232 = "filter"
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
        value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_231, value_233, True)
        local_t2p_l67_c324e1f797_234 = value_234
        value_236 = local_t2p_l66_5e235f308e_229
        value_237 = local_t2p_l67_c324e1f797_234
        value_238 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_236, value_237, True)
        local_t2p_l68_7c1e8a52bd_238 = value_238
        value_240 = local_t2p_l68_7c1e8a52bd_238
        value_241 = local_t2p_l66_5e235f308e_229
        value_242 = local_t2p_l67_c324e1f797_234
        value_243 = local_t2p_l35_b2aa569bbd_0
        value_244 = _Cell(value_243)
        value_245 = local_t2p_l39_f5e4bdac94_5
        value_246 = _Cell(value_245)
        value_247 = local_t2p_l41_2e65edf862_9
        value_248 = _Cell(value_247)
        def value_249(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_250 = capture0._value if not capture0._state else capture0.get()
                value_251 = _Cell(value_250)
                value_252 = capture1._value if not capture1._state else capture1.get()
                value_253 = _Cell(value_252)
                value_254 = capture2._value if not capture2._state else capture2.get()
                value_255 = _Cell(value_254)
                return value_249(value_251, value_253, value_255)
            return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_831_98e7bb9304), (state, capture0, capture1, capture2,))
        value_256 = value_249(value_244, value_246, value_248)
        value_257 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_256, True)
        value_258 = _Cell(value_257)
        value_259 = _Vector([value_258], 1)
        local_t2p_l69_b7c6e616fa_259 = _Cell(value_259)
        value_261 = local_t2p_l69_b7c6e616fa_259
        value_262 = value_261
        value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_240, value_241, value_242, value_262, True)
        value_264 = value_263
        value_265 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_213, value_264, True)
        value_266 = local_t2p_l39_f5e4bdac94_5
        value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266, True)
        value_268 = _Cell(value_267)
        value_269 = local_t2p_l42_cf6373f4d7_11
        value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269, True)
        value_271 = _Cell(value_270)
        value_272 = local_t2p_l40_8779ef86a9_7
        value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272, True)
        value_274 = _Cell(value_273)
        value_275 = _Vector([value_268, value_271, value_274], 3)
        local_t2p_l70_df915044d4_275 = _Cell(value_275)
        value_277 = local_t2p_l70_df915044d4_275
        value_278 = value_277
        value_279 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_278, True)
        return value_279
        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_280
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e = False
def fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
        local_t2p_l152_3241db987f_2 = local_t2p_l152_3241db987f_2._value if not local_t2p_l152_3241db987f_2._state else local_t2p_l152_3241db987f_2.get()
        local_t2p_l154_d6377fcd0c_4 = local_t2p_l154_d6377fcd0c_4._value if not local_t2p_l154_d6377fcd0c_4._state else local_t2p_l154_d6377fcd0c_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e, unit_51fda80c043a, unit_97e3fc1394c8
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e = True
    try:
        value_6 = local_t2p_l150_e87f8ce08f_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l154_d6377fcd0c_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l151_9fc4f6207a_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l152_3241db987f_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l154_d6377fcd0c_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_fn_9867__8d1cc8b638(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111"
    if not _by_value:
        local_t2p_l174_40543aba3e_0 = local_t2p_l174_40543aba3e_0._value if not local_t2p_l174_40543aba3e_0._state else local_t2p_l174_40543aba3e_0.get()
        local_t2p_l175_9a4619eb6b_1 = local_t2p_l175_9a4619eb6b_1._value if not local_t2p_l175_9a4619eb6b_1._state else local_t2p_l175_9a4619eb6b_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111, unit_51fda80c043a, unit_7b3fe7ddb961, unit_835ed3e487d3, unit_98b689c1db8d, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1e19634111 = True
    try:
        value_3 = local_t2p_l175_9a4619eb6b_1
        value_4 = local_t2p_l175_9a4619eb6b_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "results_9580", True)
        local_t2p_l176_e12fe5541c_5 = value_5
        value_7 = local_t2p_l176_e12fe5541c_5
        value_8 = "filter"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l177_6943ff4e80_10 = value_10
        value_12 = local_t2p_l176_e12fe5541c_5
        value_13 = local_t2p_l177_6943ff4e80_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l178_3fae759af4_14 = value_14
        value_16 = local_t2p_l178_3fae759af4_14
        value_17 = local_t2p_l176_e12fe5541c_5
        value_18 = local_t2p_l177_6943ff4e80_10
        value_19 = local_t2p_l174_40543aba3e_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_976_7e7451b1ef), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l179_3f91bb9e57_27 = _Cell(value_27)
        value_29 = local_t2p_l179_3f91bb9e57_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_30, True)
        value_32 = value_31
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_32, True)
        value_34 = local_t2p_l175_9a4619eb6b_1
        value_35 = local_t2p_l174_40543aba3e_0
        value_36 = _Cell(value_35)
        def value_37(capture0):
            def invoke(argument1):
                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742(state, capture0, _Cell(argument1))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _Cell(value_38)
                return value_37(value_39)
            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742), (state, capture0,))
        value_40 = value_37(value_36)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5"
    if not _by_value:
        local_t2p_l241_ea025e53d8_0 = local_t2p_l241_ea025e53d8_0._value if not local_t2p_l241_ea025e53d8_0._state else local_t2p_l241_ea025e53d8_0.get()
        local_t2p_l242_b6edf2537f_1 = local_t2p_l242_b6edf2537f_1._value if not local_t2p_l242_b6edf2537f_1._state else local_t2p_l242_b6edf2537f_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5, unit_a28d0c353178, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5 = True
    try:
        value_3 = local_t2p_l242_b6edf2537f_1
        value_4 = local_t2p_l242_b6edf2537f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "hooks_9523", value_5, True)
        value_7 = local_t2p_l242_b6edf2537f_1
        value_8 = local_t2p_l241_ea025e53d8_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_94_a21df3dd7e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853"
    if not _by_value:
        local_t2p_l374_9ec5c4477e_0 = local_t2p_l374_9ec5c4477e_0._value if not local_t2p_l374_9ec5c4477e_0._state else local_t2p_l374_9ec5c4477e_0.get()
        local_t2p_l375_d66d67585e_1 = local_t2p_l375_d66d67585e_1._value if not local_t2p_l375_d66d67585e_1._state else local_t2p_l375_d66d67585e_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853, unit_98b689c1db8d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_19e2c07853 = True
    try:
        value_3 = local_t2p_l375_d66d67585e_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l375_d66d67585e_1
            value_6 = local_t2p_l374_9ec5c4477e_0
            value_7 = _Cell(value_6)
            def value_8(capture0):
                def invoke(argument1):
                    return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164(state, capture0, _Cell(argument1))
                def clone():
                    value_9 = capture0._value if not capture0._state else capture0.get()
                    value_10 = _Cell(value_9)
                    return value_8(value_10)
                return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164), (state, capture0,))
            value_11 = value_8(value_7)
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        else:
            value_13 = local_t2p_l375_d66d67585e_1
            value_14 = local_t2p_l374_9ec5c4477e_0
            value_15 = _Cell(value_14)
            def value_16(capture0):
                def invoke(argument1):
                    return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688(state, capture0, _Cell(argument1))
                def clone():
                    value_17 = capture0._value if not capture0._state else capture0.get()
                    value_18 = _Cell(value_17)
                    return value_16(value_18)
                return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688), (state, capture0,))
            value_19 = value_16(value_15)
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee(state, local_t2p_l388_6f31287587_0, local_t2p_l389_3da7494dc8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee"
    if not _by_value:
        local_t2p_l388_6f31287587_0 = local_t2p_l388_6f31287587_0._value if not local_t2p_l388_6f31287587_0._state else local_t2p_l388_6f31287587_0.get()
        local_t2p_l389_3da7494dc8_1 = local_t2p_l389_3da7494dc8_1._value if not local_t2p_l389_3da7494dc8_1._state else local_t2p_l389_3da7494dc8_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee, unit_a28d0c353178, unit_b23a9ebe5ff3, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f4f6b81aee = True
    try:
        value_3 = local_t2p_l389_3da7494dc8_1
        value_4 = local_t2p_l389_3da7494dc8_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:11057:11073:arrayPattern", True)
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_5, 0.0, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l389_3da7494dc8_1
        value_9 = local_t2p_l388_6f31287587_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de(state, local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de"
    if not _by_value:
        local_t2p_l414_2e85eb511f_1 = local_t2p_l414_2e85eb511f_1._value if not local_t2p_l414_2e85eb511f_1._state else local_t2p_l414_2e85eb511f_1.get()
        local_t2p_l415_301f0c8f2d_2 = local_t2p_l415_301f0c8f2d_2._value if not local_t2p_l415_301f0c8f2d_2._state else local_t2p_l415_301f0c8f2d_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_04b06456de = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thisArg", False, True)
        local_t2p_l416_80449e707c_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hooks", False, True)
        local_t2p_l417_d86c330bbb_6 = value_6
        value_8 = local_t2p_l414_2e85eb511f_1
        local_t2p_l418_86f5d81ddc_8 = value_8
        value_10 = local_t2p_l418_86f5d81ddc_8
        value_11 = "_resolve"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l419_2e543eb58d_13 = value_13
        value_15 = local_t2p_l418_86f5d81ddc_8
        value_16 = local_t2p_l419_2e543eb58d_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l420_2323411c5e_17 = value_17
        value_19 = local_t2p_l420_2323411c5e_17
        value_20 = local_t2p_l418_86f5d81ddc_8
        value_21 = local_t2p_l419_2e543eb58d_13
        value_22 = "bail"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l415_301f0c8f2d_2
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l421_8683cd7679_27 = _Cell(value_27)
        value_29 = local_t2p_l421_8683cd7679_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_30, True)
        value_32 = value_31
        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_32, True)
        local_t2p_l422_e0d8907585_33 = value_33
        value_35 = local_t2p_l416_80449e707c_4
        local_t2p_l423_fc274b76e1_35 = _Cell(None, False)
        value_37 = None
        try:
            try:
                value_39 = local_t2p_l422_e0d8907585_33
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_39, 0.0, True)
                local_t2p_l423_fc274b76e1_35._value = value_40
                local_t2p_l423_fc274b76e1_35._state = 0
            except _Thrown as value_38:
                if value_38.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l424_7b20a309d4_40 = _Cell(value_38.value)
                    value_42 = None
                    try:
                        try:
                            def value_44():
                                nonlocal local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2
                                value_45 = None
                                try:
                                    try:
                                        value_47 = local_t2p_l422_e0d8907585_33
                                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_47, True)
                                    except _Thrown as value_46:
                                        if value_46.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l425_ecf64a3b95_48 = _Cell(value_46.value)
                                        else:
                                            raise
                                except BaseException as value_46:
                                    value_45 = value_46
                                if not isinstance(value_45, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_45):
                                            pass
                                    except BaseException as value_46:
                                        value_45 = value_46
                                if value_45 is not None:
                                    raise value_45
                            value_44()
                        except _Thrown as value_43:
                            if value_43.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l426_7af04a8f4d_49 = _Cell(value_43.value)
                            else:
                                raise
                    except BaseException as value_43:
                        value_42 = value_43
                    if not isinstance(value_42, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_42):
                                pass
                        except BaseException as value_43:
                            value_42 = value_43
                    if value_42 is not None:
                        raise value_42
                    value_51 = local_t2p_l424_7b20a309d4_40._value if not local_t2p_l424_7b20a309d4_40._state else local_t2p_l424_7b20a309d4_40.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_51, True)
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
        value_52 = local_t2p_l423_fc274b76e1_35._value if not local_t2p_l423_fc274b76e1_35._state else local_t2p_l423_fc274b76e1_35.get()
        value_53 = value_52
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_53, True)
        value_55 = local_t2p_l417_d86c330bbb_6
        local_t2p_l427_7597dba74e_55 = _Cell(None, False)
        value_57 = None
        try:
            try:
                value_59 = local_t2p_l422_e0d8907585_33
                value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_59, 1.0, True)
                local_t2p_l427_7597dba74e_55._value = value_60
                local_t2p_l427_7597dba74e_55._state = 0
            except _Thrown as value_58:
                if value_58.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l428_bb839307d8_60 = _Cell(value_58.value)
                    value_62 = None
                    try:
                        try:
                            def value_64():
                                nonlocal local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2
                                value_65 = None
                                try:
                                    try:
                                        value_67 = local_t2p_l422_e0d8907585_33
                                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_67, True)
                                    except _Thrown as value_66:
                                        if value_66.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l429_566fb868c4_68 = _Cell(value_66.value)
                                        else:
                                            raise
                                except BaseException as value_66:
                                    value_65 = value_66
                                if not isinstance(value_65, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_65):
                                            pass
                                    except BaseException as value_66:
                                        value_65 = value_66
                                if value_65 is not None:
                                    raise value_65
                            value_64()
                        except _Thrown as value_63:
                            if value_63.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l430_688a88d892_69 = _Cell(value_63.value)
                            else:
                                raise
                    except BaseException as value_63:
                        value_62 = value_63
                    if not isinstance(value_62, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_62):
                                pass
                        except BaseException as value_63:
                            value_62 = value_63
                    if value_62 is not None:
                        raise value_62
                    value_71 = local_t2p_l428_bb839307d8_60._value if not local_t2p_l428_bb839307d8_60._state else local_t2p_l428_bb839307d8_60.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_71, True)
                else:
                    raise
        except BaseException as value_58:
            value_57 = value_58
        if not isinstance(value_57, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_57):
                    pass
            except BaseException as value_58:
                value_57 = value_58
        if value_57 is not None:
            raise value_57
        value_72 = local_t2p_l427_7597dba74e_55._value if not local_t2p_l427_7597dba74e_55._state else local_t2p_l427_7597dba74e_55.get()
        value_73 = value_72
        value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_73, True)
        value_75 = local_t2p_l422_e0d8907585_33
        value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_75, 2.0, True)
        value_77 = local_t2p_l417_d86c330bbb_6
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_78, True)
        local_t2p_l431_a3c7a6ae7b_79 = value_79
        value_81 = local_t2p_l431_a3c7a6ae7b_79
        value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_81, 0.0, True)
        local_t2p_l432_a407c87dff_82 = value_82
        value_84 = None
        try:
            try:
                while True:
                    value_86 = local_t2p_l432_a407c87dff_82
                    value_87 = value_86 >= 0.0
                    value_88 = value_87
                    if not value_88:
                        break
                    try:
                        def value_89():
                            nonlocal local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2, local_t2p_l432_a407c87dff_82
                            value_90 = local_t2p_l431_a3c7a6ae7b_79
                            value_91 = local_t2p_l432_a407c87dff_82
                            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_90, value_91, True)
                            local_t2p_l433_9754cc4ce1_92 = value_92
                            value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
                            local_t2p_l434_82ee72bd7a_94 = value_94
                            value_96 = local_t2p_l433_9754cc4ce1_92
                            value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "removed", True)
                            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97, True)
                            if value_98:
                                raise _Continue()
                            else:
                                pass
                            value_99 = local_t2p_l434_82ee72bd7a_94
                            value_100 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l435_db9aa165d2_100 = value_100
                            value_102 = local_t2p_l435_db9aa165d2_100
                            value_103 = "apply"
                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                            value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_102, value_104, True)
                            local_t2p_l436_f9299e6a57_105 = value_105
                            value_107 = local_t2p_l435_db9aa165d2_100
                            value_108 = local_t2p_l436_f9299e6a57_105
                            value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_107, value_108, True)
                            local_t2p_l437_889804e607_109 = value_109
                            value_111 = local_t2p_l437_889804e607_109
                            value_112 = local_t2p_l435_db9aa165d2_100
                            value_113 = local_t2p_l436_f9299e6a57_105
                            value_114 = local_t2p_l433_9754cc4ce1_92
                            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "callback", True)
                            value_116 = _Cell(value_115)
                            value_117 = local_t2p_l416_80449e707c_4
                            value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
                            value_119 = _Cell(value_118)
                            value_120 = local_t2p_l415_301f0c8f2d_2
                            value_121 = _Cell(value_120)
                            value_122 = _Vector([value_116, value_119, value_121], 3)
                            local_t2p_l438_aa2616c465_122 = _Cell(value_122)
                            value_124 = local_t2p_l438_aa2616c465_122
                            value_125 = value_124
                            value_126 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_111, value_112, value_113, value_125, True)
                            value_127 = value_126
                            value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_127, True)
                            value_129 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
                            value_129 = value_129._value if not value_129._state else value_129.get()
                            value_130 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_129, "isNullable", "isNullable", True)
                            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_132 = local_t2p_l434_82ee72bd7a_94
                            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132, True)
                            value_134 = _Cell(value_133)
                            value_135 = _Vector([value_134], 1)
                            local_t2p_l439_3c123da189_135 = _Cell(value_135)
                            value_137 = local_t2p_l439_3c123da189_135
                            value_138 = value_137
                            value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_130, value_131, value_138, "isNullable", True, True)
                            value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_139, True)
                            value_141 = not (value_140)
                            value_142 = value_141
                            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_143, True)
                            if value_144:
                                value_145 = local_t2p_l434_82ee72bd7a_94
                                value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145, True)
                                raise _Return(value_146)
                            else:
                                pass
                        value_89()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_147():
                            nonlocal local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2, local_t2p_l432_a407c87dff_82
                            value_148 = local_t2p_l431_a3c7a6ae7b_79
                            value_149 = local_t2p_l432_a407c87dff_82
                            value_150 = value_149 + 1.0
                            value_151 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_148, value_150, True)
                            local_t2p_l432_a407c87dff_82 = value_151
                        value_147()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_85:
                if value_85.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l440_8d797c0d3a_151 = _Cell(value_85.value)
                    value_153 = None
                    try:
                        try:
                            def value_155():
                                nonlocal local_t2p_l414_2e85eb511f_1, local_t2p_l415_301f0c8f2d_2, local_t2p_l432_a407c87dff_82
                                value_156 = local_t2p_l431_a3c7a6ae7b_79
                                value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_156, True)
                            value_155()
                        except _Thrown as value_154:
                            if value_154.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l441_8510a59661_157 = _Cell(value_154.value)
                            else:
                                raise
                    except BaseException as value_154:
                        value_153 = value_154
                    if not isinstance(value_153, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_153):
                                pass
                        except BaseException as value_154:
                            value_153 = value_154
                    if value_153 is not None:
                        raise value_153
                    value_159 = local_t2p_l440_8d797c0d3a_151._value if not local_t2p_l440_8d797c0d3a_151._state else local_t2p_l440_8d797c0d3a_151.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_159, True)
                else:
                    raise
        except BaseException as value_85:
            value_84 = value_85
        if not isinstance(value_84, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_84):
                    value_160 = local_t2p_l431_a3c7a6ae7b_79
                    value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_160, True)
            except BaseException as value_85:
                value_84 = value_85
        if value_84 is not None:
            raise value_84
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_162)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3, local_t2p_l465_674f3ec0aa_4, local_t2p_l466_b2a921a891_5, local_t2p_l467_77efe3b9a4_6, local_t2p_l468_2160f67ed6_7, local_t2p_l469_aa49a37ac2_8, local_t2p_l470_0dc2b312c2_9, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8"
    if not _by_value:
        local_t2p_l461_2459c399db_0 = local_t2p_l461_2459c399db_0._value if not local_t2p_l461_2459c399db_0._state else local_t2p_l461_2459c399db_0.get()
        local_t2p_l462_8dbc4a143e_1 = local_t2p_l462_8dbc4a143e_1._value if not local_t2p_l462_8dbc4a143e_1._state else local_t2p_l462_8dbc4a143e_1.get()
        local_t2p_l463_04970c883d_2 = local_t2p_l463_04970c883d_2._value if not local_t2p_l463_04970c883d_2._state else local_t2p_l463_04970c883d_2.get()
        local_t2p_l464_06b95a23fa_3 = local_t2p_l464_06b95a23fa_3._value if not local_t2p_l464_06b95a23fa_3._state else local_t2p_l464_06b95a23fa_3.get()
        local_t2p_l465_674f3ec0aa_4 = local_t2p_l465_674f3ec0aa_4._value if not local_t2p_l465_674f3ec0aa_4._state else local_t2p_l465_674f3ec0aa_4.get()
        local_t2p_l466_b2a921a891_5 = local_t2p_l466_b2a921a891_5._value if not local_t2p_l466_b2a921a891_5._state else local_t2p_l466_b2a921a891_5.get()
        local_t2p_l467_77efe3b9a4_6 = local_t2p_l467_77efe3b9a4_6._value if not local_t2p_l467_77efe3b9a4_6._state else local_t2p_l467_77efe3b9a4_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_835ed3e487d3, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8 = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hook", False, True)
        local_t2p_l471_c83676c4ec_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "called", True, True)
        local_t2p_l472_0e053d156a_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "next", False, True)
        local_t2p_l473_c953517ffb_15 = value_15
        while True:
            value_17 = local_t2p_l464_06b95a23fa_3
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_19 = local_t2p_l466_b2a921a891_5
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
            value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_18, value_20, True)
            local_t2p_l474_1c07885d0b_21 = value_21
            value_23 = local_t2p_l474_1c07885d0b_21
            value_24 = value_23.tag
            value_25 = value_24 == 0
            value_26 = value_25
            if not value_25:
                value_27 = local_t2p_l474_1c07885d0b_21
                value_28 = value_27.tag
                value_29 = value_28 == 1
                value_26 = value_29
            if value_26:
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_30 = value_31
            else:
                value_32 = local_t2p_l474_1c07885d0b_21
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "removed", True)
                value_30 = value_33
            value_34 = value_30
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
            value_36 = value_35
            if not value_36:
                break
            try:
                value_37 = local_t2p_l466_b2a921a891_5
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_37, "index", True)
                value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_38, True)
                local_t2p_l475_7e914a0058_39 = value_39
                value_41 = local_t2p_l475_7e914a0058_39
                value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_41, 1.0, True)
                local_t2p_l476_ffeb3cef7b_42 = value_42
                value_44 = local_t2p_l466_b2a921a891_5
                value_45 = local_t2p_l476_ffeb3cef7b_42
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_44, value_45, True)
                value_47 = local_t2p_l475_7e914a0058_39
                value_48 = value_47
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
        value_49 = local_t2p_l471_c83676c4ec_11
        value_50 = local_t2p_l464_06b95a23fa_3
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = local_t2p_l466_b2a921a891_5
        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_52, "index", True)
        value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_53, True)
        local_t2p_l477_c38470c0d3_54 = value_54
        value_56 = local_t2p_l477_c38470c0d3_54
        value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_56, 1.0, True)
        local_t2p_l478_ae37251f97_57 = value_57
        value_59 = local_t2p_l466_b2a921a891_5
        value_60 = local_t2p_l478_ae37251f97_57
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_59, value_60, True)
        value_62 = local_t2p_l477_c38470c0d3_54
        value_63 = value_62
        value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_51, value_63, True)
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_64, True)
        value_66 = local_t2p_l471_c83676c4ec_11
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67, True)
        value_69 = not (value_68)
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        if value_72:
            value_73 = local_t2p_l465_674f3ec0aa_4
            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_76 = _Vector([], 0)
            local_t2p_l479_05409d6a8c_76 = _Cell(value_76)
            value_78 = local_t2p_l479_05409d6a8c_76
            value_79 = value_78
            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_79, "inner", True, True)
            return value_80
        else:
            pass
        value_81 = local_t2p_l472_0e053d156a_13
        value_82 = False
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_83, True)
        value_85 = local_t2p_l473_c953517ffb_15
        value_86 = local_t2p_l461_2459c399db_0
        value_87 = _Cell(value_86)
        value_88 = local_t2p_l467_77efe3b9a4_6
        value_89 = _Cell(value_88)
        value_90 = local_t2p_l472_0e053d156a_13
        value_91 = _Cell(value_90)
        def value_92(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_93 = capture0._value if not capture0._state else capture0.get()
                value_94 = _Cell(value_93)
                value_95 = capture1._value if not capture1._state else capture1.get()
                value_96 = _Cell(value_95)
                value_97 = capture2._value if not capture2._state else capture2.get()
                value_98 = _Cell(value_97)
                return value_92(value_94, value_96, value_98)
            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_125_c2c81ba85b), (state, capture0, capture1, capture2,))
        value_99 = value_92(value_87, value_89, value_91)
        value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "next", 0.0, "", False, True, value_99, True)
        value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_100, True)
        value_102 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l480_3616a0eccc_102 = value_102
        value_104 = local_t2p_l480_3616a0eccc_102
        value_105 = "apply"
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_104, value_106, True)
        local_t2p_l481_b96326ab50_107 = value_107
        value_109 = local_t2p_l480_3616a0eccc_102
        value_110 = local_t2p_l481_b96326ab50_107
        value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_109, value_110, True)
        local_t2p_l482_951451dd01_111 = value_111
        value_113 = local_t2p_l482_951451dd01_111
        value_114 = local_t2p_l480_3616a0eccc_102
        value_115 = local_t2p_l481_b96326ab50_107
        value_116 = local_t2p_l471_c83676c4ec_11
        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "callback", True)
        value_119 = _Cell(value_118)
        value_120 = local_t2p_l463_04970c883d_2
        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
        value_122 = _Cell(value_121)
        value_123 = _Vector([], 0)
        local_t2p_l483_22f2ebc3d5_123 = _Cell(value_123)
        value_125 = local_t2p_l483_22f2ebc3d5_123
        value_126 = local_t2p_l462_8dbc4a143e_1
        value_127 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_125, value_126, True)
        value_128 = local_t2p_l483_22f2ebc3d5_123._value if not local_t2p_l483_22f2ebc3d5_123._state else local_t2p_l483_22f2ebc3d5_123.get()
        value_129 = local_t2p_l473_c953517ffb_15
        value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129, True)
        value_131 = value_128.capacity
        try:
            value_128.cells.append(_Cell(value_130))
            value_132 = len(value_128.cells)
            value_128.capacity = value_131 if value_132 <= value_131 else max(value_132, max(1, value_131 * 2))
            if value_128.capacity != value_131:
                value_128.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_133 = local_t2p_l483_22f2ebc3d5_123
        value_134 = value_133
        value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_134, True)
        value_136 = _Cell(value_135)
        value_137 = _Vector([value_119, value_122, value_136], 3)
        local_t2p_l484_6f79ce13b2_137 = _Cell(value_137)
        value_139 = local_t2p_l484_6f79ce13b2_137
        value_140 = value_139
        value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_113, value_114, value_115, value_140, True)
        value_142 = value_141
        return value_142
        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_143
        return None
    except _Return as returned:
        return returned.value
