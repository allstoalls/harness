# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463 = False
def fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_3 = local_t2p_l34_ff37ecc8ca_3._value if not local_t2p_l34_ff37ecc8ca_3._state else local_t2p_l34_ff37ecc8ca_3.get()
        local_t2p_l35_b2aa569bbd_4 = local_t2p_l35_b2aa569bbd_4._value if not local_t2p_l35_b2aa569bbd_4._state else local_t2p_l35_b2aa569bbd_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "args", False, True)
        local_t2p_l36_817f2a98e4_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "callbacks", True, True)
        local_t2p_l37_91a9f6584d_8 = value_8
        value_10 = local_t2p_l36_817f2a98e4_6
        value_11 = "internal/plugin"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l35_b2aa569bbd_4
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_13, value_15], 2)
        local_t2p_l38_1ba6fabe56_16 = _Cell(value_16)
        value_18 = local_t2p_l38_1ba6fabe56_16
        value_19 = value_18
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_19, True)
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_20, True)
        value_22 = local_t2p_l37_91a9f6584d_8
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_23, True)
        value_25 = None
        try:
            try:
                def value_27():
                    nonlocal local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4
                    value_28 = local_t2p_l34_ff37ecc8ca_3
                    value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "events", True)
                    local_t2p_l39_f5e4bdac94_29 = value_29
                    value_31 = local_t2p_l39_f5e4bdac94_29
                    value_32 = "dispatch"
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                    value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
                    local_t2p_l40_8779ef86a9_34 = value_34
                    value_36 = local_t2p_l39_f5e4bdac94_29
                    value_37 = local_t2p_l40_8779ef86a9_34
                    value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
                    local_t2p_l41_2e65edf862_38 = value_38
                    value_40 = local_t2p_l41_2e65edf862_38
                    value_41 = local_t2p_l39_f5e4bdac94_29
                    value_42 = local_t2p_l40_8779ef86a9_34
                    value_43 = "emit"
                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                    value_45 = _Cell(value_44)
                    value_46 = local_t2p_l36_817f2a98e4_6
                    value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
                    value_48 = _Cell(value_47)
                    value_49 = _Vector([value_45, value_48], 2)
                    local_t2p_l42_cf6373f4d7_49 = _Cell(value_49)
                    value_51 = local_t2p_l42_cf6373f4d7_49
                    value_52 = value_51
                    value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_52, True)
                    value_54 = value_53
                    return value_54
                value_55 = value_27()
                local_t2p_l43_afdf41e8b9_55 = value_55
                value_57 = local_t2p_l37_91a9f6584d_8
                value_58 = local_t2p_l43_afdf41e8b9_55
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_57, value_58, True)
                value_60 = local_t2p_l43_afdf41e8b9_55
                value_61 = value_60
                value_62 = value_61
            except _Thrown as value_26:
                if value_26.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l44_98e87f3811_62 = _Cell(value_26.value)
                    value_64 = local_t2p_l34_ff37ecc8ca_3
                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "logger", True)
                    local_t2p_l45_43479e4ff3_65 = value_65
                    value_67 = local_t2p_l45_43479e4ff3_65
                    value_68 = "error"
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                    value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
                    local_t2p_l46_1d7e83e9bb_70 = value_70
                    value_72 = local_t2p_l45_43479e4ff3_65
                    value_73 = local_t2p_l46_1d7e83e9bb_70
                    value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
                    local_t2p_l47_e24738c294_74 = value_74
                    value_76 = local_t2p_l47_e24738c294_74
                    value_77 = local_t2p_l45_43479e4ff3_65
                    value_78 = local_t2p_l46_1d7e83e9bb_70
                    def value_79():
                        nonlocal local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4
                        value_80 = local_t2p_l44_98e87f3811_62._value if not local_t2p_l44_98e87f3811_62._state else local_t2p_l44_98e87f3811_62.get()
                        value_81 = _Cell(value_80)
                        value_82 = _Vector([value_81], 1)
                        local_t2p_l48_6e13c3f6c3_82 = _Cell(value_82)
                        value_84 = local_t2p_l48_6e13c3f6c3_82
                        value_85 = value_84
                        return value_85
                    value_86 = value_79()
                    value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_86, True)
                    value_88 = value_87
                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    raise _Return(value_89)
                else:
                    raise
        except BaseException as value_26:
            value_25 = value_26
        if not isinstance(value_25, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_25):
                    pass
            except BaseException as value_26:
                value_25 = value_26
        if value_25 is not None:
            raise value_25
        value_90 = local_t2p_l37_91a9f6584d_8
        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
        value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_91, True)
        local_t2p_l49_dfa465f779_92 = value_92
        value_94 = local_t2p_l49_dfa465f779_92
        value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_94, 0.0, True)
        local_t2p_l50_a93244f920_95 = value_95
        value_97 = None
        try:
            try:
                while True:
                    value_99 = local_t2p_l50_a93244f920_95
                    value_100 = value_99 >= 0.0
                    value_101 = value_100
                    if not value_101:
                        break
                    try:
                        def value_102():
                            nonlocal local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l50_a93244f920_95
                            value_103 = local_t2p_l49_dfa465f779_92
                            value_104 = local_t2p_l50_a93244f920_95
                            value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_103, value_104, True)
                            local_t2p_l51_495981ac44_105 = value_105
                            value_107 = None
                            try:
                                try:
                                    value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "returned", False, True)
                                    local_t2p_l52_4223434bf1_109 = value_109
                                    value_111 = local_t2p_l52_4223434bf1_109
                                    value_112 = local_t2p_l51_495981ac44_105
                                    value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_114 = _Vector([], 0)
                                    local_t2p_l53_5fc9cb59f5_114 = _Cell(value_114)
                                    value_116 = local_t2p_l53_5fc9cb59f5_114
                                    value_117 = local_t2p_l36_817f2a98e4_6
                                    value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
                                    value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_116, value_118, True)
                                    value_120 = local_t2p_l53_5fc9cb59f5_114
                                    value_121 = value_120
                                    value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_112, value_113, value_121, "callback", True, True)
                                    value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_111, value_122, True)
                                    def value_124():
                                        nonlocal local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l50_a93244f920_95
                                        value_125 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
                                        local_t2p_l54_0591951947_125 = value_125
                                        value_127 = local_t2p_l54_0591951947_125
                                        value_128 = "resolve"
                                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                                        value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_127, value_129, True)
                                        local_t2p_l55_88de113ff7_130 = value_130
                                        value_132 = local_t2p_l54_0591951947_125
                                        value_133 = local_t2p_l55_88de113ff7_130
                                        value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_132, value_133, True)
                                        local_t2p_l56_3eec12e389_134 = value_134
                                        value_136 = local_t2p_l56_3eec12e389_134
                                        value_137 = local_t2p_l54_0591951947_125
                                        value_138 = local_t2p_l55_88de113ff7_130
                                        value_139 = local_t2p_l52_4223434bf1_109
                                        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
                                        value_141 = _Cell(value_140)
                                        value_142 = _Vector([value_141], 1)
                                        local_t2p_l57_b6d032597d_142 = _Cell(value_142)
                                        value_144 = local_t2p_l57_b6d032597d_142
                                        value_145 = value_144
                                        value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_136, value_137, value_138, value_145, True)
                                        value_147 = value_146
                                        return value_147
                                    value_148 = value_124()
                                    local_t2p_l58_6c79e4146d_148 = value_148
                                    value_150 = local_t2p_l58_6c79e4146d_148
                                    value_151 = "catch"
                                    value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                    value_153 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_150, value_152, True)
                                    local_t2p_l59_1390630493_153 = value_153
                                    value_155 = local_t2p_l58_6c79e4146d_148
                                    value_156 = local_t2p_l59_1390630493_153
                                    value_157 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_155, value_156, True)
                                    local_t2p_l60_9f8a8b22eb_157 = value_157
                                    value_159 = local_t2p_l60_9f8a8b22eb_157
                                    value_160 = local_t2p_l58_6c79e4146d_148
                                    value_161 = local_t2p_l59_1390630493_153
                                    value_162 = local_t2p_l34_ff37ecc8ca_3
                                    value_163 = _Cell(value_162)
                                    def value_164(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_165 = capture0._value if not capture0._state else capture0.get()
                                            value_166 = _storage._copy_e18b50ad06c684(value_165, True)
                                            value_167 = _Cell(value_166)
                                            return value_164(value_167)
                                        return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1), (state, capture0,))
                                    value_168 = value_164(value_163)
                                    value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_168, True)
                                    value_170 = _Cell(value_169)
                                    value_171 = _Vector([value_170], 1)
                                    local_t2p_l61_2f58a2b6a6_171 = _Cell(value_171)
                                    value_173 = local_t2p_l61_2f58a2b6a6_171
                                    value_174 = value_173
                                    value_175 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_159, value_160, value_161, value_174, True)
                                    value_176 = value_175
                                    value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_178 = value_177
                                except _Thrown as value_108:
                                    if value_108.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l62_b3013a9588_178 = _Cell(value_108.value)
                                        value_180 = local_t2p_l34_ff37ecc8ca_3
                                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_180, "logger", True)
                                        local_t2p_l63_db453540ac_181 = value_181
                                        value_183 = local_t2p_l63_db453540ac_181
                                        value_184 = "error"
                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                                        value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_183, value_185, True)
                                        local_t2p_l64_adcd6ff785_186 = value_186
                                        value_188 = local_t2p_l63_db453540ac_181
                                        value_189 = local_t2p_l64_adcd6ff785_186
                                        value_190 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_188, value_189, True)
                                        local_t2p_l65_f9c133897b_190 = value_190
                                        value_192 = local_t2p_l65_f9c133897b_190
                                        value_193 = local_t2p_l63_db453540ac_181
                                        value_194 = local_t2p_l64_adcd6ff785_186
                                        value_195 = local_t2p_l62_b3013a9588_178._value if not local_t2p_l62_b3013a9588_178._state else local_t2p_l62_b3013a9588_178.get()
                                        value_196 = _Cell(value_195)
                                        value_197 = _Vector([value_196], 1)
                                        local_t2p_l66_5e235f308e_197 = _Cell(value_197)
                                        value_199 = local_t2p_l66_5e235f308e_197
                                        value_200 = value_199
                                        value_201 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_192, value_193, value_194, value_200, True)
                                        value_202 = value_201
                                    else:
                                        raise
                            except BaseException as value_108:
                                value_107 = value_108
                            if not isinstance(value_107, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_107):
                                        pass
                                except BaseException as value_108:
                                    value_107 = value_108
                            if value_107 is not None:
                                raise value_107
                        value_102()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_203():
                            nonlocal local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l50_a93244f920_95
                            value_204 = local_t2p_l49_dfa465f779_92
                            value_205 = local_t2p_l50_a93244f920_95
                            value_206 = value_205 + 1.0
                            value_207 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_204, value_206, True)
                            local_t2p_l50_a93244f920_95 = value_207
                        value_203()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_98:
                if value_98.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l67_c324e1f797_207 = _Cell(value_98.value)
                    value_209 = None
                    try:
                        try:
                            def value_211():
                                nonlocal local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l50_a93244f920_95
                                value_212 = local_t2p_l49_dfa465f779_92
                                value_213 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_212, True)
                            value_211()
                        except _Thrown as value_210:
                            if value_210.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l68_7c1e8a52bd_213 = _Cell(value_210.value)
                            else:
                                raise
                    except BaseException as value_210:
                        value_209 = value_210
                    if not isinstance(value_209, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_209):
                                pass
                        except BaseException as value_210:
                            value_209 = value_210
                    if value_209 is not None:
                        raise value_209
                    value_215 = local_t2p_l67_c324e1f797_207._value if not local_t2p_l67_c324e1f797_207._state else local_t2p_l67_c324e1f797_207.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_215, True)
                else:
                    raise
        except BaseException as value_98:
            value_97 = value_98
        if not isinstance(value_97, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_97):
                    value_216 = local_t2p_l49_dfa465f779_92
                    value_217 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_216, True)
            except BaseException as value_98:
                value_97 = value_98
        if value_97 is not None:
            raise value_97
        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_218)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9"
    if not _by_value:
        local_t2p_l146_e0c98ecf34_0 = local_t2p_l146_e0c98ecf34_0._value if not local_t2p_l146_e0c98ecf34_0._state else local_t2p_l146_e0c98ecf34_0.get()
        local_t2p_l149_a3697c3e83_3 = local_t2p_l149_a3697c3e83_3._value if not local_t2p_l149_a3697c3e83_3._state else local_t2p_l149_a3697c3e83_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9 = True
    try:
        value_5 = local_t2p_l146_e0c98ecf34_0
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "ValidationError", True)
        local_t2p_l150_e87f8ce08f_6 = value_6
        value_8 = local_t2p_l150_e87f8ce08f_6
        value_9 = "normalizePath"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l151_9fc4f6207a_11 = value_11
        value_13 = local_t2p_l150_e87f8ce08f_6
        value_14 = local_t2p_l151_9fc4f6207a_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l152_3241db987f_15 = value_15
        value_17 = local_t2p_l152_3241db987f_15
        value_18 = local_t2p_l150_e87f8ce08f_6
        value_19 = local_t2p_l151_9fc4f6207a_11
        value_20 = local_t2p_l149_a3697c3e83_3
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l153_32630c5be0_22 = _Cell(value_22)
        value_24 = local_t2p_l153_32630c5be0_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        local_t2p_l154_d6377fcd0c_27 = value_27
        value_29 = local_t2p_l154_d6377fcd0c_27
        value_30 = "map"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l155_a896252f35_32 = value_32
        value_34 = local_t2p_l154_d6377fcd0c_27
        value_35 = local_t2p_l155_a896252f35_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l156_cfe87aebb9_36 = value_36
        value_38 = local_t2p_l156_cfe87aebb9_36
        value_39 = local_t2p_l154_d6377fcd0c_27
        value_40 = local_t2p_l155_a896252f35_32
        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l157_50fb04dc1b_43 = _Cell(value_43)
        value_45 = local_t2p_l157_50fb04dc1b_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        local_t2p_l158_d72a5b5a82_48 = value_48
        value_50 = local_t2p_l158_d72a5b5a82_48
        value_51 = "join"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l159_6525af1b89_53 = value_53
        value_55 = local_t2p_l158_d72a5b5a82_48
        value_56 = local_t2p_l159_6525af1b89_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l160_dba3228c45_57 = value_57
        value_59 = local_t2p_l160_dba3228c45_57
        value_60 = local_t2p_l158_d72a5b5a82_48
        value_61 = local_t2p_l159_6525af1b89_53
        value_62 = "."
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_64], 1)
        local_t2p_l161_56399994a4_65 = _Cell(value_65)
        value_67 = local_t2p_l161_56399994a4_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_68, True)
        value_70 = value_69
        return value_70
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_71
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3(state, local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1, local_t2p_l168_b0cb593167_2, local_t2p_l169_cfb1510321_3, local_t2p_l170_ee05324780_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3"
    if not _by_value:
        local_t2p_l166_17780fbaaa_0 = local_t2p_l166_17780fbaaa_0._value if not local_t2p_l166_17780fbaaa_0._state else local_t2p_l166_17780fbaaa_0.get()
        local_t2p_l170_ee05324780_4 = local_t2p_l170_ee05324780_4._value if not local_t2p_l170_ee05324780_4._state else local_t2p_l170_ee05324780_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3 = True
    try:
        value_6 = local_t2p_l170_ee05324780_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "path", True)
        local_t2p_l171_a234491217_7 = value_7
        value_9 = local_t2p_l171_a234491217_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l171_a234491217_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_16 = value_17
        else:
            value_18 = local_t2p_l171_a234491217_7
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "length", True)
            value_16 = value_19
        value_20 = value_16
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_22 = "  - "
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = local_t2p_l170_ee05324780_4
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "message", True)
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_25, True)
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_26, True)
            value_28 = " (at "
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = local_t2p_l166_17780fbaaa_0
            value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_30, "ValidationError", True)
            local_t2p_l172_329f1406cf_31 = value_31
            value_33 = local_t2p_l172_329f1406cf_31
            value_34 = "formatPath"
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
            value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
            local_t2p_l173_06567c6827_36 = value_36
            value_38 = local_t2p_l172_329f1406cf_31
            value_39 = local_t2p_l173_06567c6827_36
            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
            local_t2p_l174_40543aba3e_40 = value_40
            value_42 = local_t2p_l174_40543aba3e_40
            value_43 = local_t2p_l172_329f1406cf_31
            value_44 = local_t2p_l173_06567c6827_36
            value_45 = local_t2p_l170_ee05324780_4
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "path", True)
            value_47 = _Cell(value_46)
            value_48 = _Vector([value_47], 1)
            local_t2p_l175_9a4619eb6b_48 = _Cell(value_48)
            value_50 = local_t2p_l175_9a4619eb6b_48
            value_51 = value_50
            value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_51, True)
            value_53 = value_52
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_53, True)
            value_55 = ")"
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_54, value_56, True)
            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_29, value_57, True)
            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_27, value_58, True)
            return value_59
        else:
            value_60 = "  - "
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
            value_62 = local_t2p_l170_ee05324780_4
            value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "message", True)
            value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_63, True)
            value_65 = ""
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_64, value_66, True)
            value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_61, value_67, True)
            return value_68
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d"
    if not _by_value:
        local_t2p_l225_a8efe57cb0_0 = local_t2p_l225_a8efe57cb0_0._value if not local_t2p_l225_a8efe57cb0_0._state else local_t2p_l225_a8efe57cb0_0.get()
        local_t2p_l226_6c9e9c148d_1 = local_t2p_l226_6c9e9c148d_1._value if not local_t2p_l226_6c9e9c148d_1._state else local_t2p_l226_6c9e9c148d_1.get()
        local_t2p_l228_6a7fb1bc94_3 = local_t2p_l228_6a7fb1bc94_3._value if not local_t2p_l228_6a7fb1bc94_3._state else local_t2p_l228_6a7fb1bc94_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d, unit_11ed6c08da3e, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d = True
    try:
        value_5 = local_t2p_l226_6c9e9c148d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l228_6a7fb1bc94_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l225_a8efe57cb0_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l228_6a7fb1bc94_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l228_6a7fb1bc94_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c(state, local_t2p_l356_bd67c8ae33_0, local_t2p_l357_942e417ea2_1, local_t2p_l358_0a0b7adb78_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c"
    if not _by_value:
        local_t2p_l356_bd67c8ae33_0 = local_t2p_l356_bd67c8ae33_0._value if not local_t2p_l356_bd67c8ae33_0._state else local_t2p_l356_bd67c8ae33_0.get()
        local_t2p_l357_942e417ea2_1 = local_t2p_l357_942e417ea2_1._value if not local_t2p_l357_942e417ea2_1._state else local_t2p_l357_942e417ea2_1.get()
        local_t2p_l358_0a0b7adb78_2 = local_t2p_l358_0a0b7adb78_2._value if not local_t2p_l358_0a0b7adb78_2._state else local_t2p_l358_0a0b7adb78_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c, unit_514c3ba0a3be, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c = True
    try:
        value_4 = local_t2p_l356_bd67c8ae33_0
        value_5 = local_t2p_l357_942e417ea2_1
        value_6 = local_t2p_l358_0a0b7adb78_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_method_14_a924eed1e4(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499(state, local_t2p_l427_7597dba74e_0, local_t2p_l428_bb839307d8_1, local_t2p_l429_566fb868c4_2, local_t2p_l430_688a88d892_3, local_t2p_l431_a3c7a6ae7b_4, local_t2p_l432_a407c87dff_5, local_t2p_l433_9754cc4ce1_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499"
    if not _by_value:
        local_t2p_l427_7597dba74e_0 = local_t2p_l427_7597dba74e_0._value if not local_t2p_l427_7597dba74e_0._state else local_t2p_l427_7597dba74e_0.get()
        local_t2p_l428_bb839307d8_1 = local_t2p_l428_bb839307d8_1._value if not local_t2p_l428_bb839307d8_1._state else local_t2p_l428_bb839307d8_1.get()
        local_t2p_l429_566fb868c4_2 = local_t2p_l429_566fb868c4_2._value if not local_t2p_l429_566fb868c4_2._state else local_t2p_l429_566fb868c4_2.get()
        local_t2p_l430_688a88d892_3 = local_t2p_l430_688a88d892_3._value if not local_t2p_l430_688a88d892_3._state else local_t2p_l430_688a88d892_3.get()
        local_t2p_l431_a3c7a6ae7b_4 = local_t2p_l431_a3c7a6ae7b_4._value if not local_t2p_l431_a3c7a6ae7b_4._state else local_t2p_l431_a3c7a6ae7b_4.get()
        local_t2p_l432_a407c87dff_5 = local_t2p_l432_a407c87dff_5._value if not local_t2p_l432_a407c87dff_5._state else local_t2p_l432_a407c87dff_5.get()
        local_t2p_l433_9754cc4ce1_6 = local_t2p_l433_9754cc4ce1_6._value if not local_t2p_l433_9754cc4ce1_6._state else local_t2p_l433_9754cc4ce1_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499 = True
    try:
        value_8 = local_t2p_l433_9754cc4ce1_6
        value_9 = local_t2p_l433_9754cc4ce1_6
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9, True)
        value_11 = local_t2p_l427_7597dba74e_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l428_bb839307d8_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l429_566fb868c4_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l430_688a88d892_3
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l431_a3c7a6ae7b_4
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l432_a407c87dff_5
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _Cell(value_27)
                value_29 = capture2._value if not capture2._state else capture2.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture3._value if not capture3._state else capture3.get()
                value_33 = _Cell(value_32)
                value_34 = capture4._value if not capture4._state else capture4.get()
                value_35 = _Cell(value_34)
                value_36 = capture5._value if not capture5._state else capture5.get()
                value_37 = _Cell(value_36)
                return value_23(value_26, value_28, value_31, value_33, value_35, value_37)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_38 = value_23(value_12, value_14, value_16, value_18, value_20, value_22)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_8, value_10, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106(state, local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106"
    if not _by_value:
        local_t2p_l582_9d7e92cd4c_0 = local_t2p_l582_9d7e92cd4c_0._value if not local_t2p_l582_9d7e92cd4c_0._state else local_t2p_l582_9d7e92cd4c_0.get()
        local_t2p_l583_86a49d153c_1 = local_t2p_l583_86a49d153c_1._value if not local_t2p_l583_86a49d153c_1._state else local_t2p_l583_86a49d153c_1.get()
        local_t2p_l584_57f02854f9_2 = local_t2p_l584_57f02854f9_2._value if not local_t2p_l584_57f02854f9_2._state else local_t2p_l584_57f02854f9_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "oldEpoch", False, True)
        local_t2p_l585_ac66cdd81c_4 = value_4
        value_6 = local_t2p_l585_ac66cdd81c_4
        value_7 = local_t2p_l584_57f02854f9_2
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "epoch", True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_8, True)
        value_10 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, "composeError", "composeError", True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l582_9d7e92cd4c_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l583_86a49d153c_1
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l584_57f02854f9_2
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l585_ac66cdd81c_4
        value_20 = _Cell(value_19)
        def value_21(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                return value_21(value_23, value_26, value_29, value_31)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834), (state, capture0, capture1, capture2, capture3,))
        value_32 = value_21(value_14, value_16, value_18, value_20)
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l584_57f02854f9_2
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "getOuterStack", True)
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_34, value_37], 2)
        local_t2p_l586_d888c7611e_38 = _Cell(value_38)
        value_40 = local_t2p_l586_d888c7611e_38
        value_41 = value_40
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_41, "composeError", True, True)
        return value_42
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_43
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a(state, local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3, local_t2p_l643_9b82357b6d_4, local_t2p_l644_1fb6468999_5, local_t2p_l645_e74e9d1d11_6, local_t2p_l646_9f9576e58c_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a"
    if not _by_value:
        local_t2p_l639_d53044111a_0 = local_t2p_l639_d53044111a_0._value if not local_t2p_l639_d53044111a_0._state else local_t2p_l639_d53044111a_0.get()
        local_t2p_l640_85f8367caa_1 = local_t2p_l640_85f8367caa_1._value if not local_t2p_l640_85f8367caa_1._state else local_t2p_l640_85f8367caa_1.get()
        local_t2p_l641_85da2fe7a1_2 = local_t2p_l641_85da2fe7a1_2._value if not local_t2p_l641_85da2fe7a1_2._state else local_t2p_l641_85da2fe7a1_2.get()
        local_t2p_l642_998f1173c8_3 = local_t2p_l642_998f1173c8_3._value if not local_t2p_l642_998f1173c8_3._state else local_t2p_l642_998f1173c8_3.get()
        local_t2p_l643_9b82357b6d_4 = local_t2p_l643_9b82357b6d_4._value if not local_t2p_l643_9b82357b6d_4._state else local_t2p_l643_9b82357b6d_4.get()
        local_t2p_l644_1fb6468999_5 = local_t2p_l644_1fb6468999_5._value if not local_t2p_l644_1fb6468999_5._state else local_t2p_l644_1fb6468999_5.get()
        local_t2p_l646_9f9576e58c_7 = local_t2p_l646_9f9576e58c_7._value if not local_t2p_l646_9f9576e58c_7._state else local_t2p_l646_9f9576e58c_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a, unit_7d0fb497d195
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a = True
    try:
        value_9 = local_t2p_l639_d53044111a_0
        value_10 = local_t2p_l640_85f8367caa_1
        value_11 = local_t2p_l641_85da2fe7a1_2
        value_12 = local_t2p_l642_998f1173c8_3
        value_13 = local_t2p_l646_9f9576e58c_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l643_9b82357b6d_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l644_1fb6468999_5
        value_18 = _Cell(value_17)
        value_19 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2(state, local_t2p_l734_5594816b35_0, local_t2p_l735_f2e3b34d93_1, local_t2p_l736_ceda6febf0_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2"
    if not _by_value:
        local_t2p_l736_ceda6febf0_2 = local_t2p_l736_ceda6febf0_2._value if not local_t2p_l736_ceda6febf0_2._state else local_t2p_l736_ceda6febf0_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2 = True
    try:
        value_4 = local_t2p_l736_ceda6febf0_2
        value_5 = local_t2p_l736_ceda6febf0_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d(state, local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3, local_t2p_l875_a1e9e482e6_4, local_t2p_l876_47a0f54ff9_5, local_t2p_l877_419d30831f_6, local_t2p_l878_8a378dbd45_7, local_t2p_l879_00509f165a_8, local_t2p_l880_52670afae0_9, local_t2p_l881_b4a7eb71be_10, local_t2p_l882_9d551eadc5_11, local_t2p_l883_04753322ef_12, local_t2p_l884_c044311f5f_13, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d"
    if not _by_value:
        local_t2p_l871_93477ab4a2_0 = local_t2p_l871_93477ab4a2_0._value if not local_t2p_l871_93477ab4a2_0._state else local_t2p_l871_93477ab4a2_0.get()
        local_t2p_l872_b37558516d_1 = local_t2p_l872_b37558516d_1._value if not local_t2p_l872_b37558516d_1._state else local_t2p_l872_b37558516d_1.get()
        local_t2p_l873_0f0d041dcc_2 = local_t2p_l873_0f0d041dcc_2._value if not local_t2p_l873_0f0d041dcc_2._state else local_t2p_l873_0f0d041dcc_2.get()
        local_t2p_l874_6b05b47c9c_3 = local_t2p_l874_6b05b47c9c_3._value if not local_t2p_l874_6b05b47c9c_3._state else local_t2p_l874_6b05b47c9c_3.get()
        local_t2p_l875_a1e9e482e6_4 = local_t2p_l875_a1e9e482e6_4._value if not local_t2p_l875_a1e9e482e6_4._state else local_t2p_l875_a1e9e482e6_4.get()
        local_t2p_l876_47a0f54ff9_5 = local_t2p_l876_47a0f54ff9_5._value if not local_t2p_l876_47a0f54ff9_5._state else local_t2p_l876_47a0f54ff9_5.get()
        local_t2p_l877_419d30831f_6 = local_t2p_l877_419d30831f_6._value if not local_t2p_l877_419d30831f_6._state else local_t2p_l877_419d30831f_6.get()
        local_t2p_l878_8a378dbd45_7 = local_t2p_l878_8a378dbd45_7._value if not local_t2p_l878_8a378dbd45_7._state else local_t2p_l878_8a378dbd45_7.get()
        local_t2p_l879_00509f165a_8 = local_t2p_l879_00509f165a_8._value if not local_t2p_l879_00509f165a_8._state else local_t2p_l879_00509f165a_8.get()
        local_t2p_l880_52670afae0_9 = local_t2p_l880_52670afae0_9._value if not local_t2p_l880_52670afae0_9._state else local_t2p_l880_52670afae0_9.get()
        local_t2p_l881_b4a7eb71be_10 = local_t2p_l881_b4a7eb71be_10._value if not local_t2p_l881_b4a7eb71be_10._state else local_t2p_l881_b4a7eb71be_10.get()
        local_t2p_l882_9d551eadc5_11 = local_t2p_l882_9d551eadc5_11._value if not local_t2p_l882_9d551eadc5_11._state else local_t2p_l882_9d551eadc5_11.get()
        local_t2p_l884_c044311f5f_13 = local_t2p_l884_c044311f5f_13._value if not local_t2p_l884_c044311f5f_13._state else local_t2p_l884_c044311f5f_13.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d, unit_4d00454b338b
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d = True
    try:
        value_15 = local_t2p_l871_93477ab4a2_0
        value_16 = local_t2p_l872_b37558516d_1
        value_17 = local_t2p_l873_0f0d041dcc_2
        value_18 = local_t2p_l874_6b05b47c9c_3
        value_19 = local_t2p_l875_a1e9e482e6_4
        value_20 = local_t2p_l876_47a0f54ff9_5
        value_21 = local_t2p_l877_419d30831f_6
        value_22 = local_t2p_l878_8a378dbd45_7
        value_23 = local_t2p_l879_00509f165a_8
        value_24 = local_t2p_l880_52670afae0_9
        value_25 = local_t2p_l884_c044311f5f_13
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l881_b4a7eb71be_10
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l882_9d551eadc5_11
        value_30 = _Cell(value_29)
        value_31 = unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_fn_19615__e7376931d7(state, value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_23, value_24, value_26, value_28, value_30, True)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062(state, local_t2p_l956_b36f784e82_0, local_t2p_l957_c869e195b8_1, local_t2p_l958_98f1915cd5_2, local_t2p_l959_2bb5b029e5_3, local_t2p_l960_822107ecc4_4, local_t2p_l961_2d46d8b4ae_5, local_t2p_l962_0bd80b9ec5_6, local_t2p_l963_56f6105e34_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062"
    if not _by_value:
        local_t2p_l956_b36f784e82_0 = local_t2p_l956_b36f784e82_0._value if not local_t2p_l956_b36f784e82_0._state else local_t2p_l956_b36f784e82_0.get()
        local_t2p_l957_c869e195b8_1 = local_t2p_l957_c869e195b8_1._value if not local_t2p_l957_c869e195b8_1._state else local_t2p_l957_c869e195b8_1.get()
        local_t2p_l958_98f1915cd5_2 = local_t2p_l958_98f1915cd5_2._value if not local_t2p_l958_98f1915cd5_2._state else local_t2p_l958_98f1915cd5_2.get()
        local_t2p_l959_2bb5b029e5_3 = local_t2p_l959_2bb5b029e5_3._value if not local_t2p_l959_2bb5b029e5_3._state else local_t2p_l959_2bb5b029e5_3.get()
        local_t2p_l960_822107ecc4_4 = local_t2p_l960_822107ecc4_4._value if not local_t2p_l960_822107ecc4_4._state else local_t2p_l960_822107ecc4_4.get()
        local_t2p_l961_2d46d8b4ae_5 = local_t2p_l961_2d46d8b4ae_5._value if not local_t2p_l961_2d46d8b4ae_5._state else local_t2p_l961_2d46d8b4ae_5.get()
        local_t2p_l963_56f6105e34_7 = local_t2p_l963_56f6105e34_7._value if not local_t2p_l963_56f6105e34_7._state else local_t2p_l963_56f6105e34_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062 = True
    try:
        value_9 = local_t2p_l956_b36f784e82_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l957_c869e195b8_1
        value_12 = local_t2p_l958_98f1915cd5_2
        value_13 = local_t2p_l959_2bb5b029e5_3
        value_14 = local_t2p_l963_56f6105e34_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l960_822107ecc4_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l961_2d46d8b4ae_5
        value_19 = _Cell(value_18)
        value_20 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853(state, local_t2p_l972_aad8dd7193_0, local_t2p_l973_88efa1536a_1, local_t2p_l974_6c445a6902_2, local_t2p_l975_343ca477a0_3, local_t2p_l976_f1addb610b_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853"
    if not _by_value:
        local_t2p_l973_88efa1536a_1 = local_t2p_l973_88efa1536a_1._value if not local_t2p_l973_88efa1536a_1._state else local_t2p_l973_88efa1536a_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853 = True
    try:
        value_6 = local_t2p_l973_88efa1536a_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c(state, local_t2p_l1121_bb05cbfa67_0, local_t2p_l1122_b3c1f89f72_1, local_t2p_l1123_ac5b5e871f_2, local_t2p_l1124_23445257a5_3, local_t2p_l1125_d5b13939e9_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c"
    if not _by_value:
        local_t2p_l1121_bb05cbfa67_0 = local_t2p_l1121_bb05cbfa67_0._value if not local_t2p_l1121_bb05cbfa67_0._state else local_t2p_l1121_bb05cbfa67_0.get()
        local_t2p_l1122_b3c1f89f72_1 = local_t2p_l1122_b3c1f89f72_1._value if not local_t2p_l1122_b3c1f89f72_1._state else local_t2p_l1122_b3c1f89f72_1.get()
        local_t2p_l1123_ac5b5e871f_2 = local_t2p_l1123_ac5b5e871f_2._value if not local_t2p_l1123_ac5b5e871f_2._state else local_t2p_l1123_ac5b5e871f_2.get()
        local_t2p_l1125_d5b13939e9_4 = local_t2p_l1125_d5b13939e9_4._value if not local_t2p_l1125_d5b13939e9_4._state else local_t2p_l1125_d5b13939e9_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c, unit_11ed6c08da3e, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c = True
    try:
        value_6 = local_t2p_l1121_bb05cbfa67_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1125_d5b13939e9_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1122_b3c1f89f72_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1123_ac5b5e871f_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1125_d5b13939e9_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b(state, local_t2p_l1213_2ffbcadcdd_0, local_t2p_l1214_d0c12f42cc_1, local_t2p_l1215_3a5ab4ce02_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b"
    if not _by_value:
        local_t2p_l1213_2ffbcadcdd_0 = local_t2p_l1213_2ffbcadcdd_0._value if not local_t2p_l1213_2ffbcadcdd_0._state else local_t2p_l1213_2ffbcadcdd_0.get()
        local_t2p_l1214_d0c12f42cc_1 = local_t2p_l1214_d0c12f42cc_1._value if not local_t2p_l1214_d0c12f42cc_1._state else local_t2p_l1214_d0c12f42cc_1.get()
        local_t2p_l1215_3a5ab4ce02_2 = local_t2p_l1215_3a5ab4ce02_2._value if not local_t2p_l1215_3a5ab4ce02_2._state else local_t2p_l1215_3a5ab4ce02_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b, unit_51fda80c043a, unit_5bbac5f8a3a6
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b = True
    try:
        value_4 = local_t2p_l1213_2ffbcadcdd_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1214_d0c12f42cc_1
        value_7 = local_t2p_l1215_3a5ab4ce02_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6(state, local_t2p_l1216_857f50a0c3_0, local_t2p_l1217_1b81d688bf_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6"
    if not _by_value:
        local_t2p_l1217_1b81d688bf_1 = local_t2p_l1217_1b81d688bf_1._value if not local_t2p_l1217_1b81d688bf_1._state else local_t2p_l1217_1b81d688bf_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6 = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "epoch", True, True)
        local_t2p_l1218_4fbac1cb27_3 = value_3
        value_5 = local_t2p_l1218_4fbac1cb27_3
        value_6 = ""
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l1217_1b81d688bf_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "_revision", True)
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_9, True)
        value_11 = ""
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_10, value_12, True)
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_5, value_14, True)
        value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1219_c8cb06d6da_16 = value_16
        value_18 = local_t2p_l1219_c8cb06d6da_16
        value_19 = "keys"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
        local_t2p_l1220_2a7be5cfb2_21 = value_21
        value_23 = local_t2p_l1219_c8cb06d6da_16
        value_24 = local_t2p_l1220_2a7be5cfb2_21
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
        local_t2p_l1221_e72ebc42ad_25 = value_25
        value_27 = local_t2p_l1221_e72ebc42ad_25
        value_28 = local_t2p_l1219_c8cb06d6da_16
        value_29 = local_t2p_l1220_2a7be5cfb2_21
        value_30 = local_t2p_l1217_1b81d688bf_1
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "inject", True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l1222_94c6521933_33 = _Cell(value_33)
        value_35 = local_t2p_l1222_94c6521933_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_36, True)
        value_38 = value_37
        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_38, True)
        local_t2p_l1223_4ef665522d_39 = value_39
        value_41 = local_t2p_l1223_4ef665522d_39
        value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_41, 0.0, True)
        local_t2p_l1224_64b0c2da61_42 = value_42
        value_44 = None
        try:
            try:
                while True:
                    value_46 = local_t2p_l1224_64b0c2da61_42
                    value_47 = value_46 >= 0.0
                    value_48 = value_47
                    if not value_48:
                        break
                    try:
                        def value_49():
                            nonlocal local_t2p_l1217_1b81d688bf_1, local_t2p_l1224_64b0c2da61_42
                            value_50 = local_t2p_l1223_4ef665522d_39
                            value_51 = local_t2p_l1224_64b0c2da61_42
                            value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_50, value_51, True)
                            value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_52, True)
                            local_t2p_l1225_5f46dc2204_53 = value_53
                            value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "impl", False, True)
                            local_t2p_l1226_e7e65226d2_55 = value_55
                            value_57 = local_t2p_l1226_e7e65226d2_55
                            value_58 = local_t2p_l1217_1b81d688bf_1
                            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "_store", True)
                            value_60 = local_t2p_l1225_5f46dc2204_53
                            value_61 = value_60
                            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                            value_63 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_59, value_62, True)
                            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_63, True)
                            value_65 = local_t2p_l1226_e7e65226d2_55
                            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
                            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66, True)
                            value_68 = not (value_67)
                            value_69 = value_68
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
                            if value_71:
                                value_72 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
                                value_72 = value_72._value if not value_72._state else value_72.get()
                                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, "INACTIVE", True)
                                local_t2p_l1227_ef2c531b43_73 = value_73
                                value_75 = local_t2p_l1218_4fbac1cb27_3
                                value_76 = local_t2p_l1227_ef2c531b43_73
                                value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_75, value_76, True)
                                value_78 = local_t2p_l1227_ef2c531b43_73
                                value_79 = value_78
                                value_80 = value_79
                                raise _Break()
                            else:
                                pass
                            value_81 = local_t2p_l1218_4fbac1cb27_3
                            value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_81, "epoch", True)
                            local_t2p_l1228_8a8582b8d4_82 = value_82
                            value_84 = local_t2p_l1228_8a8582b8d4_82
                            value_85 = ":"
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                            value_87 = local_t2p_l1226_e7e65226d2_55
                            value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
                            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_88, "uid", True)
                            value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_86, value_89, True)
                            value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_84, value_90, True)
                            local_t2p_l1229_d26f282504_91 = value_91
                            value_93 = local_t2p_l1218_4fbac1cb27_3
                            value_94 = local_t2p_l1229_d26f282504_91
                            value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_93, value_94, True)
                            value_96 = local_t2p_l1229_d26f282504_91
                            value_97 = value_96
                            value_98 = value_97
                            value_99 = value_98
                        value_49()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_100():
                            nonlocal local_t2p_l1217_1b81d688bf_1, local_t2p_l1224_64b0c2da61_42
                            value_101 = local_t2p_l1223_4ef665522d_39
                            value_102 = local_t2p_l1224_64b0c2da61_42
                            value_103 = value_102 + 1.0
                            value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_101, value_103, True)
                            local_t2p_l1224_64b0c2da61_42 = value_104
                        value_100()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_45:
                if value_45.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1230_61b738fa33_104 = _Cell(value_45.value)
                    value_106 = None
                    try:
                        try:
                            def value_108():
                                nonlocal local_t2p_l1217_1b81d688bf_1, local_t2p_l1224_64b0c2da61_42
                                value_109 = local_t2p_l1223_4ef665522d_39
                                value_110 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_109, True)
                            value_108()
                        except _Thrown as value_107:
                            if value_107.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1231_ab187d4a51_110 = _Cell(value_107.value)
                            else:
                                raise
                    except BaseException as value_107:
                        value_106 = value_107
                    if not isinstance(value_106, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_106):
                                pass
                        except BaseException as value_107:
                            value_106 = value_107
                    if value_106 is not None:
                        raise value_106
                    value_112 = local_t2p_l1230_61b738fa33_104._value if not local_t2p_l1230_61b738fa33_104._state else local_t2p_l1230_61b738fa33_104.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_112, True)
                else:
                    raise
        except BaseException as value_45:
            value_44 = value_45
        if not isinstance(value_44, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_44):
                    value_113 = local_t2p_l1223_4ef665522d_39
                    value_114 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_113, True)
            except BaseException as value_45:
                value_44 = value_45
        if value_44 is not None:
            raise value_44
        value_115 = local_t2p_l1217_1b81d688bf_1
        local_t2p_l1232_a20fc405fc_115 = value_115
        value_117 = local_t2p_l1232_a20fc405fc_115
        value_118 = "_setEpoch"
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_117, value_119, True)
        local_t2p_l1233_02930c609c_120 = value_120
        value_122 = local_t2p_l1232_a20fc405fc_115
        value_123 = local_t2p_l1233_02930c609c_120
        value_124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_122, value_123, True)
        local_t2p_l1234_31d2410eb2_124 = value_124
        value_126 = local_t2p_l1234_31d2410eb2_124
        value_127 = local_t2p_l1232_a20fc405fc_115
        value_128 = local_t2p_l1233_02930c609c_120
        value_129 = local_t2p_l1218_4fbac1cb27_3
        value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129, True)
        value_131 = _Cell(value_130)
        value_132 = _Vector([value_131], 1)
        local_t2p_l1235_32a929953e_132 = _Cell(value_132)
        value_134 = local_t2p_l1235_32a929953e_132
        value_135 = value_134
        value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_126, value_127, value_128, value_135, True)
        value_137 = value_136
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_138)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2(state, local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2"
    if not _by_value:
        local_t2p_l1269_3d3f5a42c0_0 = local_t2p_l1269_3d3f5a42c0_0._value if not local_t2p_l1269_3d3f5a42c0_0._state else local_t2p_l1269_3d3f5a42c0_0.get()
        local_t2p_l1270_8ea8a6f395_1 = local_t2p_l1270_8ea8a6f395_1._value if not local_t2p_l1270_8ea8a6f395_1._state else local_t2p_l1270_8ea8a6f395_1.get()
        local_t2p_l1271_b9456dd8da_2 = local_t2p_l1271_b9456dd8da_2._value if not local_t2p_l1271_b9456dd8da_2._state else local_t2p_l1271_b9456dd8da_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2, unit_4d89f1d7a209, unit_51fda80c043a, unit_5af20307eeeb, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "oldEpoch", False, True)
        local_t2p_l1272_9f2f24446b_4 = value_4
        value_6 = local_t2p_l1272_9f2f24446b_4
        value_7 = local_t2p_l1270_8ea8a6f395_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "_runner", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "epoch", True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_9, True)
        value_11 = local_t2p_l1271_b9456dd8da_2
        value_12 = local_t2p_l1272_9f2f24446b_4
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_13, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_18
        else:
            pass
        value_19 = local_t2p_l1270_8ea8a6f395_1
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "_error", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_22
        else:
            pass
        value_23 = local_t2p_l1270_8ea8a6f395_1
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "_runner", True)
        local_t2p_l1273_f9a4ae6046_24 = value_24
        value_26 = "epoch"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        local_t2p_l1274_8901729a71_27 = value_27
        value_29 = local_t2p_l1271_b9456dd8da_2
        local_t2p_l1275_9115866005_29 = value_29
        value_31 = local_t2p_l1273_f9a4ae6046_24
        value_32 = local_t2p_l1274_8901729a71_27
        value_33 = local_t2p_l1275_9115866005_29
        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_31, value_32, value_33, True, True)
        value_35 = local_t2p_l1275_9115866005_29
        value_36 = value_35
        value_37 = value_36
        value_38 = local_t2p_l1270_8ea8a6f395_1
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "inertia", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        if value_40:
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_41
        else:
            pass
        value_42 = local_t2p_l1270_8ea8a6f395_1
        local_t2p_l1276_43936b19d9_42 = value_42
        value_44 = local_t2p_l1276_43936b19d9_42
        value_45 = "_updateState"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
        local_t2p_l1277_94638e1996_47 = value_47
        value_49 = local_t2p_l1276_43936b19d9_42
        value_50 = local_t2p_l1277_94638e1996_47
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
        local_t2p_l1278_68996767a6_51 = value_51
        value_53 = local_t2p_l1278_68996767a6_51
        value_54 = local_t2p_l1276_43936b19d9_42
        value_55 = local_t2p_l1277_94638e1996_47
        value_56 = local_t2p_l1269_3d3f5a42c0_0
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l1270_8ea8a6f395_1
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l1271_b9456dd8da_2
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l1272_9f2f24446b_4
        value_63 = _Cell(value_62)
        def value_64(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2391_9bb641cae0(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _Cell(value_65)
                value_67 = capture1._value if not capture1._state else capture1.get()
                value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                value_69 = _Cell(value_68)
                value_70 = capture2._value if not capture2._state else capture2.get()
                value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                value_72 = _Cell(value_71)
                value_73 = capture3._value if not capture3._state else capture3.get()
                value_74 = _Cell(value_73)
                return value_64(value_66, value_69, value_72, value_74)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2391_9bb641cae0, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2391_9bb641cae0), (state, capture0, capture1, capture2, capture3,))
        value_75 = value_64(value_57, value_59, value_61, value_63)
        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_75, True)
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_77], 1)
        local_t2p_l1279_3218deda96_78 = _Cell(value_78)
        value_80 = local_t2p_l1279_3218deda96_78
        value_81 = value_80
        value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_81, True)
        value_83 = value_82
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_84
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069(state, local_t2p_l1373_3dd7f02064_0, local_t2p_l1374_66dc219c2c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069"
    if not _by_value:
        local_t2p_l1373_3dd7f02064_0 = local_t2p_l1373_3dd7f02064_0._value if not local_t2p_l1373_3dd7f02064_0._state else local_t2p_l1373_3dd7f02064_0.get()
        local_t2p_l1374_66dc219c2c_1 = local_t2p_l1374_66dc219c2c_1._value if not local_t2p_l1374_66dc219c2c_1._state else local_t2p_l1374_66dc219c2c_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069, unit_46d50e75275d, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069 = True
    try:
        value_3 = local_t2p_l1374_66dc219c2c_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1374_66dc219c2c_1
            value_7 = local_t2p_l1373_3dd7f02064_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1374_66dc219c2c_1
            value_15 = local_t2p_l1373_3dd7f02064_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6(state, local_t2p_l1385_7ba36f6e3a_0, local_t2p_l1386_3afbee3b07_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6"
    if not _by_value:
        local_t2p_l1385_7ba36f6e3a_0 = local_t2p_l1385_7ba36f6e3a_0._value if not local_t2p_l1385_7ba36f6e3a_0._state else local_t2p_l1385_7ba36f6e3a_0.get()
        local_t2p_l1386_3afbee3b07_1 = local_t2p_l1386_3afbee3b07_1._value if not local_t2p_l1386_3afbee3b07_1._state else local_t2p_l1386_3afbee3b07_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6, unit_7d0fb497d195, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6 = True
    try:
        value_3 = local_t2p_l1386_3afbee3b07_1
        value_4 = local_t2p_l1386_3afbee3b07_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "reason_25976", value_5, True)
        value_7 = local_t2p_l1386_3afbee3b07_1
        value_8 = local_t2p_l1385_7ba36f6e3a_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f(state, local_t2p_l1433_0edc1c16a8_0, local_t2p_l1434_1598aff987_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f"
    if not _by_value:
        local_t2p_l1433_0edc1c16a8_0 = local_t2p_l1433_0edc1c16a8_0._value if not local_t2p_l1433_0edc1c16a8_0._state else local_t2p_l1433_0edc1c16a8_0.get()
        local_t2p_l1434_1598aff987_1 = local_t2p_l1434_1598aff987_1._value if not local_t2p_l1434_1598aff987_1._state else local_t2p_l1434_1598aff987_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f = True
    try:
        value_3 = local_t2p_l1434_1598aff987_1
        value_4 = local_t2p_l1434_1598aff987_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "impl_25665", value_5, True)
        value_7 = local_t2p_l1434_1598aff987_1
        value_8 = local_t2p_l1433_0edc1c16a8_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4(state, local_t2p_l1510_6138a3bfe8_0, local_t2p_l1511_ccf4a2c3c8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4"
    if not _by_value:
        local_t2p_l1510_6138a3bfe8_0 = local_t2p_l1510_6138a3bfe8_0._value if not local_t2p_l1510_6138a3bfe8_0._state else local_t2p_l1510_6138a3bfe8_0.get()
        local_t2p_l1511_ccf4a2c3c8_1 = local_t2p_l1511_ccf4a2c3c8_1._value if not local_t2p_l1511_ccf4a2c3c8_1._state else local_t2p_l1511_ccf4a2c3c8_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4, unit_7d0fb497d195, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4 = True
    try:
        value_3 = local_t2p_l1511_ccf4a2c3c8_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1511_ccf4a2c3c8_1
            value_7 = local_t2p_l1510_6138a3bfe8_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1511_ccf4a2c3c8_1
            value_15 = local_t2p_l1510_6138a3bfe8_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5(state, local_t2p_l1544_fd520a9449_0, local_t2p_l1545_5900c977cb_1, local_t2p_l1546_4e29da307b_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5"
    if not _by_value:
        local_t2p_l1544_fd520a9449_0 = local_t2p_l1544_fd520a9449_0._value if not local_t2p_l1544_fd520a9449_0._state else local_t2p_l1544_fd520a9449_0.get()
        local_t2p_l1545_5900c977cb_1 = local_t2p_l1545_5900c977cb_1._value if not local_t2p_l1545_5900c977cb_1._state else local_t2p_l1545_5900c977cb_1.get()
        local_t2p_l1546_4e29da307b_2 = local_t2p_l1546_4e29da307b_2._value if not local_t2p_l1546_4e29da307b_2._state else local_t2p_l1546_4e29da307b_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5, unit_11ed6c08da3e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5 = True
    try:
        value_4 = local_t2p_l1546_4e29da307b_2
        value_5 = local_t2p_l1544_fd520a9449_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1545_5900c977cb_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_9(value_12, value_14)
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a), (state, capture0, capture1,))
        value_15 = value_9(value_6, value_8)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_4, value_15, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8(state, local_t2p_l1655_2e621b3027_0, local_t2p_l1656_22616d5f26_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8"
    if not _by_value:
        local_t2p_l1655_2e621b3027_0 = local_t2p_l1655_2e621b3027_0._value if not local_t2p_l1655_2e621b3027_0._state else local_t2p_l1655_2e621b3027_0.get()
        local_t2p_l1656_22616d5f26_1 = local_t2p_l1656_22616d5f26_1._value if not local_t2p_l1656_22616d5f26_1._state else local_t2p_l1656_22616d5f26_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8, unit_4d00454b338b, unit_5af20307eeeb, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8 = True
    try:
        value_3 = local_t2p_l1656_22616d5f26_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1656_22616d5f26_1
            value_7 = local_t2p_l1655_2e621b3027_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1656_22616d5f26_1
            value_15 = local_t2p_l1655_2e621b3027_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a(state, local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1, local_t2p_l1666_30135c028e_2, local_t2p_l1667_c06ade3d60_3, local_t2p_l1668_37c393edcf_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a"
    if not _by_value:
        local_t2p_l1668_37c393edcf_4 = local_t2p_l1668_37c393edcf_4._value if not local_t2p_l1668_37c393edcf_4._state else local_t2p_l1668_37c393edcf_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a = True
    try:
        value_6 = local_t2p_l1668_37c393edcf_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "dependents", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "size", True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318(state, local_t2p_l1674_9f13339adc_0, local_t2p_l1675_fb8b5f4f14_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318"
    if not _by_value:
        local_t2p_l1674_9f13339adc_0 = local_t2p_l1674_9f13339adc_0._value if not local_t2p_l1674_9f13339adc_0._state else local_t2p_l1674_9f13339adc_0.get()
        local_t2p_l1675_fb8b5f4f14_1 = local_t2p_l1675_fb8b5f4f14_1._value if not local_t2p_l1675_fb8b5f4f14_1._state else local_t2p_l1675_fb8b5f4f14_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318, unit_514c3ba0a3be, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a0a667bbea49, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318 = True
    try:
        value_3 = local_t2p_l1675_fb8b5f4f14_1
        value_4 = _Vector([], 0)
        local_t2p_l1676_cd24b91367_4 = _Cell(value_4)
        value_6 = local_t2p_l1676_cd24b91367_4
        value_7 = local_t2p_l1675_fb8b5f4f14_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "provisions", True)
        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_6, value_9, True)
        value_11 = local_t2p_l1676_cd24b91367_4
        value_12 = value_11
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_12, True)
        local_t2p_l1677_ab66f141b7_13 = value_13
        value_15 = local_t2p_l1677_ab66f141b7_13
        value_16 = "some"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l1678_c6eacc41ab_18 = value_18
        value_20 = local_t2p_l1677_ab66f141b7_13
        value_21 = local_t2p_l1678_c6eacc41ab_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l1679_46fe852cfd_22 = value_22
        value_24 = local_t2p_l1679_46fe852cfd_22
        value_25 = local_t2p_l1677_ab66f141b7_13
        value_26 = local_t2p_l1678_c6eacc41ab_18
        value_27 = local_t2p_l1674_9f13339adc_0
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l1680_abe991f14e_35 = _Cell(value_35)
        value_37 = local_t2p_l1680_abe991f14e_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_38, True)
        value_40 = value_39
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_40, True)
        value_42 = local_t2p_l1675_fb8b5f4f14_1
        value_43 = local_t2p_l1674_9f13339adc_0
        value_44 = _Cell(value_43)
        def value_45(capture0):
            def invoke(argument1):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df(state, capture0, _Cell(argument1))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                return value_45(value_47)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df), (state, capture0,))
        value_48 = value_45(value_44)
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_48, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a(state, local_t2p_l1701_d334225e2d_0, local_t2p_l1702_81478edeba_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a"
    if not _by_value:
        local_t2p_l1701_d334225e2d_0 = local_t2p_l1701_d334225e2d_0._value if not local_t2p_l1701_d334225e2d_0._state else local_t2p_l1701_d334225e2d_0.get()
        local_t2p_l1702_81478edeba_1 = local_t2p_l1702_81478edeba_1._value if not local_t2p_l1702_81478edeba_1._state else local_t2p_l1702_81478edeba_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a, unit_11ed6c08da3e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a = True
    try:
        value_3 = local_t2p_l1702_81478edeba_1
        value_4 = local_t2p_l1701_d334225e2d_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3(state, local_t2p_l1705_ce9486d568_0, local_t2p_l1706_072e590982_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3"
    if not _by_value:
        local_t2p_l1705_ce9486d568_0 = local_t2p_l1705_ce9486d568_0._value if not local_t2p_l1705_ce9486d568_0._state else local_t2p_l1705_ce9486d568_0.get()
        local_t2p_l1706_072e590982_1 = local_t2p_l1706_072e590982_1._value if not local_t2p_l1706_072e590982_1._state else local_t2p_l1706_072e590982_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3 = True
    try:
        value_3 = local_t2p_l1706_072e590982_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l1707_3c87365ab9_4 = value_4
        value_6 = "_execution"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1708_1a9188ee38_7 = value_7
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l1709_3be538cd91_9 = value_9
        value_11 = local_t2p_l1707_3c87365ab9_4
        value_12 = local_t2p_l1708_1a9188ee38_7
        value_13 = local_t2p_l1709_3be538cd91_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l1709_3be538cd91_9
        value_16 = value_15
        value_17 = value_16
        value_18 = local_t2p_l1706_072e590982_1
        value_19 = local_t2p_l1705_ce9486d568_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318(state, capture0, _Cell(argument1))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2(state, local_t2p_l1712_3c4a552f24_0, local_t2p_l1713_0e73cc2573_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2"
    if not _by_value:
        local_t2p_l1712_3c4a552f24_0 = local_t2p_l1712_3c4a552f24_0._value if not local_t2p_l1712_3c4a552f24_0._state else local_t2p_l1712_3c4a552f24_0.get()
        local_t2p_l1713_0e73cc2573_1 = local_t2p_l1713_0e73cc2573_1._value if not local_t2p_l1713_0e73cc2573_1._state else local_t2p_l1713_0e73cc2573_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2, unit_7d0fb497d195, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2 = True
    try:
        value_3 = local_t2p_l1713_0e73cc2573_1
        value_4 = local_t2p_l1713_0e73cc2573_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_execution", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l1713_0e73cc2573_1
        value_9 = local_t2p_l1712_3c4a552f24_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741(state, local_t2p_l1795_d9fa071600_0, local_t2p_l1796_098da13589_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741"
    if not _by_value:
        local_t2p_l1795_d9fa071600_0 = local_t2p_l1795_d9fa071600_0._value if not local_t2p_l1795_d9fa071600_0._state else local_t2p_l1795_d9fa071600_0.get()
        local_t2p_l1796_098da13589_1 = local_t2p_l1796_098da13589_1._value if not local_t2p_l1796_098da13589_1._state else local_t2p_l1796_098da13589_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741, unit_2f3b6f3333d2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741 = True
    try:
        value_3 = local_t2p_l1796_098da13589_1
        value_4 = local_t2p_l1796_098da13589_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "fiber_28889", value_5, True)
        value_7 = local_t2p_l1796_098da13589_1
        value_8 = local_t2p_l1795_d9fa071600_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f(state, local_t2p_l1976_c970d5e38d_0, local_t2p_l1977_65456ad143_1, local_t2p_l1978_833417d2ba_2, local_t2p_l1979_35e71cff7b_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36(state, local_t2p_l2001_7ef093e21e_0, local_t2p_l2002_46b133a14b_1, local_t2p_l2003_7af383778a_2, local_t2p_l2004_c38ca3cb0f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36"
    if not _by_value:
        local_t2p_l2001_7ef093e21e_0 = local_t2p_l2001_7ef093e21e_0._value if not local_t2p_l2001_7ef093e21e_0._state else local_t2p_l2001_7ef093e21e_0.get()
        local_t2p_l2002_46b133a14b_1 = local_t2p_l2002_46b133a14b_1._value if not local_t2p_l2002_46b133a14b_1._state else local_t2p_l2002_46b133a14b_1.get()
        local_t2p_l2003_7af383778a_2 = local_t2p_l2003_7af383778a_2._value if not local_t2p_l2003_7af383778a_2._state else local_t2p_l2003_7af383778a_2.get()
        local_t2p_l2004_c38ca3cb0f_3 = local_t2p_l2004_c38ca3cb0f_3._value if not local_t2p_l2004_c38ca3cb0f_3._state else local_t2p_l2004_c38ca3cb0f_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36, unit_2f3b6f3333d2, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36 = True
    try:
        value_5 = local_t2p_l2004_c38ca3cb0f_3
        value_6 = local_t2p_l2004_c38ca3cb0f_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "inertia", True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8, True)
        value_10 = local_t2p_l2004_c38ca3cb0f_3
        value_11 = local_t2p_l2001_7ef093e21e_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2002_46b133a14b_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2003_7af383778a_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                return value_17(value_20, value_23, value_25)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0), (state, capture0, capture1, capture2,))
        value_26 = value_17(value_12, value_14, value_16)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78(state, local_t2p_l2063_eb7db15486_0, local_t2p_l2064_4787004fb5_1, local_t2p_l2065_f818bd569b_2, local_t2p_l2066_d5a66c5a64_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78"
    if not _by_value:
        local_t2p_l2063_eb7db15486_0 = local_t2p_l2063_eb7db15486_0._value if not local_t2p_l2063_eb7db15486_0._state else local_t2p_l2063_eb7db15486_0.get()
        local_t2p_l2064_4787004fb5_1 = local_t2p_l2064_4787004fb5_1._value if not local_t2p_l2064_4787004fb5_1._state else local_t2p_l2064_4787004fb5_1.get()
        local_t2p_l2065_f818bd569b_2 = local_t2p_l2065_f818bd569b_2._value if not local_t2p_l2065_f818bd569b_2._state else local_t2p_l2065_f818bd569b_2.get()
        local_t2p_l2066_d5a66c5a64_3 = local_t2p_l2066_d5a66c5a64_3._value if not local_t2p_l2066_d5a66c5a64_3._state else local_t2p_l2066_d5a66c5a64_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78, unit_4d89f1d7a209, unit_5af20307eeeb, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78 = True
    try:
        value_5 = local_t2p_l2066_d5a66c5a64_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_5, True)
        local_t2p_l2067_d8eca857ac_6 = value_6
        value_8 = "_disposed"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        local_t2p_l2068_5377bab668_9 = value_9
        value_11 = True
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        local_t2p_l2069_8a3b829e20_12 = value_12
        value_14 = local_t2p_l2067_d8eca857ac_6
        value_15 = local_t2p_l2068_5377bab668_9
        value_16 = local_t2p_l2069_8a3b829e20_12
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_14, value_15, value_16, True, True)
        value_18 = local_t2p_l2069_8a3b829e20_12
        value_19 = value_18
        value_20 = value_19
        value_21 = local_t2p_l2066_d5a66c5a64_3
        value_22 = local_t2p_l2063_eb7db15486_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l2064_4787004fb5_1
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l2065_f818bd569b_2
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture1._value if not capture1._state else capture1.get()
                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                value_34 = _Cell(value_33)
                value_35 = capture2._value if not capture2._state else capture2.get()
                value_36 = _Cell(value_35)
                return value_28(value_31, value_34, value_36)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455), (state, capture0, capture1, capture2,))
        value_37 = value_28(value_23, value_25, value_27)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b = False
def fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b(state, local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6, local_t2p_l2145_586903718d_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b"
    if not _by_value:
        local_t2p_l2138_70ba8f31e4_0 = local_t2p_l2138_70ba8f31e4_0._value if not local_t2p_l2138_70ba8f31e4_0._state else local_t2p_l2138_70ba8f31e4_0.get()
        local_t2p_l2139_af7692fc3a_1 = local_t2p_l2139_af7692fc3a_1._value if not local_t2p_l2139_af7692fc3a_1._state else local_t2p_l2139_af7692fc3a_1.get()
        local_t2p_l2140_a332380b36_2 = local_t2p_l2140_a332380b36_2._value if not local_t2p_l2140_a332380b36_2._state else local_t2p_l2140_a332380b36_2.get()
        local_t2p_l2141_f343ed8047_3 = local_t2p_l2141_f343ed8047_3._value if not local_t2p_l2141_f343ed8047_3._state else local_t2p_l2141_f343ed8047_3.get()
        local_t2p_l2142_9ddc4df635_4 = local_t2p_l2142_9ddc4df635_4._value if not local_t2p_l2142_9ddc4df635_4._state else local_t2p_l2142_9ddc4df635_4.get()
        local_t2p_l2143_af3c324277_5 = local_t2p_l2143_af3c324277_5._value if not local_t2p_l2143_af3c324277_5._state else local_t2p_l2143_af3c324277_5.get()
        local_t2p_l2144_a848b50348_6 = local_t2p_l2144_a848b50348_6._value if not local_t2p_l2144_a848b50348_6._state else local_t2p_l2144_a848b50348_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_5b13a77dc822, unit_5bbac5f8a3a6, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b = True
    try:
        value_9 = local_t2p_l2139_af7692fc3a_1
        value_10 = local_t2p_l2140_a332380b36_2
        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_9, "parent", value_10, True)
        value_12 = local_t2p_l2139_af7692fc3a_1
        value_13 = local_t2p_l2142_9ddc4df635_4
        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_12, "inject", value_13, True)
        value_15 = local_t2p_l2139_af7692fc3a_1
        value_16 = local_t2p_l2143_af3c324277_5
        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_15, "runtime", value_16, True)
        value_18 = local_t2p_l2139_af7692fc3a_1
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_18, "id", value_19, True)
        value_21 = local_t2p_l2139_af7692fc3a_1
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_21, "ctx", value_22, True)
        value_24 = local_t2p_l2139_af7692fc3a_1
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_24, "config", value_25, True)
        value_27 = local_t2p_l2139_af7692fc3a_1
        value_28 = 0.0
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_27, "state", value_29, True)
        value_31 = local_t2p_l2139_af7692fc3a_1
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_31, "dispose", value_32, True)
        value_34 = local_t2p_l2139_af7692fc3a_1
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_34, "committed", value_35, True)
        value_37 = local_t2p_l2139_af7692fc3a_1
        value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_39 = _Vector([], 0)
        local_t2p_l2146_336636d9f4_39 = _Cell(value_39)
        value_41 = local_t2p_l2146_336636d9f4_39
        value_42 = value_41
        value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_38, value_42, True)
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_37, "provisions", value_43, True)
        value_45 = local_t2p_l2139_af7692fc3a_1
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_45, "inertia", value_46, True)
        value_48 = local_t2p_l2139_af7692fc3a_1
        value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l2147_f4b405b5bc_49 = value_49
        value_51 = local_t2p_l2147_f4b405b5bc_49
        value_52 = "create"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
        local_t2p_l2148_b0c31e9121_54 = value_54
        value_56 = local_t2p_l2147_f4b405b5bc_49
        value_57 = local_t2p_l2148_b0c31e9121_54
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
        local_t2p_l2149_7e8e6a5ec7_58 = value_58
        value_60 = local_t2p_l2149_7e8e6a5ec7_58
        value_61 = local_t2p_l2147_f4b405b5bc_49
        value_62 = local_t2p_l2148_b0c31e9121_54
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_64], 1)
        local_t2p_l2150_67249b4711_65 = _Cell(value_65)
        value_67 = local_t2p_l2150_67249b4711_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_68, True)
        value_70 = value_69
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_48, "_hooks", value_70, True)
        value_72 = local_t2p_l2139_af7692fc3a_1
        value_73 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_73, "DisposableList", "DisposableList", True)
        value_75 = _Vector([], 0)
        local_t2p_l2151_c22b369a8e_75 = _Cell(value_75)
        value_77 = local_t2p_l2151_c22b369a8e_75
        value_78 = value_77
        value_79 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_74, value_78, True)
        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_72, "_disposables", value_79, True)
        value_81 = local_t2p_l2139_af7692fc3a_1
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_81, "context", value_82, True)
        value_84 = local_t2p_l2139_af7692fc3a_1
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_84, "_error", value_85, True)
        value_87 = local_t2p_l2139_af7692fc3a_1
        value_88 = False
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
        value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_87, "_disposed", value_89, True)
        value_91 = local_t2p_l2139_af7692fc3a_1
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_91, "_execution", value_92, True)
        value_94 = local_t2p_l2139_af7692fc3a_1
        value_95 = 0.0
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_95,))
        value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_94, "_revision", value_96, True)
        value_98 = local_t2p_l2139_af7692fc3a_1
        value_99 = 0.0
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
        value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_98, "_configRevision", value_100, True)
        value_102 = local_t2p_l2139_af7692fc3a_1
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_102, "_effectiveConfig", value_103, True)
        value_105 = local_t2p_l2139_af7692fc3a_1
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_105, "_runner", value_106, True)
        value_108 = local_t2p_l2139_af7692fc3a_1
        value_109 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l2152_c7ee8a98fe_109 = value_109
        value_111 = local_t2p_l2152_c7ee8a98fe_109
        value_112 = "create"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_113, True)
        local_t2p_l2153_4c8d611b52_114 = value_114
        value_116 = local_t2p_l2152_c7ee8a98fe_109
        value_117 = local_t2p_l2153_4c8d611b52_114
        value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_116, value_117, True)
        local_t2p_l2154_e34bf3a406_118 = value_118
        value_120 = local_t2p_l2154_e34bf3a406_118
        value_121 = local_t2p_l2152_c7ee8a98fe_109
        value_122 = local_t2p_l2153_4c8d611b52_114
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_124 = _Cell(value_123)
        value_125 = _Vector([value_124], 1)
        local_t2p_l2155_4d58ccb075_125 = _Cell(value_125)
        value_127 = local_t2p_l2155_4d58ccb075_125
        value_128 = value_127
        value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_120, value_121, value_122, value_128, True)
        value_130 = value_129
        value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_108, "_store", value_130, True)
        value_132 = local_t2p_l2139_af7692fc3a_1
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_132, "_release", value_133, True)
        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "collect", False, True)
        local_t2p_l2156_3417de69d5_135 = value_135
        value_137 = local_t2p_l2139_af7692fc3a_1
        local_t2p_l2157_93a8b1c3f5_137 = value_137
        value_139 = "config"
        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
        local_t2p_l2158_8e8c6bef3e_140 = value_140
        value_142 = local_t2p_l2141_f343ed8047_3
        local_t2p_l2159_dafe2c5c42_142 = value_142
        value_144 = local_t2p_l2157_93a8b1c3f5_137
        value_145 = local_t2p_l2158_8e8c6bef3e_140
        value_146 = local_t2p_l2159_dafe2c5c42_142
        value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_144, value_145, value_146, True, True)
        value_148 = local_t2p_l2159_dafe2c5c42_142
        value_149 = value_148
        value_150 = value_149
        value_151 = local_t2p_l2156_3417de69d5_135
        value_152 = local_t2p_l2138_70ba8f31e4_0
        value_153 = _Cell(value_152)
        value_154 = local_t2p_l2139_af7692fc3a_1
        value_155 = _Cell(value_154)
        def value_156(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_157 = capture0._value if not capture0._state else capture0.get()
                value_158 = _Cell(value_157)
                value_159 = capture1._value if not capture1._state else capture1.get()
                value_160 = _storage._copy_e18b50ad06c684(value_159, True)
                value_161 = _Cell(value_160)
                return value_156(value_158, value_161)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17), (state, capture0, capture1,))
        value_162 = value_156(value_153, value_155)
        value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "collect", 1.0, "", False, True, value_162, True)
        value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_151, value_163, True)
        value_165 = local_t2p_l2143_af3c324277_5
        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_165, True)
        if value_166:
            value_167 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2160_492c193f66_167 = value_167
            value_169 = "id"
            value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
            local_t2p_l2161_f4c16a19cc_170 = value_170
            value_172 = local_t2p_l2140_a332380b36_2
            value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "registry", True)
            value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_173, "counter", True)
            local_t2p_l2162_9f7c4d84a0_174 = value_174
            value_176 = local_t2p_l2160_492c193f66_167
            value_177 = local_t2p_l2161_f4c16a19cc_170
            value_178 = local_t2p_l2162_9f7c4d84a0_174
            value_179 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_176, value_177, value_178, True, True)
            value_180 = local_t2p_l2162_9f7c4d84a0_174
            value_181 = value_180
            value_182 = value_181
            value_183 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2163_6d3055cabd_183 = value_183
            value_185 = "ctx"
            value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
            local_t2p_l2164_d42d538b08_186 = value_186
            value_188 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2165_2db45e4e8b_188 = value_188
            value_190 = "context"
            value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
            local_t2p_l2166_d0676de4a1_191 = value_191
            def value_193():
                nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6
                value_194 = local_t2p_l2140_a332380b36_2
                local_t2p_l2167_87c3888e67_194 = value_194
                value_196 = local_t2p_l2167_87c3888e67_194
                value_197 = "extend"
                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                value_199 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_196, value_198, True)
                local_t2p_l2168_ed4a0afd03_199 = value_199
                value_201 = local_t2p_l2167_87c3888e67_194
                value_202 = local_t2p_l2168_ed4a0afd03_199
                value_203 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_201, value_202, True)
                local_t2p_l2169_c902aa9eac_203 = value_203
                value_205 = local_t2p_l2169_c902aa9eac_203
                value_206 = local_t2p_l2167_87c3888e67_194
                value_207 = local_t2p_l2168_ed4a0afd03_199
                value_208 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l2170_7df8a7419c_208 = value_208
                value_210 = local_t2p_l2170_7df8a7419c_208
                value_211 = local_t2p_l2139_af7692fc3a_1
                value_212 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_210, "fiber", value_211, True)
                value_213 = local_t2p_l2170_7df8a7419c_208
                value_214 = value_213
                value_215 = _Cell(value_214)
                value_216 = _Vector([value_215], 1)
                local_t2p_l2171_ce8cce2c40_216 = _Cell(value_216)
                value_218 = local_t2p_l2171_ce8cce2c40_216
                value_219 = value_218
                value_220 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_205, value_206, value_207, value_219, True)
                value_221 = value_220
                local_t2p_l2172_eb77ed1e84_221 = value_221
                value_223 = local_t2p_l2165_2db45e4e8b_188
                value_224 = local_t2p_l2166_d0676de4a1_191
                value_225 = local_t2p_l2172_eb77ed1e84_221
                value_226 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_223, value_224, value_225, True, True)
                value_227 = local_t2p_l2172_eb77ed1e84_221
                value_228 = value_227
                return value_228
            value_229 = value_193()
            value_230 = value_229
            local_t2p_l2173_c718be7f16_230 = value_230
            value_232 = local_t2p_l2163_6d3055cabd_183
            value_233 = local_t2p_l2164_d42d538b08_186
            value_234 = local_t2p_l2173_c718be7f16_230
            value_235 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_232, value_233, value_234, True, True)
            value_236 = local_t2p_l2173_c718be7f16_230
            value_237 = value_236
            value_238 = value_237
            value_239 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2174_e12d54565e_239 = value_239
            value_241 = "_runner"
            value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
            local_t2p_l2175_b072bcca05_242 = value_242
            value_244 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l2176_62e1e9d264_244 = value_244
            value_246 = local_t2p_l2176_62e1e9d264_244
            value_247 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
            value_247 = value_247._value if not value_247._state else value_247.get()
            value_248 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_247, "INACTIVE", True)
            value_249 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_246, "epoch", value_248, True)
            value_250 = local_t2p_l2176_62e1e9d264_244
            value_251 = local_t2p_l2144_a848b50348_6
            value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_250, "getOuterStack", value_251, True)
            value_253 = local_t2p_l2176_62e1e9d264_244
            value_254 = local_t2p_l2138_70ba8f31e4_0
            value_255 = _Cell(value_254)
            value_256 = local_t2p_l2143_af3c324277_5
            value_257 = _Cell(value_256)
            def value_258(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_259 = capture0._value if not capture0._state else capture0.get()
                    value_260 = _Cell(value_259)
                    value_261 = capture1._value if not capture1._state else capture1.get()
                    value_262 = _storage._copy_e18b50ad06c684(value_261, True)
                    value_263 = _Cell(value_262)
                    return value_258(value_260, value_263)
                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173), (state, capture0, capture1,))
            value_264 = value_258(value_255, value_257)
            value_265 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "execute", 0.0, "", True, True, value_264, True)
            value_266 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_253, "execute", value_265, True)
            value_267 = local_t2p_l2176_62e1e9d264_244
            value_268 = local_t2p_l2156_3417de69d5_135
            value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268, True)
            value_270 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_267, "collect", value_269, True)
            value_271 = local_t2p_l2176_62e1e9d264_244
            value_272 = value_271
            local_t2p_l2177_1529e6bfb8_272 = value_272
            value_274 = local_t2p_l2174_e12d54565e_239
            value_275 = local_t2p_l2175_b072bcca05_242
            value_276 = local_t2p_l2177_1529e6bfb8_272
            value_277 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_274, value_275, value_276, True, True)
            value_278 = local_t2p_l2177_1529e6bfb8_272
            value_279 = value_278
            value_280 = value_279
            value_281 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2178_38b58ab1e0_281 = value_281
            value_283 = "dispose"
            value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
            local_t2p_l2179_f924bfa8a1_284 = value_284
            value_286 = local_t2p_l2140_a332380b36_2
            value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_286, "fiber", True)
            local_t2p_l2180_de97ee5f90_287 = value_287
            value_289 = local_t2p_l2180_de97ee5f90_287
            value_290 = "effect"
            value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
            value_292 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_289, value_291, True)
            local_t2p_l2181_74553be107_292 = value_292
            value_294 = local_t2p_l2180_de97ee5f90_287
            value_295 = local_t2p_l2181_74553be107_292
            value_296 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_294, value_295, True)
            local_t2p_l2182_0f3b409b9e_296 = value_296
            value_298 = local_t2p_l2182_0f3b409b9e_296
            value_299 = local_t2p_l2180_de97ee5f90_287
            value_300 = local_t2p_l2181_74553be107_292
            def value_301():
                nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6
                value_302 = local_t2p_l2138_70ba8f31e4_0
                value_303 = _Cell(value_302)
                value_304 = local_t2p_l2139_af7692fc3a_1
                value_305 = _Cell(value_304)
                value_306 = local_t2p_l2143_af3c324277_5
                value_307 = _Cell(value_306)
                def value_308(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_309 = capture0._value if not capture0._state else capture0.get()
                        value_310 = _Cell(value_309)
                        value_311 = capture1._value if not capture1._state else capture1.get()
                        value_312 = _storage._copy_e18b50ad06c684(value_311, True)
                        value_313 = _Cell(value_312)
                        value_314 = capture2._value if not capture2._state else capture2.get()
                        value_315 = _storage._copy_e18b50ad06c684(value_314, True)
                        value_316 = _Cell(value_315)
                        return value_308(value_310, value_313, value_316)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8), (state, capture0, capture1, capture2,))
                value_317 = value_308(value_303, value_305, value_307)
                value_318 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_317, True)
                value_319 = _Cell(value_318)
                value_320 = "ctx.use()"
                value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
                value_322 = _Cell(value_321)
                value_323 = _Vector([value_319, value_322], 2)
                local_t2p_l2183_8bc93859a1_323 = _Cell(value_323)
                value_325 = local_t2p_l2183_8bc93859a1_323
                value_326 = value_325
                return value_326
            value_327 = value_301()
            value_328 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_298, value_299, value_300, value_327, True)
            value_329 = value_328
            local_t2p_l2184_9f42a4bd69_329 = value_329
            value_331 = local_t2p_l2178_38b58ab1e0_281
            value_332 = local_t2p_l2179_f924bfa8a1_284
            value_333 = local_t2p_l2184_9f42a4bd69_329
            value_334 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_331, value_332, value_333, True, True)
            value_335 = local_t2p_l2184_9f42a4bd69_329
            value_336 = value_335
            value_337 = value_336
            value_338 = None
            try:
                try:
                    value_340 = local_t2p_l2139_af7692fc3a_1
                    value_341 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_340, "context", True)
                    local_t2p_l2185_58c475bb7c_341 = value_341
                    value_343 = local_t2p_l2185_58c475bb7c_341
                    value_344 = "emit"
                    value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                    value_346 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_343, value_345, True)
                    local_t2p_l2186_5ac137252b_346 = value_346
                    value_348 = local_t2p_l2185_58c475bb7c_341
                    value_349 = local_t2p_l2186_5ac137252b_346
                    value_350 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_348, value_349, True)
                    local_t2p_l2187_98a3ab2c70_350 = value_350
                    value_352 = local_t2p_l2187_98a3ab2c70_350
                    value_353 = local_t2p_l2185_58c475bb7c_341
                    value_354 = local_t2p_l2186_5ac137252b_346
                    def value_355():
                        nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6
                        value_356 = "internal/plugin"
                        value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_356,))
                        value_358 = _Cell(value_357)
                        value_359 = local_t2p_l2139_af7692fc3a_1
                        value_360 = _Cell(value_359)
                        value_361 = _Vector([value_358, value_360], 2)
                        local_t2p_l2188_503b36c4b5_361 = _Cell(value_361)
                        value_363 = local_t2p_l2188_503b36c4b5_361
                        value_364 = value_363
                        return value_364
                    value_365 = value_355()
                    value_366 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_352, value_353, value_354, value_365, True)
                    value_367 = value_366
                except _Thrown as value_339:
                    if value_339.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l2189_c95ce782d4_367 = _Cell(value_339.value)
                        def value_369():
                            nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6
                            value_370 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
                            local_t2p_l2190_68946f6079_370 = value_370
                            value_372 = local_t2p_l2190_68946f6079_370
                            value_373 = "resolve"
                            value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                            value_375 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_372, value_374, True)
                            local_t2p_l2191_fdd3f9dae6_375 = value_375
                            value_377 = local_t2p_l2190_68946f6079_370
                            value_378 = local_t2p_l2191_fdd3f9dae6_375
                            value_379 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_377, value_378, True)
                            local_t2p_l2192_5d1ef80db9_379 = value_379
                            value_381 = local_t2p_l2192_5d1ef80db9_379
                            value_382 = local_t2p_l2190_68946f6079_370
                            value_383 = local_t2p_l2191_fdd3f9dae6_375
                            value_384 = local_t2p_l2139_af7692fc3a_1
                            local_t2p_l2193_ac1846a32d_384 = value_384
                            value_386 = local_t2p_l2193_ac1846a32d_384
                            value_387 = "dispose"
                            value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_387,))
                            value_389 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_386, value_388, True)
                            local_t2p_l2194_af407fae4f_389 = value_389
                            value_391 = local_t2p_l2193_ac1846a32d_384
                            value_392 = local_t2p_l2194_af407fae4f_389
                            value_393 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_391, value_392, True)
                            local_t2p_l2195_c3c4fc91dd_393 = value_393
                            value_395 = local_t2p_l2195_c3c4fc91dd_393
                            value_396 = local_t2p_l2193_ac1846a32d_384
                            value_397 = local_t2p_l2194_af407fae4f_389
                            value_398 = _Vector([], 0)
                            local_t2p_l2196_3c6419624f_398 = _Cell(value_398)
                            value_400 = local_t2p_l2196_3c6419624f_398
                            value_401 = value_400
                            value_402 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_395, value_396, value_397, value_401, True)
                            value_403 = value_402
                            value_404 = _Cell(value_403)
                            value_405 = _Vector([value_404], 1)
                            local_t2p_l2197_874d0bf6f4_405 = _Cell(value_405)
                            value_407 = local_t2p_l2197_874d0bf6f4_405
                            value_408 = value_407
                            value_409 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_381, value_382, value_383, value_408, True)
                            value_410 = value_409
                            local_t2p_l2198_0cc618c779_410 = value_410
                            value_412 = local_t2p_l2198_0cc618c779_410
                            value_413 = "catch"
                            value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                            value_415 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_412, value_414, True)
                            local_t2p_l2199_cf8cf7ed6a_415 = value_415
                            value_417 = local_t2p_l2198_0cc618c779_410
                            value_418 = local_t2p_l2199_cf8cf7ed6a_415
                            value_419 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_417, value_418, True)
                            local_t2p_l2200_6ccf5f0f22_419 = value_419
                            value_421 = local_t2p_l2200_6ccf5f0f22_419
                            value_422 = local_t2p_l2198_0cc618c779_410
                            value_423 = local_t2p_l2199_cf8cf7ed6a_415
                            value_424 = local_t2p_l2138_70ba8f31e4_0
                            value_425 = _Cell(value_424)
                            value_426 = local_t2p_l2139_af7692fc3a_1
                            value_427 = _Cell(value_426)
                            def value_428(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_429 = capture0._value if not capture0._state else capture0.get()
                                    value_430 = _Cell(value_429)
                                    value_431 = capture1._value if not capture1._state else capture1.get()
                                    value_432 = _storage._copy_e18b50ad06c684(value_431, True)
                                    value_433 = _Cell(value_432)
                                    return value_428(value_430, value_433)
                                return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0), (state, capture0, capture1,))
                            value_434 = value_428(value_425, value_427)
                            value_435 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_434, True)
                            value_436 = _Cell(value_435)
                            value_437 = _Vector([value_436], 1)
                            local_t2p_l2201_f1a41e2beb_437 = _Cell(value_437)
                            value_439 = local_t2p_l2201_f1a41e2beb_437
                            value_440 = value_439
                            value_441 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_421, value_422, value_423, value_440, True)
                            value_442 = value_441
                            value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_444 = value_443
                            return value_444
                        value_445 = value_369()
                        value_446 = local_t2p_l2189_c95ce782d4_367._value if not local_t2p_l2189_c95ce782d4_367._state else local_t2p_l2189_c95ce782d4_367.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_446, True)
                    else:
                        raise
            except BaseException as value_339:
                value_338 = value_339
            if not isinstance(value_338, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_338):
                        pass
                except BaseException as value_339:
                    value_338 = value_339
            if value_338 is not None:
                raise value_338
            value_447 = local_t2p_l2139_af7692fc3a_1
            value_448 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_447, "isDisposed", True)
            value_449 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_448, True)
            value_450 = not (value_449)
            value_451 = value_450
            value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_451,))
            local_t2p_l2202_b1dbdc3107_452 = value_452
            value_454 = local_t2p_l2202_b1dbdc3107_452
            value_455 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_454, True)
            if value_455:
                value_457 = local_t2p_l2140_a332380b36_2
                value_458 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_457, "fiber", True)
                value_459 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_458, "isLive", True)
                value_456 = value_459
            else:
                value_460 = local_t2p_l2202_b1dbdc3107_452
                value_456 = value_460
            value_461 = value_456
            value_462 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_461, True)
            if value_462:
                def value_463():
                    nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6
                    value_464 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l2203_03124d8564_464 = value_464
                    value_466 = local_t2p_l2203_03124d8564_464
                    value_467 = "keys"
                    value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_467,))
                    value_469 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_466, value_468, True)
                    local_t2p_l2204_b1cee2ea92_469 = value_469
                    value_471 = local_t2p_l2203_03124d8564_464
                    value_472 = local_t2p_l2204_b1cee2ea92_469
                    value_473 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_471, value_472, True)
                    local_t2p_l2205_6b8e7f2aa9_473 = value_473
                    value_475 = local_t2p_l2205_6b8e7f2aa9_473
                    value_476 = local_t2p_l2203_03124d8564_464
                    value_477 = local_t2p_l2204_b1cee2ea92_469
                    value_478 = local_t2p_l2139_af7692fc3a_1
                    value_479 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_478, "inject", True)
                    value_480 = _Cell(value_479)
                    value_481 = _Vector([value_480], 1)
                    local_t2p_l2206_50b2a06aa9_481 = _Cell(value_481)
                    value_483 = local_t2p_l2206_50b2a06aa9_481
                    value_484 = value_483
                    value_485 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_475, value_476, value_477, value_484, True)
                    value_486 = value_485
                    return value_486
                value_487 = value_463()
                value_488 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_487, True)
                local_t2p_l2207_7e6b794f58_488 = value_488
                value_490 = local_t2p_l2207_7e6b794f58_488
                value_491 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_490, 0.0, True)
                local_t2p_l2208_2e513eded3_491 = value_491
                value_493 = None
                try:
                    try:
                        def value_495():
                            nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6, local_t2p_l2208_2e513eded3_491
                            while True:
                                value_496 = local_t2p_l2208_2e513eded3_491
                                value_497 = value_496 >= 0.0
                                value_498 = value_497
                                if not value_498:
                                    break
                                try:
                                    value_499 = local_t2p_l2207_7e6b794f58_488
                                    value_500 = local_t2p_l2208_2e513eded3_491
                                    value_501 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_499, value_500, True)
                                    value_502 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_501, True)
                                    local_t2p_l2209_153e489c1a_502 = value_502
                                    value_504 = local_t2p_l2139_af7692fc3a_1
                                    local_t2p_l2210_b4a30a906c_504 = value_504
                                    value_506 = local_t2p_l2210_b4a30a906c_504
                                    value_507 = "_checkImpl"
                                    value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_507,))
                                    value_509 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_506, value_508, True)
                                    local_t2p_l2211_88f19e068a_509 = value_509
                                    value_511 = local_t2p_l2210_b4a30a906c_504
                                    value_512 = local_t2p_l2211_88f19e068a_509
                                    value_513 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_511, value_512, True)
                                    local_t2p_l2212_cbd54913f3_513 = value_513
                                    value_515 = local_t2p_l2212_cbd54913f3_513
                                    value_516 = local_t2p_l2210_b4a30a906c_504
                                    value_517 = local_t2p_l2211_88f19e068a_509
                                    value_518 = local_t2p_l2209_153e489c1a_502
                                    value_519 = value_518
                                    value_520 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_519,))
                                    value_521 = _Cell(value_520)
                                    value_522 = _Vector([value_521], 1)
                                    local_t2p_l2213_3f617efb4d_522 = _Cell(value_522)
                                    value_524 = local_t2p_l2213_3f617efb4d_522
                                    value_525 = value_524
                                    value_526 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_515, value_516, value_517, value_525, True)
                                    value_527 = value_526
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_528 = local_t2p_l2207_7e6b794f58_488
                                    value_529 = local_t2p_l2208_2e513eded3_491
                                    value_530 = value_529 + 1.0
                                    value_531 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_528, value_530, True)
                                    local_t2p_l2208_2e513eded3_491 = value_531
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_495()
                    except _Thrown as value_494:
                        if value_494.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l2214_f5d40c78d1_531 = _Cell(value_494.value)
                            value_533 = None
                            try:
                                try:
                                    def value_535():
                                        nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6, local_t2p_l2208_2e513eded3_491
                                        value_536 = local_t2p_l2207_7e6b794f58_488
                                        value_537 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_536, True)
                                    value_535()
                                except _Thrown as value_534:
                                    if value_534.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l2215_cc92003ec6_537 = _Cell(value_534.value)
                                    else:
                                        raise
                            except BaseException as value_534:
                                value_533 = value_534
                            if not isinstance(value_533, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_533):
                                        pass
                                except BaseException as value_534:
                                    value_533 = value_534
                            if value_533 is not None:
                                raise value_533
                            value_539 = local_t2p_l2214_f5d40c78d1_531._value if not local_t2p_l2214_f5d40c78d1_531._state else local_t2p_l2214_f5d40c78d1_531.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_539, True)
                        else:
                            raise
                except BaseException as value_494:
                    value_493 = value_494
                if not isinstance(value_493, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_493):
                            def value_540():
                                nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6, local_t2p_l2208_2e513eded3_491
                                value_541 = local_t2p_l2207_7e6b794f58_488
                                value_542 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_541, True)
                            value_540()
                    except BaseException as value_494:
                        value_493 = value_494
                if value_493 is not None:
                    raise value_493
                value_543 = local_t2p_l2139_af7692fc3a_1
                local_t2p_l2216_a79b808d12_543 = value_543
                value_545 = local_t2p_l2216_a79b808d12_543
                value_546 = "_refresh"
                value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_546,))
                value_548 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_545, value_547, True)
                local_t2p_l2217_917c6f84b1_548 = value_548
                value_550 = local_t2p_l2216_a79b808d12_543
                value_551 = local_t2p_l2217_917c6f84b1_548
                value_552 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_550, value_551, True)
                local_t2p_l2218_286f39190c_552 = value_552
                value_554 = local_t2p_l2218_286f39190c_552
                value_555 = local_t2p_l2216_a79b808d12_543
                value_556 = local_t2p_l2217_917c6f84b1_548
                value_557 = _Vector([], 0)
                local_t2p_l2219_71a3c29293_557 = _Cell(value_557)
                value_559 = local_t2p_l2219_71a3c29293_557
                value_560 = value_559
                value_561 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_554, value_555, value_556, value_560, True)
                value_562 = value_561
            else:
                pass
        else:
            value_563 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2220_a1cb645d3d_563 = value_563
            value_565 = "id"
            value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_565,))
            local_t2p_l2221_8df52da5c4_566 = value_566
            value_568 = 0.0
            value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_568,))
            local_t2p_l2222_483c1c1ad0_569 = value_569
            value_571 = local_t2p_l2220_a1cb645d3d_563
            value_572 = local_t2p_l2221_8df52da5c4_566
            value_573 = local_t2p_l2222_483c1c1ad0_569
            value_574 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_571, value_572, value_573, True, True)
            value_575 = local_t2p_l2222_483c1c1ad0_569
            value_576 = value_575
            value_577 = value_576
            value_578 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2223_9cfcc964e7_578 = value_578
            value_580 = "ctx"
            value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_580,))
            local_t2p_l2224_9f4ab76236_581 = value_581
            value_583 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2225_53e40170c7_583 = value_583
            value_585 = "context"
            value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_585,))
            local_t2p_l2226_f180f521b0_586 = value_586
            def value_588():
                nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6
                value_589 = local_t2p_l2140_a332380b36_2
                local_t2p_l2227_2bd3d90331_589 = value_589
                value_591 = local_t2p_l2225_53e40170c7_583
                value_592 = local_t2p_l2226_f180f521b0_586
                value_593 = local_t2p_l2227_2bd3d90331_589
                value_594 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_591, value_592, value_593, True, True)
                value_595 = local_t2p_l2227_2bd3d90331_589
                value_596 = value_595
                return value_596
            value_597 = value_588()
            value_598 = value_597
            local_t2p_l2228_f8682416b5_598 = value_598
            value_600 = local_t2p_l2223_9cfcc964e7_578
            value_601 = local_t2p_l2224_9f4ab76236_581
            value_602 = local_t2p_l2228_f8682416b5_598
            value_603 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_600, value_601, value_602, True, True)
            value_604 = local_t2p_l2228_f8682416b5_598
            value_605 = value_604
            value_606 = value_605
            value_607 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2229_0b4e5c2943_607 = value_607
            value_609 = "state"
            value_610 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_609,))
            local_t2p_l2230_93866a0b9b_610 = value_610
            value_612 = 2.0
            value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_612,))
            local_t2p_l2231_9b2a490b24_613 = value_613
            value_615 = local_t2p_l2229_0b4e5c2943_607
            value_616 = local_t2p_l2230_93866a0b9b_610
            value_617 = local_t2p_l2231_9b2a490b24_613
            value_618 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_615, value_616, value_617, True, True)
            value_619 = local_t2p_l2231_9b2a490b24_613
            value_620 = value_619
            value_621 = value_620
            value_622 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2232_404e9e3f0f_622 = value_622
            value_624 = "committed"
            value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_624,))
            local_t2p_l2233_2bdeed0a57_625 = value_625
            value_627 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l2234_5f94661316_627 = value_627
            value_629 = local_t2p_l2234_5f94661316_627
            value_630 = "create"
            value_631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_630,))
            value_632 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_629, value_631, True)
            local_t2p_l2235_c0d4f60c97_632 = value_632
            value_634 = local_t2p_l2234_5f94661316_627
            value_635 = local_t2p_l2235_c0d4f60c97_632
            value_636 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_634, value_635, True)
            local_t2p_l2236_4678a28fb0_636 = value_636
            value_638 = local_t2p_l2236_4678a28fb0_636
            value_639 = local_t2p_l2234_5f94661316_627
            value_640 = local_t2p_l2235_c0d4f60c97_632
            def value_641():
                nonlocal local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6
                value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_643 = _Cell(value_642)
                value_644 = _Vector([value_643], 1)
                local_t2p_l2237_6750f387a5_644 = _Cell(value_644)
                value_646 = local_t2p_l2237_6750f387a5_644
                value_647 = value_646
                return value_647
            value_648 = value_641()
            value_649 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_638, value_639, value_640, value_648, True)
            value_650 = value_649
            local_t2p_l2238_9b79c57cb6_650 = value_650
            value_652 = local_t2p_l2232_404e9e3f0f_622
            value_653 = local_t2p_l2233_2bdeed0a57_625
            value_654 = local_t2p_l2238_9b79c57cb6_650
            value_655 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_652, value_653, value_654, True, True)
            value_656 = local_t2p_l2238_9b79c57cb6_650
            value_657 = value_656
            value_658 = value_657
            value_659 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2239_37526dad64_659 = value_659
            value_661 = "_runner"
            value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_661,))
            local_t2p_l2240_ef94eb23d6_662 = value_662
            value_664 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l2241_fc2f39dc5b_664 = value_664
            value_666 = local_t2p_l2241_fc2f39dc5b_664
            value_667 = "0"
            value_668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_667,))
            value_669 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_666, "epoch", value_668, True)
            value_670 = local_t2p_l2241_fc2f39dc5b_664
            value_671 = local_t2p_l2144_a848b50348_6
            value_672 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_670, "getOuterStack", value_671, True)
            value_673 = local_t2p_l2241_fc2f39dc5b_664
            value_674 = local_t2p_l2138_70ba8f31e4_0
            value_675 = _Cell(value_674)
            def value_676(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_677 = capture0._value if not capture0._state else capture0.get()
                    value_678 = _Cell(value_677)
                    return value_676(value_678)
                return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4), (state, capture0,))
            value_679 = value_676(value_675)
            value_680 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "execute", 0.0, "", False, True, value_679, True)
            value_681 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_673, "execute", value_680, True)
            value_682 = local_t2p_l2241_fc2f39dc5b_664
            value_683 = local_t2p_l2156_3417de69d5_135
            value_684 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_683, True)
            value_685 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_682, "collect", value_684, True)
            value_686 = local_t2p_l2241_fc2f39dc5b_664
            value_687 = value_686
            local_t2p_l2242_5801068fa5_687 = value_687
            value_689 = local_t2p_l2239_37526dad64_659
            value_690 = local_t2p_l2240_ef94eb23d6_662
            value_691 = local_t2p_l2242_5801068fa5_687
            value_692 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_689, value_690, value_691, True, True)
            value_693 = local_t2p_l2242_5801068fa5_687
            value_694 = value_693
            value_695 = value_694
            value_696 = local_t2p_l2139_af7692fc3a_1
            local_t2p_l2243_4c84cda429_696 = value_696
            value_698 = "dispose"
            value_699 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_698,))
            local_t2p_l2244_fba5a58686_699 = value_699
            value_701 = local_t2p_l2138_70ba8f31e4_0
            value_702 = _Cell(value_701)
            value_703 = local_t2p_l2139_af7692fc3a_1
            value_704 = _Cell(value_703)
            def value_705(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1234_a83f492f66(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_706 = capture0._value if not capture0._state else capture0.get()
                    value_707 = _Cell(value_706)
                    value_708 = capture1._value if not capture1._state else capture1.get()
                    value_709 = _storage._copy_e18b50ad06c684(value_708, True)
                    value_710 = _Cell(value_709)
                    return value_705(value_707, value_710)
                return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1234_a83f492f66, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1234_a83f492f66), (state, capture0, capture1,))
            value_711 = value_705(value_702, value_704)
            value_712 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_711, True)
            local_t2p_l2245_ae922251fc_712 = value_712
            value_714 = local_t2p_l2243_4c84cda429_696
            value_715 = local_t2p_l2244_fba5a58686_699
            value_716 = local_t2p_l2245_ae922251fc_712
            value_717 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_714, value_715, value_716, True, True)
            value_718 = local_t2p_l2245_ae922251fc_712
            value_719 = value_718
            value_720 = value_719
        value_721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_721)
        return None
    except _Return as returned:
        return returned.value
