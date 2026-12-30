# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b = False
def fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b"
    if not _by_value:
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        local_t2p_l37_91a9f6584d_4 = local_t2p_l37_91a9f6584d_4._value if not local_t2p_l37_91a9f6584d_4._state else local_t2p_l37_91a9f6584d_4.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l38_1ba6fabe56_6 = value_6
        value_8 = local_t2p_l38_1ba6fabe56_6
        value_9 = "ownKeys"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l39_f5e4bdac94_11 = value_11
        value_13 = local_t2p_l38_1ba6fabe56_6
        value_14 = local_t2p_l39_f5e4bdac94_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l40_8779ef86a9_15 = value_15
        value_17 = local_t2p_l40_8779ef86a9_15
        value_18 = local_t2p_l38_1ba6fabe56_6
        value_19 = local_t2p_l39_f5e4bdac94_11
        value_20 = local_t2p_l36_817f2a98e4_3
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l41_2e65edf862_22 = _Cell(value_22)
        value_24 = local_t2p_l41_2e65edf862_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_27, True)
        local_t2p_l42_cf6373f4d7_28 = value_28
        value_30 = local_t2p_l42_cf6373f4d7_28
        value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_30, 0.0, True)
        local_t2p_l43_afdf41e8b9_31 = value_31
        value_33 = None
        try:
            try:
                while True:
                    value_35 = local_t2p_l43_afdf41e8b9_31
                    value_36 = value_35 >= 0.0
                    value_37 = value_36
                    if not value_37:
                        break
                    try:
                        def value_38():
                            nonlocal local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, local_t2p_l43_afdf41e8b9_31
                            value_39 = local_t2p_l42_cf6373f4d7_28
                            value_40 = local_t2p_l43_afdf41e8b9_31
                            value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_39, value_40, True)
                            local_t2p_l44_98e87f3811_41 = value_41
                            value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l45_43479e4ff3_43 = value_43
                            value_45 = local_t2p_l45_43479e4ff3_43
                            value_46 = "deleteProperty"
                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                            value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
                            local_t2p_l46_1d7e83e9bb_48 = value_48
                            value_50 = local_t2p_l45_43479e4ff3_43
                            value_51 = local_t2p_l46_1d7e83e9bb_48
                            value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
                            local_t2p_l47_e24738c294_52 = value_52
                            value_54 = local_t2p_l47_e24738c294_52
                            value_55 = local_t2p_l45_43479e4ff3_43
                            value_56 = local_t2p_l46_1d7e83e9bb_48
                            value_57 = local_t2p_l36_817f2a98e4_3
                            value_58 = _Cell(value_57)
                            value_59 = local_t2p_l44_98e87f3811_41
                            value_60 = _Cell(value_59)
                            value_61 = _Vector([value_58, value_60], 2)
                            local_t2p_l48_6e13c3f6c3_61 = _Cell(value_61)
                            value_63 = local_t2p_l48_6e13c3f6c3_61
                            value_64 = value_63
                            value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_64, True)
                            value_66 = value_65
                        value_38()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_67():
                            nonlocal local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, local_t2p_l43_afdf41e8b9_31
                            value_68 = local_t2p_l42_cf6373f4d7_28
                            value_69 = local_t2p_l43_afdf41e8b9_31
                            value_70 = value_69 + 1.0
                            value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_68, value_70, True)
                            local_t2p_l43_afdf41e8b9_31 = value_71
                        value_67()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_34:
                if value_34.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l49_dfa465f779_71 = _Cell(value_34.value)
                    value_73 = None
                    try:
                        try:
                            def value_75():
                                nonlocal local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, local_t2p_l43_afdf41e8b9_31
                                value_76 = local_t2p_l42_cf6373f4d7_28
                                value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_76, True)
                            value_75()
                        except _Thrown as value_74:
                            if value_74.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l50_a93244f920_77 = _Cell(value_74.value)
                            else:
                                raise
                    except BaseException as value_74:
                        value_73 = value_74
                    if not isinstance(value_73, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_73):
                                pass
                        except BaseException as value_74:
                            value_73 = value_74
                    if value_73 is not None:
                        raise value_73
                    value_79 = local_t2p_l49_dfa465f779_71._value if not local_t2p_l49_dfa465f779_71._state else local_t2p_l49_dfa465f779_71.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_79, True)
                else:
                    raise
        except BaseException as value_34:
            value_33 = value_34
        if not isinstance(value_33, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_33):
                    value_80 = local_t2p_l42_cf6373f4d7_28
                    value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_80, True)
            except BaseException as value_34:
                value_33 = value_34
        if value_33 is not None:
            raise value_33
        value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l51_495981ac44_82 = value_82
        value_84 = local_t2p_l51_495981ac44_82
        value_85 = "ownKeys"
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_84, value_86, True)
        local_t2p_l52_4223434bf1_87 = value_87
        value_89 = local_t2p_l51_495981ac44_82
        value_90 = local_t2p_l52_4223434bf1_87
        value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_89, value_90, True)
        local_t2p_l53_5fc9cb59f5_91 = value_91
        value_93 = local_t2p_l53_5fc9cb59f5_91
        value_94 = local_t2p_l51_495981ac44_82
        value_95 = local_t2p_l52_4223434bf1_87
        value_96 = local_t2p_l37_91a9f6584d_4
        local_t2p_l54_0591951947_96 = value_96
        value_98 = local_t2p_l54_0591951947_96
        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_98, True)
        if value_99:
            value_101 = local_t2p_l54_0591951947_96
            value_100 = value_101
        else:
            def value_102():
                nonlocal local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4
                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l55_88de113ff7_103 = value_103
                value_105 = local_t2p_l55_88de113ff7_103
                value_106 = value_105
                return value_106
            value_107 = value_102()
            value_100 = value_107
        value_108 = value_100
        value_109 = _Cell(value_108)
        value_110 = _Vector([value_109], 1)
        local_t2p_l56_3eec12e389_110 = _Cell(value_110)
        value_112 = local_t2p_l56_3eec12e389_110
        value_113 = value_112
        value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_93, value_94, value_95, value_113, True)
        value_115 = value_114
        value_116 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_115, True)
        local_t2p_l57_b6d032597d_116 = value_116
        value_118 = local_t2p_l57_b6d032597d_116
        value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_118, 0.0, True)
        local_t2p_l58_6c79e4146d_119 = value_119
        value_121 = None
        try:
            try:
                while True:
                    value_123 = local_t2p_l58_6c79e4146d_119
                    value_124 = value_123 >= 0.0
                    value_125 = value_124
                    if not value_125:
                        break
                    try:
                        def value_126():
                            nonlocal local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, local_t2p_l58_6c79e4146d_119
                            value_127 = local_t2p_l57_b6d032597d_116
                            value_128 = local_t2p_l58_6c79e4146d_119
                            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_127, value_128, True)
                            local_t2p_l59_1390630493_129 = value_129
                            value_131 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l60_9f8a8b22eb_131 = value_131
                            value_133 = local_t2p_l60_9f8a8b22eb_131
                            value_134 = "defineProperty"
                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                            value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_133, value_135, True)
                            local_t2p_l61_2f58a2b6a6_136 = value_136
                            value_138 = local_t2p_l60_9f8a8b22eb_131
                            value_139 = local_t2p_l61_2f58a2b6a6_136
                            value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_138, value_139, True)
                            local_t2p_l62_b3013a9588_140 = value_140
                            value_142 = local_t2p_l62_b3013a9588_140
                            value_143 = local_t2p_l60_9f8a8b22eb_131
                            value_144 = local_t2p_l61_2f58a2b6a6_136
                            value_145 = local_t2p_l36_817f2a98e4_3
                            value_146 = _Cell(value_145)
                            value_147 = local_t2p_l59_1390630493_129
                            value_148 = _Cell(value_147)
                            value_149 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l63_db453540ac_149 = value_149
                            value_151 = local_t2p_l63_db453540ac_149
                            value_152 = "getOwnPropertyDescriptor"
                            value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                            value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_151, value_153, True)
                            local_t2p_l64_adcd6ff785_154 = value_154
                            value_156 = local_t2p_l63_db453540ac_149
                            value_157 = local_t2p_l64_adcd6ff785_154
                            value_158 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_156, value_157, True)
                            local_t2p_l65_f9c133897b_158 = value_158
                            value_160 = local_t2p_l65_f9c133897b_158
                            value_161 = local_t2p_l63_db453540ac_149
                            value_162 = local_t2p_l64_adcd6ff785_154
                            value_163 = local_t2p_l37_91a9f6584d_4
                            value_164 = _Cell(value_163)
                            value_165 = local_t2p_l59_1390630493_129
                            value_166 = _Cell(value_165)
                            value_167 = _Vector([value_164, value_166], 2)
                            local_t2p_l66_5e235f308e_167 = _Cell(value_167)
                            value_169 = local_t2p_l66_5e235f308e_167
                            value_170 = value_169
                            value_171 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_160, value_161, value_162, value_170, True)
                            value_172 = value_171
                            value_173 = _Cell(value_172)
                            value_174 = _Vector([value_146, value_148, value_173], 3)
                            local_t2p_l67_c324e1f797_174 = _Cell(value_174)
                            value_176 = local_t2p_l67_c324e1f797_174
                            value_177 = value_176
                            value_178 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_142, value_143, value_144, value_177, True)
                            value_179 = value_178
                        value_126()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_180():
                            nonlocal local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, local_t2p_l58_6c79e4146d_119
                            value_181 = local_t2p_l57_b6d032597d_116
                            value_182 = local_t2p_l58_6c79e4146d_119
                            value_183 = value_182 + 1.0
                            value_184 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_181, value_183, True)
                            local_t2p_l58_6c79e4146d_119 = value_184
                        value_180()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_122:
                if value_122.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l68_7c1e8a52bd_184 = _Cell(value_122.value)
                    value_186 = None
                    try:
                        try:
                            def value_188():
                                nonlocal local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, local_t2p_l58_6c79e4146d_119
                                value_189 = local_t2p_l57_b6d032597d_116
                                value_190 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_189, True)
                            value_188()
                        except _Thrown as value_187:
                            if value_187.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l69_b7c6e616fa_190 = _Cell(value_187.value)
                            else:
                                raise
                    except BaseException as value_187:
                        value_186 = value_187
                    if not isinstance(value_186, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_186):
                                pass
                        except BaseException as value_187:
                            value_186 = value_187
                    if value_186 is not None:
                        raise value_186
                    value_192 = local_t2p_l68_7c1e8a52bd_184._value if not local_t2p_l68_7c1e8a52bd_184._state else local_t2p_l68_7c1e8a52bd_184.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_192, True)
                else:
                    raise
        except BaseException as value_122:
            value_121 = value_122
        if not isinstance(value_121, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_121):
                    value_193 = local_t2p_l57_b6d032597d_116
                    value_194 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_193, True)
            except BaseException as value_122:
                value_121 = value_122
        if value_121 is not None:
            raise value_121
        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_195)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a = True
    try:
        value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l109_9cb708f1bd_3 = _Cell(value_3)
        value_5 = local_t2p_l109_9cb708f1bd_3
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74, unit_5f1acd6a945c, unit_dde71f1f5d0a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74 = True
    try:
        def value_1():
            def invoke():
                return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697(state)
            def clone():
                return value_1()
            return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Context", "@deepseek-ai/cordis", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697(state)
            def clone():
                return value_5()
            return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__0b089b7697), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "normalizeServiceName", "@deepseek-ai/cordis", value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_8], 2)
        local_t2p_l111_90fcc95819_9 = _Cell(value_9)
        value_11 = local_t2p_l111_90fcc95819_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a"
    if not _by_value:
        local_t2p_l125_dfc203f750_0 = local_t2p_l125_dfc203f750_0._value if not local_t2p_l125_dfc203f750_0._state else local_t2p_l125_dfc203f750_0.get()
        local_t2p_l126_a538c967b7_1 = local_t2p_l126_a538c967b7_1._value if not local_t2p_l126_a538c967b7_1._state else local_t2p_l126_a538c967b7_1.get()
        local_t2p_l127_ca7e0756c7_2 = local_t2p_l127_ca7e0756c7_2._value if not local_t2p_l127_ca7e0756c7_2._state else local_t2p_l127_ca7e0756c7_2.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a, unit_51fda80c043a, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a = True
    try:
        value_4 = local_t2p_l125_dfc203f750_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l126_a538c967b7_1
        value_7 = local_t2p_l127_ca7e0756c7_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l127_ca7e0756c7_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__62ac42ec4e(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, local_t2p_l284_dfa7d30a39_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e"
    if not _by_value:
        local_t2p_l281_864fd093f5_0 = local_t2p_l281_864fd093f5_0._value if not local_t2p_l281_864fd093f5_0._state else local_t2p_l281_864fd093f5_0.get()
        local_t2p_l282_eccd916f33_1 = local_t2p_l282_eccd916f33_1._value if not local_t2p_l282_eccd916f33_1._state else local_t2p_l282_eccd916f33_1.get()
        local_t2p_l283_a60f7df81f_2 = local_t2p_l283_a60f7df81f_2._value if not local_t2p_l283_a60f7df81f_2._state else local_t2p_l283_a60f7df81f_2.get()
        local_t2p_l284_dfa7d30a39_3 = local_t2p_l284_dfa7d30a39_3._value if not local_t2p_l284_dfa7d30a39_3._state else local_t2p_l284_dfa7d30a39_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e, unit_a28d0c353178, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d6cfe3bf0e = True
    try:
        value_5 = local_t2p_l284_dfa7d30a39_3
        value_6 = local_t2p_l281_864fd093f5_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l282_eccd916f33_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l283_a60f7df81f_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__23874c11e4), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27(state, local_t2p_l462_8dbc4a143e_0, local_t2p_l463_04970c883d_1, local_t2p_l464_06b95a23fa_2, local_t2p_l465_674f3ec0aa_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27"
    if not _by_value:
        local_t2p_l462_8dbc4a143e_0 = local_t2p_l462_8dbc4a143e_0._value if not local_t2p_l462_8dbc4a143e_0._state else local_t2p_l462_8dbc4a143e_0.get()
        local_t2p_l463_04970c883d_1 = local_t2p_l463_04970c883d_1._value if not local_t2p_l463_04970c883d_1._state else local_t2p_l463_04970c883d_1.get()
        local_t2p_l464_06b95a23fa_2 = local_t2p_l464_06b95a23fa_2._value if not local_t2p_l464_06b95a23fa_2._state else local_t2p_l464_06b95a23fa_2.get()
        local_t2p_l465_674f3ec0aa_3 = local_t2p_l465_674f3ec0aa_3._value if not local_t2p_l465_674f3ec0aa_3._state else local_t2p_l465_674f3ec0aa_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27 = True
    try:
        value_5 = local_t2p_l465_674f3ec0aa_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l466_b2a921a891_6 = value_6
        value_8 = local_t2p_l466_b2a921a891_6
        value_9 = "values"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l467_77efe3b9a4_11 = value_11
        value_13 = local_t2p_l466_b2a921a891_6
        value_14 = local_t2p_l467_77efe3b9a4_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l468_2160f67ed6_15 = value_15
        value_17 = local_t2p_l468_2160f67ed6_15
        value_18 = local_t2p_l466_b2a921a891_6
        value_19 = local_t2p_l467_77efe3b9a4_11
        value_20 = local_t2p_l465_674f3ec0aa_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "diff_3242", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l469_aa49a37ac2_23 = _Cell(value_23)
        value_25 = local_t2p_l469_aa49a37ac2_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_28, True)
        value_30 = local_t2p_l465_674f3ec0aa_3
        value_31 = local_t2p_l462_8dbc4a143e_0
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l463_04970c883d_1
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l464_06b95a23fa_2
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _Cell(value_43)
                return value_37(value_40, value_42, value_44)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__be27c10de6), (state, capture0, capture1, capture2,))
        value_45 = value_37(value_32, value_34, value_36)
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_45, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda(state, local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1, local_t2p_l549_ee579b0f4e_2, local_t2p_l550_f2642d36b1_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda"
    if not _by_value:
        local_t2p_l547_9596fa1b52_0 = local_t2p_l547_9596fa1b52_0._value if not local_t2p_l547_9596fa1b52_0._state else local_t2p_l547_9596fa1b52_0.get()
        local_t2p_l548_ea772ff224_1 = local_t2p_l548_ea772ff224_1._value if not local_t2p_l548_ea772ff224_1._state else local_t2p_l548_ea772ff224_1.get()
        local_t2p_l549_ee579b0f4e_2 = local_t2p_l549_ee579b0f4e_2._value if not local_t2p_l549_ee579b0f4e_2._state else local_t2p_l549_ee579b0f4e_2.get()
        local_t2p_l550_f2642d36b1_3 = local_t2p_l550_f2642d36b1_3._value if not local_t2p_l550_f2642d36b1_3._state else local_t2p_l550_f2642d36b1_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda, unit_a28d0c353178, unit_acda9812ac6f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7df258ffda = True
    try:
        value_5 = local_t2p_l550_f2642d36b1_3
        value_6 = local_t2p_l547_9596fa1b52_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l548_ea772ff224_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l549_ee579b0f4e_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5(state, local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5"
    if not _by_value:
        local_t2p_l650_18d74559bc_0 = local_t2p_l650_18d74559bc_0._value if not local_t2p_l650_18d74559bc_0._state else local_t2p_l650_18d74559bc_0.get()
        local_t2p_l651_34cfb1359f_1 = local_t2p_l651_34cfb1359f_1._value if not local_t2p_l651_34cfb1359f_1._state else local_t2p_l651_34cfb1359f_1.get()
        local_t2p_l652_5894f26a25_2 = local_t2p_l652_5894f26a25_2._value if not local_t2p_l652_5894f26a25_2._state else local_t2p_l652_5894f26a25_2.get()
        local_t2p_l653_07b27e793e_3 = local_t2p_l653_07b27e793e_3._value if not local_t2p_l653_07b27e793e_3._state else local_t2p_l653_07b27e793e_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0e208b0ca5 = True
    try:
        value_5 = local_t2p_l653_07b27e793e_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "delim_3468", "delim", False, True)
        value_7 = local_t2p_l653_07b27e793e_3
        value_8 = local_t2p_l650_18d74559bc_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l651_34cfb1359f_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l652_5894f26a25_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7f36caf5f8), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8(state, local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8"
    if not _by_value:
        local_t2p_l666_e16dd55cc3_0 = local_t2p_l666_e16dd55cc3_0._value if not local_t2p_l666_e16dd55cc3_0._state else local_t2p_l666_e16dd55cc3_0.get()
        local_t2p_l667_78a377b956_1 = local_t2p_l667_78a377b956_1._value if not local_t2p_l667_78a377b956_1._state else local_t2p_l667_78a377b956_1.get()
        local_t2p_l668_105b601752_2 = local_t2p_l668_105b601752_2._value if not local_t2p_l668_105b601752_2._state else local_t2p_l668_105b601752_2.get()
        local_t2p_l669_b5eb9cb06d_3 = local_t2p_l669_b5eb9cb06d_3._value if not local_t2p_l669_b5eb9cb06d_3._state else local_t2p_l669_b5eb9cb06d_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8, unit_1ff4e8910549, unit_978244ecfe9e, unit_a28d0c353178, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8 = True
    try:
        value_5 = local_t2p_l669_b5eb9cb06d_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:3359:4055:forIn", True)
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l669_b5eb9cb06d_3
            value_9 = local_t2p_l666_e16dd55cc3_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l667_78a377b956_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l668_105b601752_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__1c21745b02), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l669_b5eb9cb06d_3
            value_26 = local_t2p_l666_e16dd55cc3_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l667_78a377b956_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l668_105b601752_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__006c98aeee), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a(state, local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, local_t2p_l694_4663863b8a_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a"
    if not _by_value:
        local_t2p_l691_23161ab220_0 = local_t2p_l691_23161ab220_0._value if not local_t2p_l691_23161ab220_0._state else local_t2p_l691_23161ab220_0.get()
        local_t2p_l692_134db50d7d_1 = local_t2p_l692_134db50d7d_1._value if not local_t2p_l692_134db50d7d_1._state else local_t2p_l692_134db50d7d_1.get()
        local_t2p_l693_291882e2f9_2 = local_t2p_l693_291882e2f9_2._value if not local_t2p_l693_291882e2f9_2._state else local_t2p_l693_291882e2f9_2.get()
        local_t2p_l694_4663863b8a_3 = local_t2p_l694_4663863b8a_3._value if not local_t2p_l694_4663863b8a_3._state else local_t2p_l694_4663863b8a_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a, unit_a28d0c353178, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7998a1797a = True
    try:
        value_5 = local_t2p_l694_4663863b8a_3
        value_6 = local_t2p_l694_4663863b8a_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "diff_3242", value_7, True)
        value_9 = local_t2p_l694_4663863b8a_3
        value_10 = local_t2p_l691_23161ab220_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l692_134db50d7d_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l693_291882e2f9_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__d87ae54794), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6(state, local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l787_046bc2e8f1_2, local_t2p_l788_cc7389185a_3, local_t2p_l789_b9b5eeef75_4, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6"
    if not _by_value:
        local_t2p_l785_e1d90031cb_0 = local_t2p_l785_e1d90031cb_0._value if not local_t2p_l785_e1d90031cb_0._state else local_t2p_l785_e1d90031cb_0.get()
        local_t2p_l786_6ad99cade3_1 = local_t2p_l786_6ad99cade3_1._value if not local_t2p_l786_6ad99cade3_1._state else local_t2p_l786_6ad99cade3_1.get()
        local_t2p_l790_c854a6275b_5 = local_t2p_l790_c854a6275b_5._value if not local_t2p_l790_c854a6275b_5._state else local_t2p_l790_c854a6275b_5.get()
        local_t2p_l791_77a3dcc44d_6 = local_t2p_l791_77a3dcc44d_6._value if not local_t2p_l791_77a3dcc44d_6._state else local_t2p_l791_77a3dcc44d_6.get()
        local_t2p_l792_e80decd9ae_7 = local_t2p_l792_e80decd9ae_7._value if not local_t2p_l792_e80decd9ae_7._state else local_t2p_l792_e80decd9ae_7.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b9779561961f, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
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
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "activeIsolate", False, True)
        local_t2p_l793_344a959441_9 = value_9
        value_11 = local_t2p_l793_344a959441_9
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
        value_13 = value_12()
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:343", "normalizeRecord", 1.0, "", True, True, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l790_c854a6275b_5
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "options", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "isolate", True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l794_27b0d47a26_20 = _Cell(value_20)
        value_22 = local_t2p_l794_27b0d47a26_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_23, "normalizeRecord", True, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_24, True)
        value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l795_04ea3e215e_26 = value_26
        value_28 = local_t2p_l795_04ea3e215e_26
        value_29 = "entries"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l796_5bc983b448_31 = value_31
        value_33 = local_t2p_l795_04ea3e215e_26
        value_34 = local_t2p_l796_5bc983b448_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l797_4bfa0013d6_35 = value_35
        value_37 = local_t2p_l797_4bfa0013d6_35
        value_38 = local_t2p_l795_04ea3e215e_26
        value_39 = local_t2p_l796_5bc983b448_31
        def value_40():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_40()
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
        value_41 = value_40()
        value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:343", "normalizeRecord", 1.0, "", True, True, value_41, True)
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_44():
            nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7
            value_45 = local_t2p_l791_77a3dcc44d_6
            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "isolate", True)
            value_47 = _Cell(value_46)
            value_48 = _Vector([value_47], 1)
            local_t2p_l798_4cfe301086_48 = _Cell(value_48)
            value_50 = local_t2p_l798_4cfe301086_48
            value_51 = value_50
            return value_51
        value_52 = value_44()
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_42, value_43, value_52, "normalizeRecord", True, True)
        local_t2p_l799_63244c57b8_53 = value_53
        value_55 = local_t2p_l799_63244c57b8_53
        value_56 = value_55.tag
        value_57 = value_56 == 0
        value_58 = value_57
        if not value_57:
            value_59 = local_t2p_l799_63244c57b8_53
            value_60 = value_59.tag
            value_61 = value_60 == 1
            value_58 = value_61
        if value_58:
            def value_63():
                nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7
                value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l800_01416cdfca_64 = value_64
                value_66 = local_t2p_l800_01416cdfca_64
                value_67 = value_66
                return value_67
            value_68 = value_63()
            value_62 = value_68
        else:
            value_69 = local_t2p_l799_63244c57b8_53
            value_62 = value_69
        value_70 = value_62
        value_71 = _Cell(value_70)
        value_72 = _Vector([value_71], 1)
        local_t2p_l801_04995216b3_72 = _Cell(value_72)
        value_74 = local_t2p_l801_04995216b3_72
        value_75 = value_74
        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_75, True)
        value_77 = value_76
        value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_77, True)
        local_t2p_l802_ff0ab0d4d6_78 = value_78
        value_80 = local_t2p_l802_ff0ab0d4d6_78
        value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_80, 0.0, True)
        local_t2p_l803_d977491218_81 = value_81
        value_83 = None
        try:
            try:
                while True:
                    value_85 = local_t2p_l803_d977491218_81
                    value_86 = value_85 >= 0.0
                    value_87 = value_86
                    if not value_87:
                        break
                    try:
                        def value_88():
                            nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, local_t2p_l803_d977491218_81
                            value_89 = local_t2p_l802_ff0ab0d4d6_78
                            value_90 = local_t2p_l803_d977491218_81
                            value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_89, value_90, True)
                            value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_91, True)
                            local_t2p_l804_35ac0914a3_92 = value_92
                            local_t2p_l805_7b21692dbc_93 = _Cell(None, False)
                            value_95 = None
                            try:
                                try:
                                    value_97 = local_t2p_l804_35ac0914a3_92
                                    value_98 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_97, 0.0, True)
                                    value_99 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_98, True)
                                    local_t2p_l805_7b21692dbc_93._value = value_99
                                    local_t2p_l805_7b21692dbc_93._state = 0
                                except _Thrown as value_96:
                                    if value_96.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l806_16615175a1_99 = _Cell(value_96.value)
                                        value_101 = None
                                        try:
                                            try:
                                                def value_103():
                                                    nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, local_t2p_l803_d977491218_81
                                                    value_104 = None
                                                    try:
                                                        try:
                                                            value_106 = local_t2p_l804_35ac0914a3_92
                                                            value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_106, True)
                                                        except _Thrown as value_105:
                                                            if value_105.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l807_11a7516021_107 = _Cell(value_105.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_105:
                                                        value_104 = value_105
                                                    if not isinstance(value_104, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_104):
                                                                pass
                                                        except BaseException as value_105:
                                                            value_104 = value_105
                                                    if value_104 is not None:
                                                        raise value_104
                                                value_103()
                                            except _Thrown as value_102:
                                                if value_102.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l808_fcfd6368a8_108 = _Cell(value_102.value)
                                                else:
                                                    raise
                                        except BaseException as value_102:
                                            value_101 = value_102
                                        if not isinstance(value_101, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_101):
                                                    pass
                                            except BaseException as value_102:
                                                value_101 = value_102
                                        if value_101 is not None:
                                            raise value_101
                                        value_110 = local_t2p_l806_16615175a1_99._value if not local_t2p_l806_16615175a1_99._state else local_t2p_l806_16615175a1_99.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_110, True)
                                    else:
                                        raise
                            except BaseException as value_96:
                                value_95 = value_96
                            if not isinstance(value_95, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_95):
                                        pass
                                except BaseException as value_96:
                                    value_95 = value_96
                            if value_95 is not None:
                                raise value_95
                            value_111 = local_t2p_l805_7b21692dbc_93._value if not local_t2p_l805_7b21692dbc_93._state else local_t2p_l805_7b21692dbc_93.get()
                            value_112 = value_111
                            local_t2p_l809_89e6ac0d34_112 = value_112
                            local_t2p_l810_81e3dd0f30_113 = _Cell(None, False)
                            value_115 = None
                            try:
                                try:
                                    value_117 = local_t2p_l804_35ac0914a3_92
                                    value_118 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_117, 1.0, True)
                                    local_t2p_l810_81e3dd0f30_113._value = value_118
                                    local_t2p_l810_81e3dd0f30_113._state = 0
                                except _Thrown as value_116:
                                    if value_116.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l811_dbc73851c1_118 = _Cell(value_116.value)
                                        value_120 = None
                                        try:
                                            try:
                                                def value_122():
                                                    nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, local_t2p_l803_d977491218_81, local_t2p_l809_89e6ac0d34_112
                                                    value_123 = None
                                                    try:
                                                        try:
                                                            value_125 = local_t2p_l804_35ac0914a3_92
                                                            value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_125, True)
                                                        except _Thrown as value_124:
                                                            if value_124.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l812_8be75d12a9_126 = _Cell(value_124.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_124:
                                                        value_123 = value_124
                                                    if not isinstance(value_123, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_123):
                                                                pass
                                                        except BaseException as value_124:
                                                            value_123 = value_124
                                                    if value_123 is not None:
                                                        raise value_123
                                                value_122()
                                            except _Thrown as value_121:
                                                if value_121.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l813_c80be2be52_127 = _Cell(value_121.value)
                                                else:
                                                    raise
                                        except BaseException as value_121:
                                            value_120 = value_121
                                        if not isinstance(value_120, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_120):
                                                    pass
                                            except BaseException as value_121:
                                                value_120 = value_121
                                        if value_120 is not None:
                                            raise value_120
                                        value_129 = local_t2p_l811_dbc73851c1_118._value if not local_t2p_l811_dbc73851c1_118._state else local_t2p_l811_dbc73851c1_118.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_129, True)
                                    else:
                                        raise
                            except BaseException as value_116:
                                value_115 = value_116
                            if not isinstance(value_115, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_115):
                                        pass
                                except BaseException as value_116:
                                    value_115 = value_116
                            if value_115 is not None:
                                raise value_115
                            value_130 = local_t2p_l810_81e3dd0f30_113._value if not local_t2p_l810_81e3dd0f30_113._state else local_t2p_l810_81e3dd0f30_113.get()
                            value_131 = value_130
                            local_t2p_l814_96e50a172b_131 = value_131
                            value_133 = local_t2p_l804_35ac0914a3_92
                            value_134 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_133, 2.0, True)
                            value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "realm", False, True)
                            local_t2p_l815_2b5c5f8886_135 = value_135
                            value_137 = local_t2p_l814_96e50a172b_131
                            value_138 = True
                            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
                            value_140 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_137, value_139, True)
                            value_141 = value_140
                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
                            value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_142, True)
                            if value_143:
                                raise _Continue()
                            else:
                                pass
                            value_144 = local_t2p_l792_e80decd9ae_7
                            local_t2p_l816_7a38bb7514_144 = value_144
                            value_146 = local_t2p_l816_7a38bb7514_144
                            value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_146, True)
                            if value_147:
                                value_149 = local_t2p_l793_344a959441_9
                                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
                                local_t2p_l817_3c945fe32a_150 = value_150
                                value_152 = local_t2p_l817_3c945fe32a_150
                                value_153 = value_152.tag
                                value_154 = value_153 == 0
                                value_155 = value_154
                                if not value_154:
                                    value_156 = local_t2p_l817_3c945fe32a_150
                                    value_157 = value_156.tag
                                    value_158 = value_157 == 1
                                    value_155 = value_158
                                if value_155:
                                    value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_159 = value_160
                                else:
                                    value_161 = local_t2p_l817_3c945fe32a_150
                                    value_162 = local_t2p_l809_89e6ac0d34_112
                                    value_163 = value_162
                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                    value_165 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_161, value_164, True)
                                    value_159 = value_165
                                value_166 = value_159
                                value_167 = local_t2p_l814_96e50a172b_131
                                value_168 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_166, value_167, True)
                                value_169 = value_168
                                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_169,))
                                value_148 = value_170
                            else:
                                value_171 = local_t2p_l816_7a38bb7514_144
                                value_148 = value_171
                            value_172 = value_148
                            value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_172, True)
                            if value_173:
                                raise _Continue()
                            else:
                                pass
                            value_174 = local_t2p_l815_2b5c5f8886_135
                            value_175 = local_t2p_l786_6ad99cade3_1
                            value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175, True)
                            value_177 = local_t2p_l814_96e50a172b_131
                            value_178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_176, value_177, True)
                            value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_174, value_178, True)
                            value_180 = local_t2p_l815_2b5c5f8886_135
                            value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180, True)
                            value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_181, True)
                            value_183 = not (value_182)
                            value_184 = value_183
                            value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_184,))
                            value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_185, True)
                            if value_186:
                                raise _Continue()
                            else:
                                pass
                            value_187 = local_t2p_l785_e1d90031cb_0
                            value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_187, "loader", True)
                            local_t2p_l818_9c61db4393_188 = value_188
                            value_190 = local_t2p_l818_9c61db4393_188
                            value_191 = "entries"
                            value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                            value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_190, value_192, True)
                            local_t2p_l819_ac1b72ef0e_193 = value_193
                            value_195 = local_t2p_l818_9c61db4393_188
                            value_196 = local_t2p_l819_ac1b72ef0e_193
                            value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_195, value_196, True)
                            local_t2p_l820_155c17c366_197 = value_197
                            value_199 = local_t2p_l820_155c17c366_197
                            value_200 = local_t2p_l818_9c61db4393_188
                            value_201 = local_t2p_l819_ac1b72ef0e_193
                            value_202 = _Vector([], 0)
                            local_t2p_l821_1fd1a58e33_202 = _Cell(value_202)
                            value_204 = local_t2p_l821_1fd1a58e33_202
                            value_205 = value_204
                            value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_199, value_200, value_201, value_205, True)
                            value_207 = value_206
                            value_208 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_207, True)
                            local_t2p_l822_2e65f76d5d_208 = value_208
                            value_210 = local_t2p_l822_2e65f76d5d_208
                            value_211 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_210, 0.0, True)
                            local_t2p_l823_f61a35aebc_211 = value_211
                            value_213 = None
                            try:
                                try:
                                    while True:
                                        value_215 = local_t2p_l823_f61a35aebc_211
                                        value_216 = value_215 >= 0.0
                                        value_217 = value_216
                                        if not value_217:
                                            break
                                        try:
                                            value_218 = local_t2p_l822_2e65f76d5d_208
                                            value_219 = local_t2p_l823_f61a35aebc_211
                                            value_220 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_218, value_219, True)
                                            local_t2p_l824_24222d541b_220 = value_220
                                            def value_222():
                                                nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, local_t2p_l803_d977491218_81, local_t2p_l809_89e6ac0d34_112, local_t2p_l823_f61a35aebc_211
                                                def value_223():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_223()
                                                    return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__9294d22b6e), (state, ))
                                                value_224 = value_223()
                                                value_225 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_isolate_ts:343", "normalizeRecord", 1.0, "", True, True, value_224, True)
                                                value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                value_227 = local_t2p_l824_24222d541b_220
                                                value_228 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_227, "options", True)
                                                value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_228, "isolate", True)
                                                value_230 = _Cell(value_229)
                                                value_231 = _Vector([value_230], 1)
                                                local_t2p_l825_ee2860b1a6_231 = _Cell(value_231)
                                                value_233 = local_t2p_l825_ee2860b1a6_231
                                                value_234 = value_233
                                                value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_225, value_226, value_234, "normalizeRecord", True, True)
                                                local_t2p_l826_eb84f48600_235 = value_235
                                                value_237 = local_t2p_l826_eb84f48600_235
                                                value_238 = value_237.tag
                                                value_239 = value_238 == 0
                                                value_240 = value_239
                                                if not value_239:
                                                    value_241 = local_t2p_l826_eb84f48600_235
                                                    value_242 = value_241.tag
                                                    value_243 = value_242 == 1
                                                    value_240 = value_243
                                                if value_240:
                                                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    value_244 = value_245
                                                else:
                                                    value_246 = local_t2p_l826_eb84f48600_235
                                                    value_247 = local_t2p_l809_89e6ac0d34_112
                                                    value_248 = value_247
                                                    value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                                                    value_250 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_246, value_249, True)
                                                    value_244 = value_250
                                                value_251 = value_244
                                                return value_251
                                            value_252 = value_222()
                                            value_253 = local_t2p_l815_2b5c5f8886_135
                                            value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
                                            value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_254, "label", True)
                                            value_256 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_252, value_255, True)
                                            value_257 = value_256
                                            value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_257,))
                                            value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_258, True)
                                            if value_259:
                                                def value_260():
                                                    nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, local_t2p_l803_d977491218_81, local_t2p_l809_89e6ac0d34_112, local_t2p_l823_f61a35aebc_211
                                                    value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    raise _Return(value_261)
                                                value_260()
                                            else:
                                                pass
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_262 = local_t2p_l822_2e65f76d5d_208
                                            value_263 = local_t2p_l823_f61a35aebc_211
                                            value_264 = value_263 + 1.0
                                            value_265 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_262, value_264, True)
                                            local_t2p_l823_f61a35aebc_211 = value_265
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                except _Thrown as value_214:
                                    if value_214.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l827_cb9fe9de61_265 = _Cell(value_214.value)
                                        value_267 = None
                                        try:
                                            try:
                                                def value_269():
                                                    nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, local_t2p_l803_d977491218_81, local_t2p_l809_89e6ac0d34_112, local_t2p_l823_f61a35aebc_211
                                                    value_270 = local_t2p_l822_2e65f76d5d_208
                                                    value_271 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_270, True)
                                                value_269()
                                            except _Thrown as value_268:
                                                if value_268.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l828_23cbb029ff_271 = _Cell(value_268.value)
                                                else:
                                                    raise
                                        except BaseException as value_268:
                                            value_267 = value_268
                                        if not isinstance(value_267, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_267):
                                                    pass
                                            except BaseException as value_268:
                                                value_267 = value_268
                                        if value_267 is not None:
                                            raise value_267
                                        value_273 = local_t2p_l827_cb9fe9de61_265._value if not local_t2p_l827_cb9fe9de61_265._state else local_t2p_l827_cb9fe9de61_265.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_273, True)
                                    else:
                                        raise
                            except BaseException as value_214:
                                value_213 = value_214
                            if not isinstance(value_213, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_213):
                                        value_274 = local_t2p_l822_2e65f76d5d_208
                                        value_275 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_274, True)
                                except BaseException as value_214:
                                    value_213 = value_214
                            if value_213 is not None:
                                raise value_213
                            value_276 = local_t2p_l815_2b5c5f8886_135
                            value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_276, True)
                            local_t2p_l829_99e41982d7_277 = value_277
                            value_279 = local_t2p_l829_99e41982d7_277
                            value_280 = "delete"
                            value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                            value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_279, value_281, True)
                            local_t2p_l830_503ec3ddf1_282 = value_282
                            value_284 = local_t2p_l829_99e41982d7_277
                            value_285 = local_t2p_l830_503ec3ddf1_282
                            value_286 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_284, value_285, True)
                            local_t2p_l831_ccd751c3fb_286 = value_286
                            value_288 = local_t2p_l831_ccd751c3fb_286
                            value_289 = local_t2p_l829_99e41982d7_277
                            value_290 = local_t2p_l830_503ec3ddf1_282
                            value_291 = local_t2p_l809_89e6ac0d34_112
                            value_292 = value_291
                            value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                            value_294 = _Cell(value_293)
                            value_295 = _Vector([value_294], 1)
                            local_t2p_l832_11000a4a39_295 = _Cell(value_295)
                            value_297 = local_t2p_l832_11000a4a39_295
                            value_298 = value_297
                            value_299 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_288, value_289, value_290, value_298, True)
                            value_300 = value_299
                            value_301 = local_t2p_l815_2b5c5f8886_135
                            value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301, True)
                            value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_302, "size", True)
                            value_304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_303, True)
                            value_305 = not (value_304)
                            value_306 = value_305
                            value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_306,))
                            value_308 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_307, True)
                            if value_308:
                                value_309 = local_t2p_l786_6ad99cade3_1
                                value_310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_309, True)
                                value_311 = local_t2p_l815_2b5c5f8886_135
                                value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311, True)
                                value_313 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_312, "label", True)
                                value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_310, value_313, True, True)
                                value_315 = value_314
                                value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_315,))
                            else:
                                pass
                        value_88()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_317():
                            nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, local_t2p_l803_d977491218_81
                            value_318 = local_t2p_l802_ff0ab0d4d6_78
                            value_319 = local_t2p_l803_d977491218_81
                            value_320 = value_319 + 1.0
                            value_321 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_318, value_320, True)
                            local_t2p_l803_d977491218_81 = value_321
                        value_317()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_84:
                if value_84.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l833_1647a4a6e9_321 = _Cell(value_84.value)
                    value_323 = None
                    try:
                        try:
                            def value_325():
                                nonlocal local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l790_c854a6275b_5, local_t2p_l791_77a3dcc44d_6, local_t2p_l792_e80decd9ae_7, local_t2p_l803_d977491218_81
                                value_326 = local_t2p_l802_ff0ab0d4d6_78
                                value_327 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_326, True)
                            value_325()
                        except _Thrown as value_324:
                            if value_324.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l834_20f6b72b5c_327 = _Cell(value_324.value)
                            else:
                                raise
                    except BaseException as value_324:
                        value_323 = value_324
                    if not isinstance(value_323, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_323):
                                pass
                        except BaseException as value_324:
                            value_323 = value_324
                    if value_323 is not None:
                        raise value_323
                    value_329 = local_t2p_l833_1647a4a6e9_321._value if not local_t2p_l833_1647a4a6e9_321._state else local_t2p_l833_1647a4a6e9_321.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_329, True)
                else:
                    raise
        except BaseException as value_84:
            value_83 = value_84
        if not isinstance(value_83, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_83):
                    value_330 = local_t2p_l802_ff0ab0d4d6_78
                    value_331 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_330, True)
            except BaseException as value_84:
                value_83 = value_84
        if value_83 is not None:
            raise value_83
        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_332)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3(state, local_t2p_l841_64d3f155f0_0, local_t2p_l842_6642327029_1, local_t2p_l843_fa5e63dcb0_2, local_t2p_l844_629c53ca5e_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3"
    if not _by_value:
        local_t2p_l841_64d3f155f0_0 = local_t2p_l841_64d3f155f0_0._value if not local_t2p_l841_64d3f155f0_0._state else local_t2p_l841_64d3f155f0_0.get()
        local_t2p_l842_6642327029_1 = local_t2p_l842_6642327029_1._value if not local_t2p_l842_6642327029_1._state else local_t2p_l842_6642327029_1.get()
        local_t2p_l844_629c53ca5e_3 = local_t2p_l844_629c53ca5e_3._value if not local_t2p_l844_629c53ca5e_3._state else local_t2p_l844_629c53ca5e_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3, unit_51fda80c043a, unit_acda9812ac6f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3a6bc947b3 = True
    try:
        value_5 = local_t2p_l842_6642327029_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l844_629c53ca5e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l841_64d3f155f0_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l844_629c53ca5e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_isol_3e79769969(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590 = False
def fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590(state) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590"
    global _linked_fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts__ini_3c8b376590 = True
    try:
        value_1 = unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
