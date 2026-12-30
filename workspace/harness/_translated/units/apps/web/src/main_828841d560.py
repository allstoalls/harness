# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_web_src_main_ts_t2p_top_646____18efeda683 = False
def fn_apps_web_src_main_ts_t2p_top_646____18efeda683(state) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_top_646____18efeda683"
    global _linked_fn_apps_web_src_main_ts_t2p_top_646____18efeda683, unit_51fda80c043a, unit_5f1acd6a945c, unit_6848f9fdaa5d, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_top_646____18efeda683:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_top_646____18efeda683 = True
    try:
        value_1 = None
        try:
            try:
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "el", False, True)
                local_t2p_l1_135d58562b_3 = value_3
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
                local_t2p_l2_2f5406a576_5 = value_5
                value_7 = local_t2p_l1_135d58562b_3
                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
                local_t2p_l3_4724bf89c3_8 = value_8
                value_10 = local_t2p_l3_4724bf89c3_8
                value_11 = "getElementById"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
                local_t2p_l4_683efe3e44_13 = value_13
                value_15 = local_t2p_l3_4724bf89c3_8
                value_16 = local_t2p_l4_683efe3e44_13
                value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
                local_t2p_l5_b0cb50bf84_17 = value_17
                value_19 = local_t2p_l5_b0cb50bf84_17
                value_20 = local_t2p_l3_4724bf89c3_8
                value_21 = local_t2p_l4_683efe3e44_13
                value_22 = "root"
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                value_24 = _Cell(value_23)
                value_25 = _Vector([value_24], 1)
                local_t2p_l6_67104717c4_25 = _Cell(value_25)
                value_27 = local_t2p_l6_67104717c4_25
                value_28 = value_27
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
                value_30 = value_29
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_30, True)
                value_32 = local_t2p_l1_135d58562b_3
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_33, value_34, True)
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
                if value_38:
                    value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                    def value_40():
                        value_41 = "web app: missing #root"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                        value_43 = _Cell(value_42)
                        value_44 = _Vector([value_43], 1)
                        local_t2p_l7_cf2c831fd4_44 = _Cell(value_44)
                        value_46 = local_t2p_l7_cf2c831fd4_44
                        value_47 = value_46
                        return value_47
                    value_48 = value_40()
                    value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_39, value_48, True)
                    raise _Thrown("_exception_e18b50ad06c684", value_49, True)
                else:
                    pass
                value_50 = local_t2p_l2_2f5406a576_5
                value_51 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
                value_51 = value_51._value if not value_51._state else value_51.get()
                value_52 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_51, "AppWebEntry", "AppWebEntry", True)
                value_53 = local_t2p_l1_135d58562b_3
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
                value_55 = _Cell(value_54)
                value_56 = _Vector([value_55], 1)
                local_t2p_l8_73d7c64049_56 = _Cell(value_56)
                value_58 = local_t2p_l8_73d7c64049_56
                value_59 = value_58
                value_60 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_52, value_59, True)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_60, True)
                value_62 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983
                value_62 = value_62._value if not value_62._state else value_62.get()
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, "desktop", True)
                value_64 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_63, value_64, True)
                value_66 = not (value_65)
                value_67 = value_66
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68, True)
                if value_69:
                    value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "gate", False, True)
                    local_t2p_l9_48b1474cb7_70 = value_70
                    value_72 = local_t2p_l9_48b1474cb7_70
                    value_73 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
                    value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "__DSH_BOOT_READY__", True)
                    value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_74, True)
                    value_76 = local_t2p_l9_48b1474cb7_70
                    value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
                    value_78 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                    value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_77, value_78, True)
                    value_80 = value_79
                    value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
                    value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
                    if value_82:
                        def value_83():
                            value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                            value_85 = "desktop web: boot readiness is missing"
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                            value_87 = _Cell(value_86)
                            value_88 = _Vector([value_87], 1)
                            local_t2p_l10_bfb1783f2d_88 = _Cell(value_88)
                            value_90 = local_t2p_l10_bfb1783f2d_88
                            value_91 = value_90
                            value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_84, value_91, True)
                            raise _Thrown("_exception_e18b50ad06c684", value_92, True)
                        value_83()
                    else:
                        pass
                    def value_93():
                        value_94 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983
                        value_94 = value_94._value if not value_94._state else value_94.get()
                        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_94, "desktop", True)
                        local_t2p_l11_3de17e38ad_95 = value_95
                        value_97 = local_t2p_l11_3de17e38ad_95
                        value_98 = "ready"
                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                        value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_97, value_99, True)
                        local_t2p_l12_ce5cecb714_100 = value_100
                        value_102 = local_t2p_l11_3de17e38ad_95
                        value_103 = local_t2p_l12_ce5cecb714_100
                        value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_102, value_103, True)
                        local_t2p_l13_7c5e0b83ce_104 = value_104
                        value_106 = local_t2p_l13_7c5e0b83ce_104
                        value_107 = local_t2p_l11_3de17e38ad_95
                        value_108 = local_t2p_l12_ce5cecb714_100
                        value_109 = _Vector([], 0)
                        local_t2p_l14_1e0578a88a_109 = _Cell(value_109)
                        value_111 = local_t2p_l14_1e0578a88a_109
                        value_112 = value_111
                        value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_106, value_107, value_108, value_112, True)
                        value_114 = value_113
                        local_t2p_l15_c11a0aeb31_114 = value_114
                        value_116 = local_t2p_l15_c11a0aeb31_114
                        value_117 = "then"
                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                        value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_116, value_118, True)
                        local_t2p_l16_0ee134e0ea_119 = value_119
                        value_121 = local_t2p_l15_c11a0aeb31_114
                        value_122 = local_t2p_l16_0ee134e0ea_119
                        value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_121, value_122, True)
                        local_t2p_l17_abcbcd630c_123 = value_123
                        value_125 = local_t2p_l17_abcbcd630c_123
                        value_126 = local_t2p_l15_c11a0aeb31_114
                        value_127 = local_t2p_l16_0ee134e0ea_119
                        value_128 = local_t2p_l9_48b1474cb7_70
                        value_129 = _Cell(value_128)
                        def value_130(capture0):
                            def invoke(argument1, argument2):
                                return fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_131 = capture0._value if not capture0._state else capture0.get()
                                value_132 = _Cell(value_131)
                                return value_130(value_132)
                            return _Function(fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c), (state, capture0,))
                        value_133 = value_130(value_129)
                        value_134 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 1.0, value_133, True)
                        value_135 = _Cell(value_134)
                        value_136 = _Vector([value_135], 1)
                        local_t2p_l18_8601e4b9fd_136 = _Cell(value_136)
                        value_138 = local_t2p_l18_8601e4b9fd_136
                        value_139 = value_138
                        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_125, value_126, value_127, value_139, True)
                        value_141 = value_140
                        local_t2p_l19_4c1a73dcb3_141 = value_141
                        value_143 = local_t2p_l19_4c1a73dcb3_141
                        value_144 = "catch"
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                        value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_143, value_145, True)
                        local_t2p_l20_414de710bd_146 = value_146
                        value_148 = local_t2p_l19_4c1a73dcb3_141
                        value_149 = local_t2p_l20_414de710bd_146
                        value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_148, value_149, True)
                        local_t2p_l21_5df930dc86_150 = value_150
                        value_152 = local_t2p_l21_5df930dc86_150
                        value_153 = local_t2p_l19_4c1a73dcb3_141
                        value_154 = local_t2p_l20_414de710bd_146
                        value_155 = local_t2p_l9_48b1474cb7_70
                        value_156 = _Cell(value_155)
                        def value_157(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_158 = capture0._value if not capture0._state else capture0.get()
                                value_159 = _Cell(value_158)
                                return value_157(value_159)
                            return _Function(fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb), (state, capture0,))
                        value_160 = value_157(value_156)
                        value_161 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_160, True)
                        value_162 = _Cell(value_161)
                        value_163 = _Vector([value_162], 1)
                        local_t2p_l22_ac72df1520_163 = _Cell(value_163)
                        value_165 = local_t2p_l22_ac72df1520_163
                        value_166 = value_165
                        value_167 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_152, value_153, value_154, value_166, True)
                        value_168 = value_167
                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_170 = value_169
                        return value_170
                    value_171 = value_93()
                else:
                    pass
                def value_172():
                    value_173 = local_t2p_l2_2f5406a576_5
                    value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_173, True)
                    local_t2p_l23_70c7383ef8_174 = value_174
                    value_176 = local_t2p_l23_70c7383ef8_174
                    value_177 = "run"
                    value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                    value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_176, value_178, True)
                    local_t2p_l24_80c640f929_179 = value_179
                    value_181 = local_t2p_l23_70c7383ef8_174
                    value_182 = local_t2p_l24_80c640f929_179
                    value_183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_181, value_182, True)
                    local_t2p_l25_e68f9c066f_183 = value_183
                    value_185 = local_t2p_l25_e68f9c066f_183
                    value_186 = local_t2p_l23_70c7383ef8_174
                    value_187 = local_t2p_l24_80c640f929_179
                    value_188 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983
                    value_188 = value_188._value if not value_188._state else value_188.get()
                    value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_188, "desktop", True)
                    value_190 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                    value_191 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_189, value_190, True)
                    value_192 = value_191
                    value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_192,))
                    value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_193, True)
                    if value_194:
                        value_196 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                        value_195 = value_196
                    else:
                        value_197 = state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f
                        value_197 = value_197._value if not value_197._state else value_197.get()
                        value_198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_197, "reportFailure", True)
                        value_195 = value_198
                    value_199 = _Cell(value_195)
                    value_200 = _Vector([value_199], 1)
                    local_t2p_l26_3953cfda15_200 = _Cell(value_200)
                    value_202 = local_t2p_l26_3953cfda15_200
                    value_203 = value_202
                    value_204 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_185, value_186, value_187, value_203, True)
                    value_205 = value_204
                    return value_205
                value_206 = value_172()
                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_208 = value_207
            except _Thrown as value_2:
                if value_2.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l27_bbe1d21ecf_208 = _Cell(value_2.value)
                    value_210 = state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f
                    value_210 = value_210._value if not value_210._state else value_210.get()
                    value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_210, "reportFailure", True)
                    value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_213 = local_t2p_l27_bbe1d21ecf_208._value if not local_t2p_l27_bbe1d21ecf_208._state else local_t2p_l27_bbe1d21ecf_208.get()
                    value_214 = _Cell(value_213)
                    value_215 = _Vector([value_214], 1)
                    local_t2p_l28_fa5f01525c_215 = _Cell(value_215)
                    value_217 = local_t2p_l28_fa5f01525c_215
                    value_218 = value_217
                    value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_211, value_212, value_218, "reportFailure", True, True)
                else:
                    raise
        except BaseException as value_2:
            value_1 = value_2
        if not isinstance(value_1, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_1):
                    pass
            except BaseException as value_2:
                value_1 = value_2
        if value_1 is not None:
            raise value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13 = False
def fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13(state) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13"
    global _linked_fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13 = True
    try:
        value_1 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "dshDesktopBoot", True)
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_3, True)
        value_5 = state.global_apps_web_src_main_ts_reportFailure_454___1c95c2187f
        value_5 = value_5._value if not value_5._state else value_5.get()
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c), (state, ))
        value_7 = value_6()
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "reportFailure", 1.0, "", False, True, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_5, value_8, True)
        value_10 = fn_apps_web_src_main_ts_t2p_top_646____18efeda683(state)
        local_t2p_l29_4c5d1997b2_10 = value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94 = False
def fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94"
    global _linked_fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94, unit_2f2a7beecd57, unit_6848f9fdaa5d
    if not _linked_fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94:
        from harness._translated.units.packages.client.ui_theme.lib.styles import brand_font_a14a902a6d as unit_2f2a7beecd57
        from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
        _linked_fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94 = True
    try:
        value_1 = state.global_t2p_css_0439a89342baa3499ff3c3c1140a4d31_7a8ff1e612
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l30_f4b3324412_5 = _Cell(value_5)
        value_7 = local_t2p_l30_f4b3324412_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8 = False
def fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8(state) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8"
    global _linked_fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_module_evaluate_92117fa3a8 = True
    try:
        value_1 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

def fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l31_c45a39a612_1 = _Cell(value_1)
        value_3 = local_t2p_l31_c45a39a612_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7 = False
def fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7"
    global _linked_fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7, unit_5f1acd6a945c
    if not _linked_fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7 = True
    try:
        def value_1():
            def invoke():
                return fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f(state)
            def clone():
                return value_1()
            return _Function(fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "AppWebEntry", "@deepseek-ai/dsh-client-web", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f(state)
            def clone():
                return value_5()
            return _Function(fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "applyIndexInjections", "@deepseek-ai/dsh-client-web", value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_8], 2)
        local_t2p_l32_adacdc6612_9 = _Cell(value_9)
        value_11 = local_t2p_l32_adacdc6612_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f = False
def fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f"
    global _linked_fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f, unit_6848f9fdaa5d
    if not _linked_fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f:
        from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
        _linked_fn_apps_web_src_main_ts_t2p_module_referenc_2f8a95483f = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc = False
def fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc"
    if not _by_value:
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
    global _linked_fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc = True
    try:
        value_5 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "desktop", True)
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l36_817f2a98e4_3
            raise _Thrown("_exception_e18b50ad06c684", value_12, True)
        else:
            pass
        value_13 = state.global_apps_web_src_main_ts_desktop_389____5f6ca0c983
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_13, "desktop", True)
        local_t2p_l37_91a9f6584d_14 = value_14
        value_16 = local_t2p_l37_91a9f6584d_14
        value_17 = "failed"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
        local_t2p_l38_1ba6fabe56_19 = value_19
        value_21 = local_t2p_l37_91a9f6584d_14
        value_22 = local_t2p_l38_1ba6fabe56_19
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
        local_t2p_l39_f5e4bdac94_23 = value_23
        value_25 = local_t2p_l39_f5e4bdac94_23
        value_26 = local_t2p_l37_91a9f6584d_14
        value_27 = local_t2p_l38_1ba6fabe56_19
        value_28 = local_t2p_l36_817f2a98e4_3
        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_28, value_29, True)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = local_t2p_l36_817f2a98e4_3
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "message", True)
            value_34 = value_36
        else:
            value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            def value_39():
                nonlocal local_t2p_l36_817f2a98e4_3
                value_40 = local_t2p_l36_817f2a98e4_3
                value_41 = _Cell(value_40)
                value_42 = _Vector([value_41], 1)
                local_t2p_l40_8779ef86a9_42 = _Cell(value_42)
                value_44 = local_t2p_l40_8779ef86a9_42
                value_45 = value_44
                return value_45
            value_46 = value_39()
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_37, value_38, value_46, "String", True, True)
            value_34 = value_47
        value_48 = _Cell(value_34)
        value_49 = _Vector([value_48], 1)
        local_t2p_l41_2e65edf862_49 = _Cell(value_49)
        value_51 = local_t2p_l41_2e65edf862_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_52, True)
        value_54 = value_53
        local_t2p_l42_cf6373f4d7_54 = value_54
        value_56 = local_t2p_l42_cf6373f4d7_54
        value_57 = "catch"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
        local_t2p_l43_afdf41e8b9_59 = value_59
        value_61 = local_t2p_l42_cf6373f4d7_54
        value_62 = local_t2p_l43_afdf41e8b9_59
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
        local_t2p_l44_98e87f3811_63 = value_63
        value_65 = local_t2p_l44_98e87f3811_63
        value_66 = local_t2p_l42_cf6373f4d7_54
        value_67 = local_t2p_l43_afdf41e8b9_59
        value_68 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "error", True)
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l45_43479e4ff3_71 = _Cell(value_71)
        value_73 = local_t2p_l45_43479e4ff3_71
        value_74 = value_73
        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_74, True)
        value_76 = value_75
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_78 = value_77
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_79)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c = False
def fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
        local_t2p_l49_dfa465f779_3 = local_t2p_l49_dfa465f779_3._value if not local_t2p_l49_dfa465f779_3._state else local_t2p_l49_dfa465f779_3.get()
    global _linked_fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c, unit_51fda80c043a
    if not _linked_fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_apps_web_src_main_ts_t2p_call_470____390fe06f4c = True
    try:
        value_5 = local_t2p_l49_dfa465f779_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l46_1d7e83e9bb_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l47_e24738c294_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l49_dfa465f779_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_apps_web_src_main_ts_t2p_fn_470____99c107c4cc(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600"
    if not _by_value:
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600 = True
    try:
        value_3 = local_t2p_l51_495981ac44_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038 = True
    try:
        value_3 = local_t2p_l52_4223434bf1_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_3, True)
        local_t2p_l54_0591951947_4 = value_4
        value_6 = local_t2p_l54_0591951947_4
        value_7 = "resolve"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l55_88de113ff7_9 = value_9
        value_11 = local_t2p_l54_0591951947_4
        value_12 = local_t2p_l55_88de113ff7_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l56_3eec12e389_13 = value_13
        value_15 = local_t2p_l56_3eec12e389_13
        value_16 = local_t2p_l54_0591951947_4
        value_17 = local_t2p_l55_88de113ff7_9
        value_18 = _Vector([], 0)
        local_t2p_l57_b6d032597d_18 = _Cell(value_18)
        value_20 = local_t2p_l57_b6d032597d_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        value_24 = local_t2p_l53_5fc9cb59f5_1
        value_25 = local_t2p_l52_4223434bf1_0
        value_26 = _Cell(value_25)
        def value_27(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600(state, capture0, _Cell(argument1))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _Cell(value_28)
                return value_27(value_29)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1045_d19c1ff600), (state, capture0,))
        value_30 = value_27(value_26)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3"
    if not _by_value:
        local_t2p_l58_6c79e4146d_0 = local_t2p_l58_6c79e4146d_0._value if not local_t2p_l58_6c79e4146d_0._state else local_t2p_l58_6c79e4146d_0.get()
        local_t2p_l59_1390630493_1 = local_t2p_l59_1390630493_1._value if not local_t2p_l59_1390630493_1._state else local_t2p_l59_1390630493_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3 = True
    try:
        value_3 = local_t2p_l59_1390630493_1
        value_4 = local_t2p_l59_1390630493_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l58_6c79e4146d_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1627_02f43c2038), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655 = False
def fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655 = True
    try:
        value_5 = local_t2p_l60_9f8a8b22eb_0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = _Vector([], 0)
        local_t2p_l64_adcd6ff785_7 = _Cell(value_7)
        value_9 = local_t2p_l64_adcd6ff785_7
        value_10 = value_9
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_10, "resolve", True, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_12
        return None
    except _Return as returned:
        return returned.value

def fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
        local_t2p_l67_c324e1f797_2 = local_t2p_l67_c324e1f797_2._value if not local_t2p_l67_c324e1f797_2._state else local_t2p_l67_c324e1f797_2.get()
        local_t2p_l69_b7c6e616fa_4 = local_t2p_l69_b7c6e616fa_4._value if not local_t2p_l69_b7c6e616fa_4._state else local_t2p_l69_b7c6e616fa_4.get()
    try:
        value_6 = local_t2p_l65_f9c133897b_0
        value_7 = local_t2p_l69_b7c6e616fa_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l66_5e235f308e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l67_c324e1f797_2
        value_12 = _Cell(value_11)
        value_13 = fn_apps_web_src_main_ts_t2p_fn_1463____5316b85655(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa = False
def fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, local_t2p_l74_dfd2936577_4, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa = True
    try:
        value_6 = local_t2p_l71_410ee583b3_1
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_9 = "desktop web: failed to load "
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = local_t2p_l70_df915044d4_0
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_11, True)
        value_13 = ""
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_14, True)
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_10, value_15, True)
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_17], 1)
        local_t2p_l75_8904cfc5f1_18 = _Cell(value_18)
        value_20 = local_t2p_l75_8904cfc5f1_18
        value_21 = value_20
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l76_7abea40ec6_24 = _Cell(value_24)
        value_26 = local_t2p_l76_7abea40ec6_24
        value_27 = value_26
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_27, "reject", True, True)
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

def fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, local_t2p_l82_620cd159b2_5, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l78_74f2c69a00_1 = local_t2p_l78_74f2c69a00_1._value if not local_t2p_l78_74f2c69a00_1._state else local_t2p_l78_74f2c69a00_1.get()
        local_t2p_l79_e582939d8a_2 = local_t2p_l79_e582939d8a_2._value if not local_t2p_l79_e582939d8a_2._state else local_t2p_l79_e582939d8a_2.get()
        local_t2p_l80_57d75c6e32_3 = local_t2p_l80_57d75c6e32_3._value if not local_t2p_l80_57d75c6e32_3._state else local_t2p_l80_57d75c6e32_3.get()
        local_t2p_l82_620cd159b2_5 = local_t2p_l82_620cd159b2_5._value if not local_t2p_l82_620cd159b2_5._state else local_t2p_l82_620cd159b2_5.get()
    try:
        value_7 = local_t2p_l77_93acd82ba8_0
        value_8 = local_t2p_l78_74f2c69a00_1
        value_9 = local_t2p_l82_620cd159b2_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l79_e582939d8a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l80_57d75c6e32_3
        value_14 = _Cell(value_13)
        value_15 = fn_apps_web_src_main_ts_t2p_fn_1508____b8cd8bc9fa(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256 = False
def fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, local_t2p_l88_53a4f681e3_5, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l87_b8501ed3b0_4 = local_t2p_l87_b8501ed3b0_4._value if not local_t2p_l87_b8501ed3b0_4._state else local_t2p_l87_b8501ed3b0_4.get()
        local_t2p_l88_53a4f681e3_5 = local_t2p_l88_53a4f681e3_5._value if not local_t2p_l88_53a4f681e3_5._state else local_t2p_l88_53a4f681e3_5.get()
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "script", False, True)
        local_t2p_l89_8ab40717a2_7 = value_7
        value_9 = local_t2p_l89_8ab40717a2_7
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
        local_t2p_l90_7eadb0def4_10 = value_10
        value_12 = local_t2p_l90_7eadb0def4_10
        value_13 = "createElement"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l91_73f9084c56_15 = value_15
        value_17 = local_t2p_l90_7eadb0def4_10
        value_18 = local_t2p_l91_73f9084c56_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l92_887e886a3b_19 = value_19
        value_21 = local_t2p_l92_887e886a3b_19
        value_22 = local_t2p_l90_7eadb0def4_10
        value_23 = local_t2p_l91_73f9084c56_15
        value_24 = "script"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l93_bae8f70828_27 = _Cell(value_27)
        value_29 = local_t2p_l93_bae8f70828_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_30, True)
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_32, True)
        value_34 = local_t2p_l89_8ab40717a2_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        local_t2p_l94_457d2acd90_35 = value_35
        value_37 = "src"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        local_t2p_l95_83189293b8_38 = value_38
        value_40 = local_t2p_l83_8862fa430a_0
        local_t2p_l96_15cb31a92e_40 = value_40
        value_42 = local_t2p_l94_457d2acd90_35
        value_43 = local_t2p_l95_83189293b8_38
        value_44 = local_t2p_l96_15cb31a92e_40
        value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_42, value_43, value_44, True, True)
        value_46 = local_t2p_l96_15cb31a92e_40
        value_47 = value_46
        value_48 = value_47
        value_49 = local_t2p_l89_8ab40717a2_7
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        local_t2p_l97_710aa6b62f_50 = value_50
        value_52 = "onload"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        local_t2p_l98_fb80d8a83a_53 = value_53
        value_55 = local_t2p_l87_b8501ed3b0_4
        value_56 = _Cell(value_55)
        def value_57(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_58 = capture0._value if not capture0._state else capture0.get()
                value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                value_60 = _Cell(value_59)
                return value_57(value_60)
            return _Function(fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1463____3061a6f81a), (state, capture0,))
        value_61 = value_57(value_56)
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_61, True)
        local_t2p_l99_92f082e013_62 = value_62
        value_64 = local_t2p_l97_710aa6b62f_50
        value_65 = local_t2p_l98_fb80d8a83a_53
        value_66 = local_t2p_l99_92f082e013_62
        value_67 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_64, value_65, value_66, True, True)
        value_68 = local_t2p_l99_92f082e013_62
        value_69 = value_68
        value_70 = value_69
        value_71 = local_t2p_l89_8ab40717a2_7
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
        local_t2p_l100_b145b592de_72 = value_72
        value_74 = "onerror"
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        local_t2p_l101_11840e347f_75 = value_75
        value_77 = local_t2p_l83_8862fa430a_0
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l88_53a4f681e3_5
        value_80 = _Cell(value_79)
        def value_81(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_82 = capture0._value if not capture0._state else capture0.get()
                value_83 = _storage._copy_e18b50ad06c684(value_82, True)
                value_84 = _Cell(value_83)
                value_85 = capture1._value if not capture1._state else capture1.get()
                value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                value_87 = _Cell(value_86)
                return value_81(value_84, value_87)
            return _Function(fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1508____40e64124a4), (state, capture0, capture1,))
        value_88 = value_81(value_78, value_80)
        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_88, True)
        local_t2p_l102_cfdbf1cea5_89 = value_89
        value_91 = local_t2p_l100_b145b592de_72
        value_92 = local_t2p_l101_11840e347f_75
        value_93 = local_t2p_l102_cfdbf1cea5_89
        value_94 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_91, value_92, value_93, True, True)
        value_95 = local_t2p_l102_cfdbf1cea5_89
        value_96 = value_95
        value_97 = value_96
        value_98 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "document", True, True)
        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "head", True)
        local_t2p_l103_c6600a5705_99 = value_99
        value_101 = local_t2p_l103_c6600a5705_99
        value_102 = "append"
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_101, value_103, True)
        local_t2p_l104_7e36effbcb_104 = value_104
        value_106 = local_t2p_l103_c6600a5705_99
        value_107 = local_t2p_l104_7e36effbcb_104
        value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_106, value_107, True)
        local_t2p_l105_94afa48e74_108 = value_108
        value_110 = local_t2p_l105_94afa48e74_108
        value_111 = local_t2p_l103_c6600a5705_99
        value_112 = local_t2p_l104_7e36effbcb_104
        value_113 = local_t2p_l89_8ab40717a2_7
        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
        value_115 = _Cell(value_114)
        value_116 = _Vector([value_115], 1)
        local_t2p_l106_ce297db04e_116 = _Cell(value_116)
        value_118 = local_t2p_l106_ce297db04e_116
        value_119 = value_118
        value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_110, value_111, value_112, value_119, True)
        value_121 = value_120
        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_122
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85 = False
def fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85"
    if not _by_value:
        local_t2p_l107_4e12ac27c8_0 = local_t2p_l107_4e12ac27c8_0._value if not local_t2p_l107_4e12ac27c8_0._state else local_t2p_l107_4e12ac27c8_0.get()
        local_t2p_l108_d9cd7b3475_1 = local_t2p_l108_d9cd7b3475_1._value if not local_t2p_l108_d9cd7b3475_1._state else local_t2p_l108_d9cd7b3475_1.get()
        local_t2p_l109_9cb708f1bd_2 = local_t2p_l109_9cb708f1bd_2._value if not local_t2p_l109_9cb708f1bd_2._state else local_t2p_l109_9cb708f1bd_2.get()
        local_t2p_l111_90fcc95819_4 = local_t2p_l111_90fcc95819_4._value if not local_t2p_l111_90fcc95819_4._state else local_t2p_l111_90fcc95819_4.get()
    global _linked_fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85, unit_51fda80c043a
    if not _linked_fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85 = True
    try:
        value_6 = local_t2p_l107_4e12ac27c8_0
        value_7 = local_t2p_l111_90fcc95819_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l108_d9cd7b3475_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l109_9cb708f1bd_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l111_90fcc95819_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l111_90fcc95819_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = fn_apps_web_src_main_ts_t2p_fn_1335____fcf00ac256(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf = False
def fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf"
    if not _by_value:
        local_t2p_l115_7d3eede67d_3 = local_t2p_l115_7d3eede67d_3._value if not local_t2p_l115_7d3eede67d_3._state else local_t2p_l115_7d3eede67d_3.get()
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf, unit_73e301235121, unit_9cf40e83cb9a, unit_ac2a4879f67a
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_6 = local_t2p_l115_7d3eede67d_3
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _storage._copy_e18b50ad06c684(value_9, True)
                value_11 = _Cell(value_10)
                return value_8(value_11)
            return _Function(fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1335____a8cd200e85), (state, capture0,))
        value_12 = value_8(value_7)
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l116_1b5eaeac14_15 = _Cell(value_15)
        value_17 = local_t2p_l116_1b5eaeac14_15
        value_18 = value_17
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826 = False
def fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826"
    if not _by_value:
        local_t2p_l117_eddef7ff3e_0 = local_t2p_l117_eddef7ff3e_0._value if not local_t2p_l117_eddef7ff3e_0._state else local_t2p_l117_eddef7ff3e_0.get()
        local_t2p_l118_0f6ac37989_1 = local_t2p_l118_0f6ac37989_1._value if not local_t2p_l118_0f6ac37989_1._state else local_t2p_l118_0f6ac37989_1.get()
        local_t2p_l120_83e9545801_3 = local_t2p_l120_83e9545801_3._value if not local_t2p_l120_83e9545801_3._state else local_t2p_l120_83e9545801_3.get()
    global _linked_fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826, unit_51fda80c043a
    if not _linked_fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826 = True
    try:
        value_5 = local_t2p_l120_83e9545801_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l117_eddef7ff3e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l118_0f6ac37989_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l120_83e9545801_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_apps_web_src_main_ts_t2p_fn_1310____dacab363cf(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
        local_t2p_l122_6062ad4e09_1 = local_t2p_l122_6062ad4e09_1._value if not local_t2p_l122_6062ad4e09_1._state else local_t2p_l122_6062ad4e09_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874, unit_5f1acd6a945c, unit_6848f9fdaa5d, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import index_4704cf0ba7 as unit_6848f9fdaa5d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874 = True
    try:
        value_3 = local_t2p_l122_6062ad4e09_1
        value_4 = state.global_packages_client_web_src_index_ts_t2p_mod_89edb2e9f0
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "applyIndexInjections", "applyIndexInjections", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l122_6062ad4e09_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "injections_1054", True)
        value_9 = _Cell(value_8)
        def value_10():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_10()
            return _Function(fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_call_1310____aa0d1b6826), (state, ))
        value_11 = value_10()
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_11, True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_9, value_13], 2)
        local_t2p_l123_b768544202_14 = _Cell(value_14)
        value_16 = local_t2p_l123_b768544202_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_17, "applyIndexInjections", True, True)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_18, True)
        value_20 = local_t2p_l122_6062ad4e09_1
        value_21 = local_t2p_l121_e79894b9e9_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1271_ddacedb9e3), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
        local_t2p_l125_dfc203f750_1 = local_t2p_l125_dfc203f750_1._value if not local_t2p_l125_dfc203f750_1._state else local_t2p_l125_dfc203f750_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4 = True
    try:
        value_3 = local_t2p_l125_dfc203f750_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "transport_1100", True)
        local_t2p_l126_a538c967b7_4 = value_4
        value_6 = "__DSH_TRANSPORT__"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l127_ca7e0756c7_7 = value_7
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l128_3a025aedb1_9 = value_9
        value_11 = local_t2p_l128_3a025aedb1_9
        value_12 = True
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "ownsHost", value_13, True)
        value_15 = local_t2p_l128_3a025aedb1_9
        value_16 = local_t2p_l125_dfc203f750_1
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, "streamBaseUrl_1066", True)
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "streamBaseUrl", value_17, True)
        value_19 = local_t2p_l128_3a025aedb1_9
        value_20 = value_19
        local_t2p_l129_56603719a4_20 = value_20
        value_22 = local_t2p_l126_a538c967b7_4
        value_23 = local_t2p_l127_ca7e0756c7_7
        value_24 = local_t2p_l129_56603719a4_20
        value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_22, value_23, value_24, True, True)
        value_26 = local_t2p_l129_56603719a4_20
        value_27 = value_26
        value_28 = value_27
        value_29 = local_t2p_l125_dfc203f750_1
        value_30 = local_t2p_l124_90f030d837_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1277_1612f13874), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10"
    if not _by_value:
        local_t2p_l130_57da4bd172_0 = local_t2p_l130_57da4bd172_0._value if not local_t2p_l130_57da4bd172_0._state else local_t2p_l130_57da4bd172_0.get()
        local_t2p_l131_8161343142_1 = local_t2p_l131_8161343142_1._value if not local_t2p_l131_8161343142_1._state else local_t2p_l131_8161343142_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10 = True
    try:
        value_3 = local_t2p_l131_8161343142_1
        value_4 = local_t2p_l131_8161343142_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "transport_1100", value_5, True)
        value_7 = local_t2p_l131_8161343142_1
        value_8 = local_t2p_l130_57da4bd172_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1201_86f6fe06a4), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333, unit_9cf40e83cb9a, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333 = True
    try:
        value_3 = local_t2p_l133_93c8fd8dd5_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_4, True)
        value_6 = local_t2p_l133_93c8fd8dd5_1
        value_7 = local_t2p_l132_5f21fb8a24_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1100_95d47bdf10), (state, capture0,))
        value_12 = value_9(value_8)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d = False
def fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d = True
    try:
        value_3 = local_t2p_l135_096085a258_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "transport_1100", "transport", False, True)
        value_5 = local_t2p_l135_096085a258_1
        value_6 = local_t2p_l134_a802cd0be7_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1112_0a570b0333), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50 = True
    try:
        value_3 = local_t2p_l137_81d478ef98_1
        value_4 = local_t2p_l137_81d478ef98_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "streamBaseUrl_1066", value_5, True)
        value_7 = local_t2p_l137_81d478ef98_1
        value_8 = local_t2p_l136_ae846fa7aa_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1086_6f561a626d), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
        local_t2p_l139_5521bc3a57_1 = local_t2p_l139_5521bc3a57_1._value if not local_t2p_l139_5521bc3a57_1._state else local_t2p_l139_5521bc3a57_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73 = True
    try:
        value_3 = local_t2p_l139_5521bc3a57_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_4, True)
        local_t2p_l140_e536a2cffc_5 = value_5
        value_7 = local_t2p_l139_5521bc3a57_1
        value_8 = local_t2p_l140_e536a2cffc_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_7, "@t2:async:1052:1081:excludedKeys", value_8, True)
        value_10 = local_t2p_l139_5521bc3a57_1
        value_11 = local_t2p_l139_5521bc3a57_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "@t2:async:1052:1081:objectPattern", True)
        value_13 = local_t2p_l140_e536a2cffc_5
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_14, True)
        value_16 = local_t2p_l139_5521bc3a57_1
        value_17 = local_t2p_l138_ca7e7b6362_0
        value_18 = _Cell(value_17)
        def value_19(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50(state, capture0, _Cell(argument1))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                return value_19(value_21)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1066_18441f1d50), (state, capture0,))
        value_22 = value_19(value_18)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e = False
def fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e(state, local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e"
    if not _by_value:
        local_t2p_l141_870182163f_0 = local_t2p_l141_870182163f_0._value if not local_t2p_l141_870182163f_0._state else local_t2p_l141_870182163f_0.get()
        local_t2p_l142_7614050236_1 = local_t2p_l142_7614050236_1._value if not local_t2p_l142_7614050236_1._state else local_t2p_l142_7614050236_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e = True
    try:
        value_3 = local_t2p_l142_7614050236_1
        value_4 = "streamBaseUrl"
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l142_7614050236_1
        value_8 = local_t2p_l141_870182163f_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1066_97eff63d73), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f = False
def fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f"
    if not _by_value:
        local_t2p_l143_6d81c35155_0 = local_t2p_l143_6d81c35155_0._value if not local_t2p_l143_6d81c35155_0._state else local_t2p_l143_6d81c35155_0.get()
        local_t2p_l144_afba9a0f90_1 = local_t2p_l144_afba9a0f90_1._value if not local_t2p_l144_afba9a0f90_1._state else local_t2p_l144_afba9a0f90_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f = True
    try:
        value_3 = local_t2p_l144_afba9a0f90_1
        value_4 = local_t2p_l144_afba9a0f90_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "injections_1054", value_5, True)
        value_7 = local_t2p_l144_afba9a0f90_1
        value_8 = local_t2p_l143_6d81c35155_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1066_8cc8e0281e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_0 = local_t2p_l145_0cd52f4c23_0._value if not local_t2p_l145_0cd52f4c23_0._state else local_t2p_l145_0cd52f4c23_0.get()
        local_t2p_l146_e0c98ecf34_1 = local_t2p_l146_e0c98ecf34_1._value if not local_t2p_l146_e0c98ecf34_1._state else local_t2p_l146_e0c98ecf34_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12 = True
    try:
        value_3 = local_t2p_l146_e0c98ecf34_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_4, True)
        local_t2p_l147_f90dc91665_5 = value_5
        value_7 = local_t2p_l146_e0c98ecf34_1
        value_8 = local_t2p_l147_f90dc91665_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_7, "@t2:async:1052:1081:excludedKeys", value_8, True)
        value_10 = local_t2p_l146_e0c98ecf34_1
        value_11 = local_t2p_l146_e0c98ecf34_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, "@t2:async:1052:1081:objectPattern", True)
        value_13 = local_t2p_l147_f90dc91665_5
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_10, value_14, True)
        value_16 = local_t2p_l146_e0c98ecf34_1
        value_17 = local_t2p_l145_0cd52f4c23_0
        value_18 = _Cell(value_17)
        def value_19(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f(state, capture0, _Cell(argument1))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                return value_19(value_21)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1054_c98faf872f), (state, capture0,))
        value_22 = value_19(value_18)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625 = False
def fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625"
    if not _by_value:
        local_t2p_l148_6d4368a803_0 = local_t2p_l148_6d4368a803_0._value if not local_t2p_l148_6d4368a803_0._state else local_t2p_l148_6d4368a803_0.get()
        local_t2p_l149_a3697c3e83_1 = local_t2p_l149_a3697c3e83_1._value if not local_t2p_l149_a3697c3e83_1._state else local_t2p_l149_a3697c3e83_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625 = True
    try:
        value_3 = local_t2p_l149_a3697c3e83_1
        value_4 = "injections"
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l149_a3697c3e83_1
        value_8 = local_t2p_l148_6d4368a803_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1054_1218a9db12), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e = False
def fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e, unit_73e301235121, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e = True
    try:
        value_3 = local_t2p_l151_9fc4f6207a_1
        value_4 = local_t2p_l151_9fc4f6207a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_3, "@t2:async:1052:1081:objectPattern", value_6, True)
        value_8 = local_t2p_l151_9fc4f6207a_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_8, "@t2:async:1052:1081:excludedKeys", True)
        value_10 = local_t2p_l151_9fc4f6207a_1
        value_11 = local_t2p_l150_e87f8ce08f_0
        value_12 = _Cell(value_11)
        def value_13(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625(state, capture0, _Cell(argument1))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                return value_13(value_15)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1054_f245fea625), (state, capture0,))
        value_16 = value_13(value_12)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f = False
def fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, _by_value=False) -> None:
    "Generated function: fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f = True
    try:
        value_3 = local_t2p_l153_32630c5be0_1
        value_4 = local_t2p_l153_32630c5be0_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:1052:1081:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l153_32630c5be0_1
        value_8 = local_t2p_l152_3241db987f_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1052_635bf9087e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c = False
def fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c"
    if not _by_value:
        local_t2p_l154_d6377fcd0c_0 = local_t2p_l154_d6377fcd0c_0._value if not local_t2p_l154_d6377fcd0c_0._state else local_t2p_l154_d6377fcd0c_0.get()
        local_t2p_l155_a896252f35_1 = local_t2p_l155_a896252f35_1._value if not local_t2p_l155_a896252f35_1._state else local_t2p_l155_a896252f35_1.get()
        local_t2p_l156_cfe87aebb9_2 = local_t2p_l156_cfe87aebb9_2._value if not local_t2p_l156_cfe87aebb9_2._state else local_t2p_l156_cfe87aebb9_2.get()
    global _linked_fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_web_src_main_ts_t2p_async_arrow_104_e48a9ea63c = True
    try:
        value_4 = local_t2p_l155_a896252f35_1
        value_5 = local_t2p_l156_cfe87aebb9_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l157_50fb04dc1b_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l157_50fb04dc1b_6
                value_11 = local_t2p_l156_cfe87aebb9_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:1052:1081:parameterInput", value_12, True)
                value_14 = local_t2p_l157_50fb04dc1b_6
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, "injections_1054", "injections", True, True)
                value_16 = local_t2p_l157_50fb04dc1b_6
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_16, "streamBaseUrl_1066", "streamBaseUrl", True, True)
                value_18 = local_t2p_l157_50fb04dc1b_6
                value_19 = local_t2p_l154_d6377fcd0c_0
                value_20 = _Cell(value_19)
                def value_21(capture0):
                    def invoke(argument1):
                        return fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f(state, capture0, _Cell(argument1))
                    def clone():
                        value_22 = capture0._value if not capture0._state else capture0.get()
                        value_23 = _Cell(value_22)
                        return value_21(value_23)
                    return _Function(fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_async_1045_1052_b4747bca7f), (state, capture0,))
                value_24 = value_21(value_20)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_18, value_24, True)
                raise _Return(value_25)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l158_d72a5b5a82_25 = _Cell(value_9.value)
                    value_27 = local_t2p_l157_50fb04dc1b_6
                    value_28 = local_t2p_l158_d72a5b5a82_25._value if not local_t2p_l158_d72a5b5a82_25._state else local_t2p_l158_d72a5b5a82_25.get()
                    value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_27, value_28, True)
                    value_30 = local_t2p_l157_50fb04dc1b_6
                    value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_30, True)
                    raise _Return(value_31)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d = False
def fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3, local_t2p_l163_2b47db7f96_4, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
        local_t2p_l163_2b47db7f96_4 = local_t2p_l163_2b47db7f96_4._value if not local_t2p_l163_2b47db7f96_4._state else local_t2p_l163_2b47db7f96_4.get()
    global _linked_fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d = True
    try:
        value_6 = local_t2p_l159_6525af1b89_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l164_eedf7b2887_7 = value_7
        value_9 = local_t2p_l164_eedf7b2887_7
        value_10 = "reject"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l165_e9f40e69ab_12 = value_12
        value_14 = local_t2p_l164_eedf7b2887_7
        value_15 = local_t2p_l165_e9f40e69ab_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l166_17780fbaaa_16 = value_16
        value_18 = local_t2p_l166_17780fbaaa_16
        value_19 = local_t2p_l164_eedf7b2887_7
        value_20 = local_t2p_l165_e9f40e69ab_12
        value_21 = local_t2p_l163_2b47db7f96_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l167_539316a31d_23 = _Cell(value_23)
        value_25 = local_t2p_l167_539316a31d_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb = False
def fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb(state, local_t2p_l168_b0cb593167_0, local_t2p_l169_cfb1510321_1, local_t2p_l170_ee05324780_2, local_t2p_l171_a234491217_3, local_t2p_l172_329f1406cf_4, _by_value=False):
    "Generated function: fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb"
    if not _by_value:
        local_t2p_l168_b0cb593167_0 = local_t2p_l168_b0cb593167_0._value if not local_t2p_l168_b0cb593167_0._state else local_t2p_l168_b0cb593167_0.get()
        local_t2p_l169_cfb1510321_1 = local_t2p_l169_cfb1510321_1._value if not local_t2p_l169_cfb1510321_1._state else local_t2p_l169_cfb1510321_1.get()
        local_t2p_l170_ee05324780_2 = local_t2p_l170_ee05324780_2._value if not local_t2p_l170_ee05324780_2._state else local_t2p_l170_ee05324780_2.get()
        local_t2p_l172_329f1406cf_4 = local_t2p_l172_329f1406cf_4._value if not local_t2p_l172_329f1406cf_4._state else local_t2p_l172_329f1406cf_4.get()
    global _linked_fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb, unit_51fda80c043a
    if not _linked_fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_apps_web_src_main_ts_t2p_call_1655____907c47a9eb = True
    try:
        value_6 = local_t2p_l168_b0cb593167_0
        value_7 = local_t2p_l172_329f1406cf_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l169_cfb1510321_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l170_ee05324780_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l172_329f1406cf_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_apps_web_src_main_ts_t2p_fn_1655____7162e3fe2d(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_apps_web_src_main_ts_t2p_module_referenc_e08ab2a848(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_referenc_e08ab2a848"
    _leaf_result = None
    value_1 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_apps_web_src_main_ts__initialization_____1a51b694f5 = False
def fn_apps_web_src_main_ts__initialization_____1a51b694f5(state) -> None:
    "Generated function: fn_apps_web_src_main_ts__initialization_____1a51b694f5"
    global _linked_fn_apps_web_src_main_ts__initialization_____1a51b694f5, unit_0657afd1c2b2, unit_2224c8218ad9, unit_5874ec16c5f1, unit_5f1acd6a945c, unit_7632f6a8b5c5, unit_8dcae54a4582, unit_91049fe1db08, unit_93f291315193, unit_9d44f8c88401, unit_a129759e5133, unit_a3318a38934e, unit_a33bea6812e1, unit_a5a199899fda, unit_b534c5afe96c, unit_d8d0bbb06088, unit_fa6768f26563, unit_fb9171952b47, unit_ff6c52e2c129
    if not _linked_fn_apps_web_src_main_ts__initialization_____1a51b694f5:
        from harness._translated.units.apps.web.bootstrap import boot_3_theme_6afbff5f4e as unit_0657afd1c2b2
        from harness._translated.units.apps.web.bootstrap import chunk_react_54f301d2cb as unit_2224c8218ad9
        from harness._translated.units.apps.web.assets import author_sheet as unit_5874ec16c5f1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap import boot_1_script_src_3ee88ba89b as unit_7632f6a8b5c5
        from harness._translated.units.apps.web.bootstrap import chunk_rolldown_runtime_0d2841b8bd as unit_8dcae54a4582
        from harness._translated.units.apps.web.bootstrap import boot_0_script_4a730e9bb1 as unit_91049fe1db08
        from harness._translated.units.apps.web.bootstrap import chunk_react_dom_client_9b75e67564 as unit_93f291315193
        from harness._translated.units.apps.web.bootstrap import chunk_react_jsx_runtime_7b4a276978 as unit_9d44f8c88401
        from harness._translated.units.apps.web.bootstrap import resource_0_db51a99638 as unit_a129759e5133
        from harness._translated.units.apps.web.bootstrap import chunk_react_dom_dc2549af8c as unit_a3318a38934e
        from harness._translated.units.apps.web.bootstrap import boot_4_ready_94dfbc5bf6 as unit_a33bea6812e1
        from harness._translated.units.apps.web.assets import index_theme as unit_a5a199899fda
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap import boot_2_global_5cd367c43e as unit_fb9171952b47
        from harness._translated.units.apps.web.bootstrap import chunk_react_virtual_5c519111aa as unit_ff6c52e2c129
        _linked_fn_apps_web_src_main_ts__initialization_____1a51b694f5 = True
    try:
        value_1 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94(state)
            def clone():
                return value_2()
            return _Function(fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_dependen_6f0d19cd94), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13(state)
            def clone():
                return value_4()
            return _Function(fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_body____3321d5ab13), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0(state)
            def clone():
                return value_8()
            return _Function(fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_exports__f9ec527eb0), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7(state)
            def clone():
                return value_10()
            return _Function(fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7, invoke, clone, state._function_code(fn_apps_web_src_main_ts_t2p_module_imports__3f136f0bb7), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "apps/web/src/main.ts", True)
        value_15 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = state.global_boot_0_script_mjs_t2p_module_record____49802d15f5
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233(state, value_15, value_16, True)
        value_18 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = state.global_boot_1_script_src_mjs_t2p_module_record__9ead9488b2
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233(state, value_18, value_19, True)
        value_21 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = state.global_boot_2_global_mjs_t2p_module_record____c63ab7a6f5
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233(state, value_21, value_22, True)
        value_24 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = state.global_boot_3_theme_mjs_t2p_module_record____b70b57dd38
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233(state, value_24, value_25, True)
        value_27 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddIn_c14643a233(state, value_27, value_28, True)
        value_30 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = state.global_resource_0_mjs_t2p_module_record____0362386b04
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, value_30, value_31, "plugins/??@deepseek-ai/dsh-typert-registry/client.js,@deepseek-ai/dsh-api-gateway/client.js,@deepseek-ai/dsh-api-remote-access/client.js,@deepseek-ai/dsh-client-ui-context-menu/client.js,@deepseek-ai/dsh-api-session-controller/client.js,@deepseek-ai/dsh-api-workspace-controller/client.js,@deepseek-ai/dsh-client-script-realm/client.js,@deepseek-ai/dsh-client-script-realm-iframe/client.js,@deepseek-ai/dsh-client-connection/client.js,@deepseek-ai/dsh-client-file-upload/client.js,@deepseek-ai/dsh-api-remotes/client.js,@deepseek-ai/dsh-client-ui-theme/client.js,@deepseek-ai/dsh-client-locale/client.js,@deepseek-ai/dsh-client-shortcuts/client.js,@deepseek-ai/dsh-client-ui-layout/client.js,@deepseek-ai/dsh-client-ui-responsive/client.js,@deepseek-ai/dsh-client-ui-react/client.js,@deepseek-ai/dsh-client-ui-slots/client.js,@deepseek-ai/dsh-client-ui-primitives/client.js,@deepseek-ai/dsh-client-ui-dockkit/client.js,@deepseek-ai/dsh-client-ui-renderer/client.js,@deepseek-ai/dsh-client-ui-session/client.js,@deepseek-ai/dsh-client-ui-session-status/client.js,@deepseek-ai/dsh-client-resources/client.js,@deepseek-ai/dsh-client-ui-sidebar-right/client.js,@deepseek-ai/dsh-client-ui-settings/client.js,@deepseek-ai/dsh-client-ui-settings-models/client.js,@deepseek-ai/dsh-client-ui-conversation/client.js,@deepseek-ai/dsh-client-ui-chat/client.js,@deepseek-ai/dsh-client-ui-file-drag/client.js,@deepseek-ai/dsh-client-ui-workspace/client.js&rev=3e2d3ef8e203", True)
        value_33 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = state.global_chunk_react_dom_client_mjs_t2p_module_re_9500d5cf32
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, value_33, value_34, "plugins/@deepseek-ai/dsh-client-ui-react/client.react-dom-client.js?rev=49a7b8adf6be", True)
        value_36 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = state.global_chunk_react_dom_mjs_t2p_module_record____3258dc0eec
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, value_36, value_37, "plugins/@deepseek-ai/dsh-client-ui-react/client.react-dom.js?rev=49a7b8adf6be", True)
        value_39 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = state.global_chunk_react_jsx_runtime_mjs_t2p_module_r_fc30033395
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, value_39, value_40, "plugins/@deepseek-ai/dsh-client-ui-react/client.react-jsx-runtime.js?rev=49a7b8adf6be", True)
        value_42 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = state.global_chunk_react_virtual_mjs_t2p_module_recor_3eebd3e669
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, value_42, value_43, "plugins/@deepseek-ai/dsh-client-ui-react/client.react-virtual.js?rev=49a7b8adf6be", True)
        value_45 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, value_45, value_46, "plugins/@deepseek-ai/dsh-client-ui-react/client.react.js?rev=49a7b8adf6be", True)
        value_48 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = state.global_chunk_rolldown_runtime_mjs_t2p_module_re_6a8e582557
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddSc_db551bf018(state, value_48, value_49, "plugins/@deepseek-ai/dsh-client-ui-react/client.rolldown-runtime.js?rev=49a7b8adf6be", True)
        value_51 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = unit_a5a199899fda.fn_t2p_css_data_339b1e8c3cbff8f425c4c3e447b_7faa44d7f9(state)
        value_53 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddAu_fd6033da26(state, value_51, value_52, True)
        value_54 = state.global_apps_web_src_main_ts_t2p_module_record___0f132388c7
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = unit_5874ec16c5f1.fn_t2p_css_data_3f79458da7c85d8b80517db247f_60d8f44222(state)
        value_56 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAddAu_fd6033da26(state, value_54, value_55, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_desktop_389___initi_045c2640be = False
def fn_apps_web_src_main_ts_desktop_389___initi_045c2640be(state):
    "Generated function: fn_apps_web_src_main_ts_desktop_389___initi_045c2640be"
    global _linked_fn_apps_web_src_main_ts_desktop_389___initi_045c2640be, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_desktop_389___initi_045c2640be:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_desktop_389___initi_045c2640be = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desktop", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b = False
def fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b(state):
    "Generated function: fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b"
    global _linked_fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_reportFailure_454___88ce4ec52b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "reportFailure", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a = False
def fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a(state):
    "Generated function: fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a"
    global _linked_fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a, unit_fa6768f26563
    if not _linked_fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_web_src_main_ts_t2p_module_record___94f8d4fe4a = True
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

def fn_apps_web_src_main_ts__initialization_cel_8f56683f8b(state) -> None:
    "Generated function: fn_apps_web_src_main_ts__initialization_cel_8f56683f8b"
    try:
        value_1 = fn_apps_web_src_main_ts__initialization_____1a51b694f5(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
