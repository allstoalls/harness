# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2 = False
def fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, local_t2p_l39_f5e4bdac94_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_3 = local_t2p_l38_1ba6fabe56_3._value if not local_t2p_l38_1ba6fabe56_3._state else local_t2p_l38_1ba6fabe56_3.get()
        local_t2p_l39_f5e4bdac94_4 = local_t2p_l39_f5e4bdac94_4._value if not local_t2p_l39_f5e4bdac94_4._state else local_t2p_l39_f5e4bdac94_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2, unit_0d6800c00f43, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f3557233179, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0e25d4f9ffb, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_0 as unit_a0e25d4f9ffb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2 = True
    try:
        value_6 = local_t2p_l39_f5e4bdac94_4
        local_t2p_l40_8779ef86a9_6 = value_6
        value_8 = local_t2p_l40_8779ef86a9_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
            value_13 = _Vector([], 0)
            local_t2p_l41_2e65edf862_13 = _Cell(value_13)
            value_15 = local_t2p_l41_2e65edf862_13
            value_16 = value_15
            value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_12, value_16, True)
            value_11 = value_17
        else:
            value_18 = local_t2p_l40_8779ef86a9_6
            value_11 = value_18
        value_19 = value_11
        local_t2p_l42_cf6373f4d7_19 = value_19
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cached", False, True)
        local_t2p_l43_afdf41e8b9_21 = value_21
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l44_98e87f3811_23 = value_23
        value_25 = local_t2p_l38_1ba6fabe56_3
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        value_27 = not (value_26)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        local_t2p_l45_43479e4ff3_29 = value_29
        value_31 = local_t2p_l45_43479e4ff3_29
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_34 = local_t2p_l45_43479e4ff3_29
            value_33 = value_34
        else:
            value_35 = local_t2p_l38_1ba6fabe56_3
            value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_35, True)
            value_37 = value_36
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
            value_39 = "object"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_38, value_40, True)
            value_42 = not (value_41)
            value_43 = value_42
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
            value_33 = value_44
        value_45 = value_33
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        if value_46:
            value_47 = local_t2p_l38_1ba6fabe56_3
            raise _Return(value_47)
        else:
            pass
        def value_48():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_48()
            return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
        value_49 = value_48()
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:312", "is", 2.0, "", True, True, value_49, True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = "Date"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l38_1ba6fabe56_3
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_54, value_56], 2)
        local_t2p_l46_1d7e83e9bb_57 = _Cell(value_57)
        value_59 = local_t2p_l46_1d7e83e9bb_57
        value_60 = value_59
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_60, "is", True, True)
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
        if value_62:
            value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
            value_64 = local_t2p_l38_1ba6fabe56_3
            local_t2p_l47_e24738c294_64 = value_64
            value_66 = local_t2p_l47_e24738c294_64
            value_67 = "valueOf"
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
            value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_66, value_68, True)
            local_t2p_l48_6e13c3f6c3_69 = value_69
            value_71 = local_t2p_l47_e24738c294_64
            value_72 = local_t2p_l48_6e13c3f6c3_69
            value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_71, value_72, True)
            local_t2p_l49_dfa465f779_73 = value_73
            value_75 = local_t2p_l49_dfa465f779_73
            value_76 = local_t2p_l47_e24738c294_64
            value_77 = local_t2p_l48_6e13c3f6c3_69
            value_78 = _Vector([], 0)
            local_t2p_l50_a93244f920_78 = _Cell(value_78)
            value_80 = local_t2p_l50_a93244f920_78
            value_81 = value_80
            value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_75, value_76, value_77, value_81, True)
            value_83 = value_82
            value_84 = _Cell(value_83)
            value_85 = _Vector([value_84], 1)
            local_t2p_l51_495981ac44_85 = _Cell(value_85)
            value_87 = local_t2p_l51_495981ac44_85
            value_88 = value_87
            value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_63, value_88, True)
            raise _Return(value_89)
        else:
            pass
        def value_90():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_90()
            return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
        value_91 = value_90()
        value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:312", "is", 2.0, "", True, True, value_91, True)
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_94 = "RegExp"
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = _Cell(value_95)
        value_97 = local_t2p_l38_1ba6fabe56_3
        value_98 = _Cell(value_97)
        value_99 = _Vector([value_96, value_98], 2)
        local_t2p_l52_4223434bf1_99 = _Cell(value_99)
        value_101 = local_t2p_l52_4223434bf1_99
        value_102 = value_101
        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_92, value_93, value_102, "is", True, True)
        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
        if value_104:
            value_105 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
            value_106 = local_t2p_l38_1ba6fabe56_3
            value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "source", True)
            value_108 = _Cell(value_107)
            value_109 = local_t2p_l38_1ba6fabe56_3
            value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "flags", True)
            value_111 = _Cell(value_110)
            value_112 = _Vector([value_108, value_111], 2)
            local_t2p_l53_5fc9cb59f5_112 = _Cell(value_112)
            value_114 = local_t2p_l53_5fc9cb59f5_112
            value_115 = value_114
            value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_105, value_115, True)
            raise _Return(value_116)
        else:
            pass
        def value_117():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_117()
            return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771), (state, ))
        value_118 = value_117()
        value_119 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:974", "isArrayBufferLike", 1.0, "", True, True, value_118, True)
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_121 = local_t2p_l38_1ba6fabe56_3
        value_122 = _Cell(value_121)
        value_123 = _Vector([value_122], 1)
        local_t2p_l54_0591951947_123 = _Cell(value_123)
        value_125 = local_t2p_l54_0591951947_123
        value_126 = value_125
        value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_119, value_120, value_126, "isArrayBufferLike", True, True)
        value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_127, True)
        if value_128:
            value_129 = local_t2p_l38_1ba6fabe56_3
            local_t2p_l55_88de113ff7_129 = value_129
            value_131 = local_t2p_l55_88de113ff7_129
            value_132 = "slice"
            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
            value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_131, value_133, True)
            local_t2p_l56_3eec12e389_134 = value_134
            value_136 = local_t2p_l55_88de113ff7_129
            value_137 = local_t2p_l56_3eec12e389_134
            value_138 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_136, value_137, True)
            local_t2p_l57_b6d032597d_138 = value_138
            value_140 = local_t2p_l57_b6d032597d_138
            value_141 = local_t2p_l55_88de113ff7_129
            value_142 = local_t2p_l56_3eec12e389_134
            value_143 = 0.0
            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_143,))
            value_145 = _Cell(value_144)
            value_146 = _Vector([value_145], 1)
            local_t2p_l58_6c79e4146d_146 = _Cell(value_146)
            value_148 = local_t2p_l58_6c79e4146d_146
            value_149 = value_148
            value_150 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_140, value_141, value_142, value_149, True)
            value_151 = value_150
            raise _Return(value_151)
        else:
            pass
        value_152 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "ArrayBuffer", True, True)
        local_t2p_l59_1390630493_152 = value_152
        value_154 = local_t2p_l59_1390630493_152
        value_155 = "isView"
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
        value_157 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_154, value_156, True)
        local_t2p_l60_9f8a8b22eb_157 = value_157
        value_159 = local_t2p_l59_1390630493_152
        value_160 = local_t2p_l60_9f8a8b22eb_157
        value_161 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_159, value_160, True)
        local_t2p_l61_2f58a2b6a6_161 = value_161
        value_163 = local_t2p_l61_2f58a2b6a6_161
        value_164 = local_t2p_l59_1390630493_152
        value_165 = local_t2p_l60_9f8a8b22eb_157
        value_166 = local_t2p_l38_1ba6fabe56_3
        value_167 = _Cell(value_166)
        value_168 = _Vector([value_167], 1)
        local_t2p_l62_b3013a9588_168 = _Cell(value_168)
        value_170 = local_t2p_l62_b3013a9588_168
        value_171 = value_170
        value_172 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_163, value_164, value_165, value_171, True)
        value_173 = value_172
        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_173, True)
        if value_174:
            value_175 = local_t2p_l38_1ba6fabe56_3
            value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_175, "buffer", True)
            local_t2p_l63_db453540ac_176 = value_176
            value_178 = local_t2p_l63_db453540ac_176
            value_179 = "slice"
            value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
            value_181 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_178, value_180, True)
            local_t2p_l64_adcd6ff785_181 = value_181
            value_183 = local_t2p_l63_db453540ac_176
            value_184 = local_t2p_l64_adcd6ff785_181
            value_185 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_183, value_184, True)
            local_t2p_l65_f9c133897b_185 = value_185
            value_187 = local_t2p_l65_f9c133897b_185
            value_188 = local_t2p_l63_db453540ac_176
            value_189 = local_t2p_l64_adcd6ff785_181
            value_190 = local_t2p_l38_1ba6fabe56_3
            value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, "byteOffset", True)
            value_192 = _Cell(value_191)
            value_193 = local_t2p_l38_1ba6fabe56_3
            value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_193, "byteOffset", True)
            value_195 = local_t2p_l38_1ba6fabe56_3
            value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "byteLength", True)
            value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_194, value_196, True)
            value_198 = _Cell(value_197)
            value_199 = _Vector([value_192, value_198], 2)
            local_t2p_l66_5e235f308e_199 = _Cell(value_199)
            value_201 = local_t2p_l66_5e235f308e_199
            value_202 = value_201
            value_203 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_187, value_188, value_189, value_202, True)
            value_204 = value_203
            raise _Return(value_204)
        else:
            pass
        value_205 = local_t2p_l43_afdf41e8b9_21
        value_206 = local_t2p_l42_cf6373f4d7_19
        local_t2p_l67_c324e1f797_206 = value_206
        value_208 = local_t2p_l67_c324e1f797_206
        value_209 = "get"
        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
        value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_208, value_210, True)
        local_t2p_l68_7c1e8a52bd_211 = value_211
        value_213 = local_t2p_l67_c324e1f797_206
        value_214 = local_t2p_l68_7c1e8a52bd_211
        value_215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_213, value_214, True)
        local_t2p_l69_b7c6e616fa_215 = value_215
        value_217 = local_t2p_l69_b7c6e616fa_215
        value_218 = local_t2p_l67_c324e1f797_206
        value_219 = local_t2p_l68_7c1e8a52bd_211
        value_220 = local_t2p_l38_1ba6fabe56_3
        value_221 = _Cell(value_220)
        value_222 = _Vector([value_221], 1)
        local_t2p_l70_df915044d4_222 = _Cell(value_222)
        value_224 = local_t2p_l70_df915044d4_222
        value_225 = value_224
        value_226 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_217, value_218, value_219, value_225, True)
        value_227 = value_226
        value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_205, value_227, True)
        value_229 = local_t2p_l43_afdf41e8b9_21
        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
        value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_230, True)
        if value_231:
            value_232 = local_t2p_l43_afdf41e8b9_21
            value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
            raise _Return(value_233)
        else:
            pass
        value_234 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l71_410ee583b3_234 = value_234
        value_236 = local_t2p_l71_410ee583b3_234
        value_237 = "isArray"
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
        value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_236, value_238, True)
        local_t2p_l72_8a8b358134_239 = value_239
        value_241 = local_t2p_l71_410ee583b3_234
        value_242 = local_t2p_l72_8a8b358134_239
        value_243 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_241, value_242, True)
        local_t2p_l73_0c46b7f83c_243 = value_243
        value_245 = local_t2p_l73_0c46b7f83c_243
        value_246 = local_t2p_l71_410ee583b3_234
        value_247 = local_t2p_l72_8a8b358134_239
        value_248 = local_t2p_l38_1ba6fabe56_3
        value_249 = _Cell(value_248)
        value_250 = _Vector([value_249], 1)
        local_t2p_l74_dfd2936577_250 = _Cell(value_250)
        value_252 = local_t2p_l74_dfd2936577_250
        value_253 = value_252
        value_254 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_245, value_246, value_247, value_253, True)
        value_255 = value_254
        value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_255, True)
        if value_256:
            value_257 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
            local_t2p_l75_8904cfc5f1_257 = value_257
            value_259 = local_t2p_l75_8904cfc5f1_257
            value_260 = _Vector([], 0)
            local_t2p_l76_7abea40ec6_260 = _Cell(value_260)
            value_262 = local_t2p_l76_7abea40ec6_260
            value_263 = value_262
            value_264 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_263, True)
            value_265 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_259, value_264, True)
            value_266 = local_t2p_l42_cf6373f4d7_19
            local_t2p_l77_93acd82ba8_266 = value_266
            value_268 = local_t2p_l77_93acd82ba8_266
            value_269 = "set"
            value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
            value_271 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_268, value_270, True)
            local_t2p_l78_74f2c69a00_271 = value_271
            value_273 = local_t2p_l77_93acd82ba8_266
            value_274 = local_t2p_l78_74f2c69a00_271
            value_275 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_273, value_274, True)
            local_t2p_l79_e582939d8a_275 = value_275
            value_277 = local_t2p_l79_e582939d8a_275
            value_278 = local_t2p_l77_93acd82ba8_266
            value_279 = local_t2p_l78_74f2c69a00_271
            value_280 = local_t2p_l38_1ba6fabe56_3
            value_281 = _Cell(value_280)
            value_282 = local_t2p_l75_8904cfc5f1_257
            value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282, True)
            value_284 = _Cell(value_283)
            value_285 = _Vector([value_281, value_284], 2)
            local_t2p_l80_57d75c6e32_285 = _Cell(value_285)
            value_287 = local_t2p_l80_57d75c6e32_285
            value_288 = value_287
            value_289 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_277, value_278, value_279, value_288, True)
            value_290 = value_289
            value_291 = local_t2p_l38_1ba6fabe56_3
            local_t2p_l81_ac80d6242e_291 = value_291
            value_293 = local_t2p_l81_ac80d6242e_291
            value_294 = "forEach"
            value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
            value_296 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_293, value_295, True)
            local_t2p_l82_620cd159b2_296 = value_296
            value_298 = local_t2p_l81_ac80d6242e_291
            value_299 = local_t2p_l82_620cd159b2_296
            value_300 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_298, value_299, True)
            local_t2p_l83_8862fa430a_300 = value_300
            value_302 = local_t2p_l83_8862fa430a_300
            value_303 = local_t2p_l81_ac80d6242e_291
            value_304 = local_t2p_l82_620cd159b2_296
            value_305 = local_t2p_l42_cf6373f4d7_19
            value_306 = _Cell(value_305)
            value_307 = local_t2p_l75_8904cfc5f1_257
            value_308 = _Cell(value_307)
            def value_309(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_310 = capture0._value if not capture0._state else capture0.get()
                    value_311 = _storage._copy_e18b50ad06c684(value_310, True)
                    value_312 = _Cell(value_311)
                    value_313 = capture1._value if not capture1._state else capture1.get()
                    value_314 = _Cell(value_313)
                    return value_309(value_312, value_314)
                return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20), (state, capture0, capture1,))
            value_315 = value_309(value_306, value_308)
            value_316 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_315, True)
            value_317 = _Cell(value_316)
            value_318 = _Vector([value_317], 1)
            local_t2p_l84_b80febd6a6_318 = _Cell(value_318)
            value_320 = local_t2p_l84_b80febd6a6_318
            value_321 = value_320
            value_322 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_302, value_303, value_304, value_321, True)
            value_323 = value_322
            value_324 = local_t2p_l75_8904cfc5f1_257
            value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324, True)
            raise _Return(value_325)
        else:
            pass
        value_326 = local_t2p_l44_98e87f3811_23
        value_327 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l85_d19e62c43f_327 = value_327
        value_329 = local_t2p_l85_d19e62c43f_327
        value_330 = "create"
        value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
        value_332 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_329, value_331, True)
        local_t2p_l86_e42fdd540d_332 = value_332
        value_334 = local_t2p_l85_d19e62c43f_327
        value_335 = local_t2p_l86_e42fdd540d_332
        value_336 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_334, value_335, True)
        local_t2p_l87_b8501ed3b0_336 = value_336
        value_338 = local_t2p_l87_b8501ed3b0_336
        value_339 = local_t2p_l85_d19e62c43f_327
        value_340 = local_t2p_l86_e42fdd540d_332
        value_341 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l88_53a4f681e3_341 = value_341
        value_343 = local_t2p_l88_53a4f681e3_341
        value_344 = "getPrototypeOf"
        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
        value_346 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_343, value_345, True)
        local_t2p_l89_8ab40717a2_346 = value_346
        value_348 = local_t2p_l88_53a4f681e3_341
        value_349 = local_t2p_l89_8ab40717a2_346
        value_350 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_348, value_349, True)
        local_t2p_l90_7eadb0def4_350 = value_350
        value_352 = local_t2p_l90_7eadb0def4_350
        value_353 = local_t2p_l88_53a4f681e3_341
        value_354 = local_t2p_l89_8ab40717a2_346
        value_355 = local_t2p_l38_1ba6fabe56_3
        value_356 = _Cell(value_355)
        value_357 = _Vector([value_356], 1)
        local_t2p_l91_73f9084c56_357 = _Cell(value_357)
        value_359 = local_t2p_l91_73f9084c56_357
        value_360 = value_359
        value_361 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_352, value_353, value_354, value_360, True)
        value_362 = value_361
        value_363 = _Cell(value_362)
        value_364 = _Vector([value_363], 1)
        local_t2p_l92_887e886a3b_364 = _Cell(value_364)
        value_366 = local_t2p_l92_887e886a3b_364
        value_367 = value_366
        value_368 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_338, value_339, value_340, value_367, True)
        value_369 = value_368
        value_370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_326, value_369, True)
        value_371 = local_t2p_l42_cf6373f4d7_19
        local_t2p_l93_bae8f70828_371 = value_371
        value_373 = local_t2p_l93_bae8f70828_371
        value_374 = "set"
        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_374,))
        value_376 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_373, value_375, True)
        local_t2p_l94_457d2acd90_376 = value_376
        value_378 = local_t2p_l93_bae8f70828_371
        value_379 = local_t2p_l94_457d2acd90_376
        value_380 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_378, value_379, True)
        local_t2p_l95_83189293b8_380 = value_380
        value_382 = local_t2p_l95_83189293b8_380
        value_383 = local_t2p_l93_bae8f70828_371
        value_384 = local_t2p_l94_457d2acd90_376
        value_385 = local_t2p_l38_1ba6fabe56_3
        value_386 = _Cell(value_385)
        value_387 = local_t2p_l44_98e87f3811_23
        value_388 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_387, True)
        value_389 = _Cell(value_388)
        value_390 = _Vector([value_386, value_389], 2)
        local_t2p_l96_15cb31a92e_390 = _Cell(value_390)
        value_392 = local_t2p_l96_15cb31a92e_390
        value_393 = value_392
        value_394 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_382, value_383, value_384, value_393, True)
        value_395 = value_394
        value_396 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l97_710aa6b62f_396 = value_396
        value_398 = local_t2p_l97_710aa6b62f_396
        value_399 = "ownKeys"
        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_399,))
        value_401 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_398, value_400, True)
        local_t2p_l98_fb80d8a83a_401 = value_401
        value_403 = local_t2p_l97_710aa6b62f_396
        value_404 = local_t2p_l98_fb80d8a83a_401
        value_405 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_403, value_404, True)
        local_t2p_l99_92f082e013_405 = value_405
        value_407 = local_t2p_l99_92f082e013_405
        value_408 = local_t2p_l97_710aa6b62f_396
        value_409 = local_t2p_l98_fb80d8a83a_401
        value_410 = local_t2p_l38_1ba6fabe56_3
        value_411 = _Cell(value_410)
        value_412 = _Vector([value_411], 1)
        local_t2p_l100_b145b592de_412 = _Cell(value_412)
        value_414 = local_t2p_l100_b145b592de_412
        value_415 = value_414
        value_416 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_407, value_408, value_409, value_415, True)
        value_417 = value_416
        value_418 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_417, True)
        local_t2p_l101_11840e347f_418 = value_418
        value_420 = local_t2p_l101_11840e347f_418
        value_421 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_420, 0.0, True)
        local_t2p_l102_cfdbf1cea5_421 = value_421
        value_423 = None
        try:
            try:
                while True:
                    value_425 = local_t2p_l102_cfdbf1cea5_421
                    value_426 = value_425 >= 0.0
                    value_427 = value_426
                    if not value_427:
                        break
                    try:
                        def value_428():
                            nonlocal local_t2p_l102_cfdbf1cea5_421, local_t2p_l38_1ba6fabe56_3, local_t2p_l39_f5e4bdac94_4
                            value_429 = local_t2p_l101_11840e347f_418
                            value_430 = local_t2p_l102_cfdbf1cea5_421
                            value_431 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_429, value_430, True)
                            local_t2p_l103_c6600a5705_431 = value_431
                            value_433 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "descriptor", False, True)
                            local_t2p_l104_7e36effbcb_433 = value_433
                            value_435 = local_t2p_l104_7e36effbcb_433
                            value_436 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            local_t2p_l105_94afa48e74_436 = value_436
                            value_438 = local_t2p_l105_94afa48e74_436
                            value_439 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l106_ce297db04e_439 = value_439
                            value_441 = local_t2p_l106_ce297db04e_439
                            value_442 = "getOwnPropertyDescriptor"
                            value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_442,))
                            value_444 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_441, value_443, True)
                            local_t2p_l107_4e12ac27c8_444 = value_444
                            value_446 = local_t2p_l106_ce297db04e_439
                            value_447 = local_t2p_l107_4e12ac27c8_444
                            value_448 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_446, value_447, True)
                            local_t2p_l108_d9cd7b3475_448 = value_448
                            value_450 = local_t2p_l108_d9cd7b3475_448
                            value_451 = local_t2p_l106_ce297db04e_439
                            value_452 = local_t2p_l107_4e12ac27c8_444
                            value_453 = local_t2p_l38_1ba6fabe56_3
                            value_454 = _Cell(value_453)
                            value_455 = local_t2p_l103_c6600a5705_431
                            value_456 = _Cell(value_455)
                            value_457 = _Vector([value_454, value_456], 2)
                            local_t2p_l109_9cb708f1bd_457 = _Cell(value_457)
                            value_459 = local_t2p_l109_9cb708f1bd_457
                            value_460 = value_459
                            value_461 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_450, value_451, value_452, value_460, True)
                            value_462 = value_461
                            value_463 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_438, value_462, True)
                            value_464 = local_t2p_l105_94afa48e74_436
                            value_465 = value_464
                            value_466 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_435, value_465, True)
                            value_467 = local_t2p_l104_7e36effbcb_433
                            value_468 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_467, True)
                            value_469 = "value"
                            value_470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_469,))
                            value_471 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_468, value_470, True)
                            value_472 = value_471
                            value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_472,))
                            value_474 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_473, True)
                            if value_474:
                                value_475 = local_t2p_l104_7e36effbcb_433
                                value_476 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_475, True)
                                local_t2p_l110_ea352cdc7a_476 = value_476
                                value_478 = "value"
                                value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_478,))
                                local_t2p_l111_90fcc95819_479 = value_479
                                value_481 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                                local_t2p_l112_d2555c70f0_481 = value_481
                                value_483 = local_t2p_l112_d2555c70f0_481
                                value_484 = "apply"
                                value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_484,))
                                value_486 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_483, value_485, True)
                                local_t2p_l113_2af19f2002_486 = value_486
                                value_488 = local_t2p_l112_d2555c70f0_481
                                value_489 = local_t2p_l113_2af19f2002_486
                                value_490 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_488, value_489, True)
                                local_t2p_l114_c1b047f1d0_490 = value_490
                                value_492 = local_t2p_l114_c1b047f1d0_490
                                value_493 = local_t2p_l112_d2555c70f0_481
                                value_494 = local_t2p_l113_2af19f2002_486
                                def value_495():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_495()
                                    return _Function(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6, invoke, clone, state._function_code(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6), (state, ))
                                value_496 = value_495()
                                value_497 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:3574", "clone", 1.0, "", True, True, value_496, True)
                                value_498 = _Cell(value_497)
                                value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                value_500 = _Cell(value_499)
                                def value_501():
                                    nonlocal local_t2p_l102_cfdbf1cea5_421, local_t2p_l38_1ba6fabe56_3, local_t2p_l39_f5e4bdac94_4
                                    value_502 = local_t2p_l104_7e36effbcb_433
                                    value_503 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_502, True)
                                    value_504 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_503, "value", True)
                                    value_505 = _Cell(value_504)
                                    value_506 = local_t2p_l42_cf6373f4d7_19
                                    value_507 = _Cell(value_506)
                                    value_508 = _Vector([value_505, value_507], 2)
                                    local_t2p_l115_7d3eede67d_508 = _Cell(value_508)
                                    value_510 = local_t2p_l115_7d3eede67d_508
                                    value_511 = value_510
                                    return value_511
                                value_512 = value_501()
                                value_513 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_512, True)
                                value_514 = _Cell(value_513)
                                value_515 = _Vector([value_498, value_500, value_514], 3)
                                local_t2p_l116_1b5eaeac14_515 = _Cell(value_515)
                                value_517 = local_t2p_l116_1b5eaeac14_515
                                value_518 = value_517
                                value_519 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_492, value_493, value_494, value_518, True)
                                value_520 = value_519
                                local_t2p_l117_eddef7ff3e_520 = value_520
                                value_522 = local_t2p_l110_ea352cdc7a_476
                                value_523 = local_t2p_l111_90fcc95819_479
                                value_524 = local_t2p_l117_eddef7ff3e_520
                                value_525 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_522, value_523, value_524, True, True)
                                value_526 = local_t2p_l117_eddef7ff3e_520
                                value_527 = value_526
                                value_528 = value_527
                            else:
                                pass
                            value_529 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l118_0f6ac37989_529 = value_529
                            value_531 = local_t2p_l118_0f6ac37989_529
                            value_532 = "defineProperty"
                            value_533 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_532,))
                            value_534 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_531, value_533, True)
                            local_t2p_l119_ee62bc8e3f_534 = value_534
                            value_536 = local_t2p_l118_0f6ac37989_529
                            value_537 = local_t2p_l119_ee62bc8e3f_534
                            value_538 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_536, value_537, True)
                            local_t2p_l120_83e9545801_538 = value_538
                            value_540 = local_t2p_l120_83e9545801_538
                            value_541 = local_t2p_l118_0f6ac37989_529
                            value_542 = local_t2p_l119_ee62bc8e3f_534
                            value_543 = local_t2p_l44_98e87f3811_23
                            value_544 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_543, True)
                            value_545 = _Cell(value_544)
                            value_546 = local_t2p_l103_c6600a5705_431
                            value_547 = _Cell(value_546)
                            value_548 = local_t2p_l104_7e36effbcb_433
                            value_549 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_548, True)
                            value_550 = _Cell(value_549)
                            value_551 = _Vector([value_545, value_547, value_550], 3)
                            local_t2p_l121_e79894b9e9_551 = _Cell(value_551)
                            value_553 = local_t2p_l121_e79894b9e9_551
                            value_554 = value_553
                            value_555 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_540, value_541, value_542, value_554, True)
                            value_556 = value_555
                        value_428()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_557():
                            nonlocal local_t2p_l102_cfdbf1cea5_421, local_t2p_l38_1ba6fabe56_3, local_t2p_l39_f5e4bdac94_4
                            value_558 = local_t2p_l101_11840e347f_418
                            value_559 = local_t2p_l102_cfdbf1cea5_421
                            value_560 = value_559 + 1.0
                            value_561 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_558, value_560, True)
                            local_t2p_l102_cfdbf1cea5_421 = value_561
                        value_557()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_424:
                if value_424.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l122_6062ad4e09_561 = _Cell(value_424.value)
                    value_563 = None
                    try:
                        try:
                            def value_565():
                                nonlocal local_t2p_l102_cfdbf1cea5_421, local_t2p_l38_1ba6fabe56_3, local_t2p_l39_f5e4bdac94_4
                                value_566 = local_t2p_l101_11840e347f_418
                                value_567 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_566, True)
                            value_565()
                        except _Thrown as value_564:
                            if value_564.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l123_b768544202_567 = _Cell(value_564.value)
                            else:
                                raise
                    except BaseException as value_564:
                        value_563 = value_564
                    if not isinstance(value_563, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_563):
                                pass
                        except BaseException as value_564:
                            value_563 = value_564
                    if value_563 is not None:
                        raise value_563
                    value_569 = local_t2p_l122_6062ad4e09_561._value if not local_t2p_l122_6062ad4e09_561._state else local_t2p_l122_6062ad4e09_561.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_569, True)
                else:
                    raise
        except BaseException as value_424:
            value_423 = value_424
        if not isinstance(value_423, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_423):
                    value_570 = local_t2p_l101_11840e347f_418
                    value_571 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_570, True)
            except BaseException as value_424:
                value_423 = value_424
        if value_423 is not None:
            raise value_423
        value_572 = local_t2p_l44_98e87f3811_23
        value_573 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_572, True)
        raise _Return(value_573)
        value_574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_574)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf(state, local_t2p_l466_b2a921a891_0, local_t2p_l467_77efe3b9a4_1, local_t2p_l468_2160f67ed6_2, local_t2p_l469_aa49a37ac2_3, local_t2p_l470_0dc2b312c2_4, local_t2p_l471_c83676c4ec_5, local_t2p_l472_0e053d156a_6, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf"
    if not _by_value:
        local_t2p_l466_b2a921a891_0 = local_t2p_l466_b2a921a891_0._value if not local_t2p_l466_b2a921a891_0._state else local_t2p_l466_b2a921a891_0.get()
        local_t2p_l467_77efe3b9a4_1 = local_t2p_l467_77efe3b9a4_1._value if not local_t2p_l467_77efe3b9a4_1._state else local_t2p_l467_77efe3b9a4_1.get()
        local_t2p_l468_2160f67ed6_2 = local_t2p_l468_2160f67ed6_2._value if not local_t2p_l468_2160f67ed6_2._state else local_t2p_l468_2160f67ed6_2.get()
        local_t2p_l469_aa49a37ac2_3 = local_t2p_l469_aa49a37ac2_3._value if not local_t2p_l469_aa49a37ac2_3._state else local_t2p_l469_aa49a37ac2_3.get()
        local_t2p_l470_0dc2b312c2_4 = local_t2p_l470_0dc2b312c2_4._value if not local_t2p_l470_0dc2b312c2_4._state else local_t2p_l470_0dc2b312c2_4.get()
        local_t2p_l472_0e053d156a_6 = local_t2p_l472_0e053d156a_6._value if not local_t2p_l472_0e053d156a_6._state else local_t2p_l472_0e053d156a_6.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf, unit_51fda80c043a, unit_613f6f1db720
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_a as unit_613f6f1db720
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf = True
    try:
        value_8 = local_t2p_l466_b2a921a891_0
        value_9 = local_t2p_l467_77efe3b9a4_1
        value_10 = local_t2p_l468_2160f67ed6_2
        value_11 = local_t2p_l472_0e053d156a_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l469_aa49a37ac2_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l470_0dc2b312c2_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l472_0e053d156a_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_fn_6928_e1f2be3be0(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value
