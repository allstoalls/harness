# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5b34980fe = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b5b34980fe(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b5b34980fe"
    if not _by_value:
        local_t2p_l237_c486ecb3d7_3 = local_t2p_l237_c486ecb3d7_3._value if not local_t2p_l237_c486ecb3d7_3._state else local_t2p_l237_c486ecb3d7_3.get()
        local_t2p_l238_82cc8a8f4f_4 = local_t2p_l238_82cc8a8f4f_4._value if not local_t2p_l238_82cc8a8f4f_4._state else local_t2p_l238_82cc8a8f4f_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5b34980fe, unit_014911dcc996, unit_232313f05355, unit_36bf0d881db7, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9efdf695ef3d, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5b34980fe:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b5b34980fe = True
    try:
        value_6 = local_t2p_l238_82cc8a8f4f_4
        local_t2p_l239_4a1fc9c484_6 = value_6
        value_8 = local_t2p_l239_4a1fc9c484_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = False
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
            value_11 = value_13
        else:
            value_14 = local_t2p_l239_4a1fc9c484_6
            value_11 = value_14
        value_15 = value_11
        local_t2p_l240_b2de68daa3_15 = value_15
        def value_17():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_17()
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8), (state, ))
        value_18 = value_17()
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6486", "isFrozen", 1.0, "", True, True, value_18, True)
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = local_t2p_l237_c486ecb3d7_3
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l241_ea025e53d8_23 = _Cell(value_23)
        value_25 = local_t2p_l241_ea025e53d8_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_26, "isFrozen", True, True)
        local_t2p_l242_b6edf2537f_27 = _Cell(value_27)
        while True:
            value_29 = True
            if not value_29:
                break
            try:
                value_30 = local_t2p_l242_b6edf2537f_27._value if not local_t2p_l242_b6edf2537f_27._state else local_t2p_l242_b6edf2537f_27.get()
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
                value_32 = not (value_31)
                if value_32:
                    def value_33():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_33()
                        return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
                    value_34 = value_33()
                    value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_34, True)
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_37 = local_t2p_l237_c486ecb3d7_3
                    value_38 = _Cell(value_37)
                    value_39 = _Vector([value_38], 1)
                    local_t2p_l243_ca8ea9adc4_39 = _Cell(value_39)
                    value_41 = local_t2p_l243_ca8ea9adc4_39
                    value_42 = value_41
                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_35, value_36, value_42, "isDraft", True, True)
                    local_t2p_l242_b6edf2537f_27._value = value_43
                    local_t2p_l242_b6edf2537f_27._state = 0
                else:
                    raise _Break()
                value_44 = local_t2p_l242_b6edf2537f_27._value if not local_t2p_l242_b6edf2537f_27._state else local_t2p_l242_b6edf2537f_27.get()
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
                value_46 = not (value_45)
                if value_46:
                    def value_47():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_47()
                        return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
                    value_48 = value_47()
                    value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_48, True)
                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_51 = local_t2p_l237_c486ecb3d7_3
                    value_52 = _Cell(value_51)
                    value_53 = _Vector([value_52], 1)
                    local_t2p_l244_a1c0e986e2_53 = _Cell(value_53)
                    value_55 = local_t2p_l244_a1c0e986e2_53
                    value_56 = value_55
                    value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_56, "isDraftable", True, True)
                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
                    value_59 = not (value_58)
                    value_60 = value_59
                    value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                    local_t2p_l242_b6edf2537f_27._value = value_61
                    local_t2p_l242_b6edf2537f_27._state = 0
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
        value_62 = local_t2p_l242_b6edf2537f_27._value if not local_t2p_l242_b6edf2537f_27._state else local_t2p_l242_b6edf2537f_27.get()
        value_63 = value_62
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_65 = local_t2p_l237_c486ecb3d7_3
            return value_65
        else:
            pass
        def value_66():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_66()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
        value_67 = value_66()
        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701", "getArchtype", 1.0, "", True, True, value_67, True)
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_70 = local_t2p_l237_c486ecb3d7_3
        value_71 = _Cell(value_70)
        value_72 = _Vector([value_71], 1)
        local_t2p_l245_2dbae27358_72 = _Cell(value_72)
        value_74 = local_t2p_l245_2dbae27358_72
        value_75 = value_74
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_68, value_69, value_75, "getArchtype", True, True)
        value_77 = 1.0
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
        value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_76, value_78, "Gt", True)
        value_80 = value_79
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
        if value_82:
            value_83 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l246_0cb76d6b74_83 = value_83
            value_85 = local_t2p_l246_0cb76d6b74_83
            value_86 = "defineProperties"
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
            value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_85, value_87, True)
            local_t2p_l247_8ba40fafca_88 = value_88
            value_90 = local_t2p_l246_0cb76d6b74_83
            value_91 = local_t2p_l247_8ba40fafca_88
            value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_90, value_91, True)
            local_t2p_l248_babe08786a_92 = value_92
            value_94 = local_t2p_l248_babe08786a_92
            value_95 = local_t2p_l246_0cb76d6b74_83
            value_96 = local_t2p_l247_8ba40fafca_88
            value_97 = local_t2p_l237_c486ecb3d7_3
            value_98 = _Cell(value_97)
            value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l249_fdaedc4341_99 = value_99
            value_101 = local_t2p_l249_fdaedc4341_99
            value_102 = state.global____npm_cache_packages_77ff974cddf37ce0f2_1d0b73d8d1
            value_102 = value_102._value if not value_102._state else value_102.get()
            value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_102, "dontMutateMethodOverride", True)
            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_101, "set", value_103, True)
            value_105 = local_t2p_l249_fdaedc4341_99
            value_106 = state.global____npm_cache_packages_77ff974cddf37ce0f2_1d0b73d8d1
            value_106 = value_106._value if not value_106._state else value_106.get()
            value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_106, "dontMutateMethodOverride", True)
            value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_105, "add", value_107, True)
            value_109 = local_t2p_l249_fdaedc4341_99
            value_110 = state.global____npm_cache_packages_77ff974cddf37ce0f2_1d0b73d8d1
            value_110 = value_110._value if not value_110._state else value_110.get()
            value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_110, "dontMutateMethodOverride", True)
            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_109, "clear", value_111, True)
            value_113 = local_t2p_l249_fdaedc4341_99
            value_114 = state.global____npm_cache_packages_77ff974cddf37ce0f2_1d0b73d8d1
            value_114 = value_114._value if not value_114._state else value_114.get()
            value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_114, "dontMutateMethodOverride", True)
            value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, "delete", value_115, True)
            value_117 = local_t2p_l249_fdaedc4341_99
            value_118 = value_117
            value_119 = _Cell(value_118)
            value_120 = _Vector([value_98, value_119], 2)
            local_t2p_l250_56655f14ae_120 = _Cell(value_120)
            value_122 = local_t2p_l250_56655f14ae_120
            value_123 = value_122
            value_124 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_94, value_95, value_96, value_123, True)
            value_125 = value_124
        else:
            pass
        value_126 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l251_ee109d0e5e_126 = value_126
        value_128 = local_t2p_l251_ee109d0e5e_126
        value_129 = "freeze"
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_128, value_130, True)
        local_t2p_l252_8ef0626be3_131 = value_131
        value_133 = local_t2p_l251_ee109d0e5e_126
        value_134 = local_t2p_l252_8ef0626be3_131
        value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_133, value_134, True)
        local_t2p_l253_976a7ba71d_135 = value_135
        value_137 = local_t2p_l253_976a7ba71d_135
        value_138 = local_t2p_l251_ee109d0e5e_126
        value_139 = local_t2p_l252_8ef0626be3_131
        value_140 = local_t2p_l237_c486ecb3d7_3
        value_141 = _Cell(value_140)
        value_142 = _Vector([value_141], 1)
        local_t2p_l254_9eb1c5a67d_142 = _Cell(value_142)
        value_144 = local_t2p_l254_9eb1c5a67d_142
        value_145 = value_144
        value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_137, value_138, value_139, value_145, True)
        value_147 = value_146
        value_148 = local_t2p_l240_b2de68daa3_15
        value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
        if value_149:
            value_150 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l255_f3b5395029_150 = value_150
            value_152 = local_t2p_l255_f3b5395029_150
            value_153 = "values"
            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
            value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_152, value_154, True)
            local_t2p_l256_f6bd75e590_155 = value_155
            value_157 = local_t2p_l255_f3b5395029_150
            value_158 = local_t2p_l256_f6bd75e590_155
            value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_157, value_158, True)
            local_t2p_l257_5f50f1db47_159 = value_159
            value_161 = local_t2p_l257_5f50f1db47_159
            value_162 = local_t2p_l255_f3b5395029_150
            value_163 = local_t2p_l256_f6bd75e590_155
            value_164 = local_t2p_l237_c486ecb3d7_3
            value_165 = _Cell(value_164)
            value_166 = _Vector([value_165], 1)
            local_t2p_l258_e93f55970c_166 = _Cell(value_166)
            value_168 = local_t2p_l258_e93f55970c_166
            value_169 = value_168
            value_170 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_161, value_162, value_163, value_169, True)
            value_171 = value_170
            local_t2p_l259_a965fa378c_171 = value_171
            value_173 = local_t2p_l259_a965fa378c_171
            value_174 = "forEach"
            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
            value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_173, value_175, True)
            local_t2p_l260_14554628c3_176 = value_176
            value_178 = local_t2p_l259_a965fa378c_171
            value_179 = local_t2p_l260_14554628c3_176
            value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_178, value_179, True)
            local_t2p_l261_2cf8e99793_180 = value_180
            value_182 = local_t2p_l261_2cf8e99793_180
            value_183 = local_t2p_l259_a965fa378c_171
            value_184 = local_t2p_l260_14554628c3_176
            def value_185():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_185()
                return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_b4d3f95cb0), (state, ))
            value_186 = value_185()
            value_187 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_186, True)
            value_188 = _Cell(value_187)
            value_189 = _Vector([value_188], 1)
            local_t2p_l262_1a84a42345_189 = _Cell(value_189)
            value_191 = local_t2p_l262_1a84a42345_189
            value_192 = value_191
            value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_182, value_183, value_184, value_192, True)
            value_194 = value_193
        else:
            pass
        value_195 = local_t2p_l237_c486ecb3d7_3
        return value_195
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_196
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3803c300d2 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3803c300d2(state, local_t2p_l300_5837fcac6d_0, local_t2p_l301_ffbfeb1fe0_1, local_t2p_l302_10e8864d93_2, local_t2p_l303_3e82642130_3, local_t2p_l304_f7bf752b09_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3803c300d2"
    if not _by_value:
        local_t2p_l303_3e82642130_3 = local_t2p_l303_3e82642130_3._value if not local_t2p_l303_3e82642130_3._state else local_t2p_l303_3e82642130_3.get()
        local_t2p_l304_f7bf752b09_4 = local_t2p_l304_f7bf752b09_4._value if not local_t2p_l304_f7bf752b09_4._state else local_t2p_l304_f7bf752b09_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3803c300d2, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c3722fe670d9, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3803c300d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3803c300d2 = True
    try:
        value_6 = local_t2p_l304_f7bf752b09_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            def value_8():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_8()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
            value_9 = value_8()
            value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651", "getPlugin", 1.0, "", True, True, value_9, True)
            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_12 = "Patches"
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            value_14 = _Cell(value_13)
            value_15 = _Vector([value_14], 1)
            local_t2p_l305_b60955803d_15 = _Cell(value_15)
            value_17 = local_t2p_l305_b60955803d_15
            value_18 = value_17
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_18, "getPlugin", True, True)
            value_20 = local_t2p_l303_3e82642130_3
            local_t2p_l306_e215249c92_20 = value_20
            value_22 = "patches_"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            local_t2p_l307_165bfd6498_23 = value_23
            value_25 = _Vector([], 0)
            local_t2p_l308_3e54626ab3_25 = _Cell(value_25)
            value_27 = local_t2p_l308_3e54626ab3_25
            value_28 = value_27
            value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_28, True)
            local_t2p_l309_1a90556cb8_29 = value_29
            value_31 = local_t2p_l306_e215249c92_20
            value_32 = local_t2p_l307_165bfd6498_23
            value_33 = local_t2p_l309_1a90556cb8_29
            value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_31, value_32, value_33, True, True)
            value_35 = local_t2p_l309_1a90556cb8_29
            value_36 = value_35
            value_37 = value_36
            value_38 = local_t2p_l303_3e82642130_3
            local_t2p_l310_3975a271aa_38 = value_38
            value_40 = "inversePatches_"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            local_t2p_l311_53ad2dc0e0_41 = value_41
            value_43 = _Vector([], 0)
            local_t2p_l312_ab6f8b126c_43 = _Cell(value_43)
            value_45 = local_t2p_l312_ab6f8b126c_43
            value_46 = value_45
            value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_46, True)
            local_t2p_l313_f74b5ddcdd_47 = value_47
            value_49 = local_t2p_l310_3975a271aa_38
            value_50 = local_t2p_l311_53ad2dc0e0_41
            value_51 = local_t2p_l313_f74b5ddcdd_47
            value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_49, value_50, value_51, True, True)
            value_53 = local_t2p_l313_f74b5ddcdd_47
            value_54 = value_53
            value_55 = value_54
            value_56 = local_t2p_l303_3e82642130_3
            local_t2p_l314_1c638b37ab_56 = value_56
            value_58 = "patchListener_"
            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
            local_t2p_l315_124c45f2b1_59 = value_59
            value_61 = local_t2p_l304_f7bf752b09_4
            local_t2p_l316_152145f1e3_61 = value_61
            value_63 = local_t2p_l314_1c638b37ab_56
            value_64 = local_t2p_l315_124c45f2b1_59
            value_65 = local_t2p_l316_152145f1e3_61
            value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_63, value_64, value_65, True, True)
            value_67 = local_t2p_l316_152145f1e3_61
            value_68 = value_67
            value_69 = value_68
        else:
            pass
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_857c5e2a81 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_857c5e2a81(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2, local_t2p_l488_78b76163f2_3, local_t2p_l489_42336b02b8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_857c5e2a81"
    if not _by_value:
        local_t2p_l488_78b76163f2_3 = local_t2p_l488_78b76163f2_3._value if not local_t2p_l488_78b76163f2_3._state else local_t2p_l488_78b76163f2_3.get()
        local_t2p_l489_42336b02b8_4 = local_t2p_l489_42336b02b8_4._value if not local_t2p_l489_42336b02b8_4._state else local_t2p_l489_42336b02b8_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_857c5e2a81, unit_014911dcc996, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_609a8d483fcd, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_857c5e2a81:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_857c5e2a81 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isArray", False, True)
        local_t2p_l490_58e23165ad_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l491_126243e8fb_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "target", True, True)
        local_t2p_l492_e3178678e3_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "traps", True, True)
        local_t2p_l493_fa8f39ed4f_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "revoke", False, True)
        local_t2p_l494_ab787e6efb_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proxy", False, True)
        local_t2p_l495_67f356c5ec_16 = value_16
        value_18 = local_t2p_l490_58e23165ad_6
        value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l496_5b2a6fdfe1_19 = value_19
        value_21 = local_t2p_l496_5b2a6fdfe1_19
        value_22 = "isArray"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l497_ae6655a79d_24 = value_24
        value_26 = local_t2p_l496_5b2a6fdfe1_19
        value_27 = local_t2p_l497_ae6655a79d_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l498_469f77a78e_28 = value_28
        value_30 = local_t2p_l498_469f77a78e_28
        value_31 = local_t2p_l496_5b2a6fdfe1_19
        value_32 = local_t2p_l497_ae6655a79d_24
        value_33 = local_t2p_l488_78b76163f2_3
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l499_e1383f4d52_35 = _Cell(value_35)
        value_37 = local_t2p_l499_e1383f4d52_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_40, True)
        value_42 = local_t2p_l491_126243e8fb_8
        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l500_93817ce5d7_43 = value_43
        value_45 = local_t2p_l500_93817ce5d7_43
        value_46 = local_t2p_l490_58e23165ad_6
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_50 = 1.0
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
            value_49 = value_51
        else:
            value_52 = 0.0
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_52,))
            value_49 = value_53
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_45, "type_", value_49, True)
        value_55 = local_t2p_l500_93817ce5d7_43
        value_56 = local_t2p_l489_42336b02b8_4
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
        if value_57:
            value_59 = local_t2p_l489_42336b02b8_4
            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "scope_", True)
            value_58 = value_60
        else:
            def value_61():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_61()
                return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6), (state, ))
            value_62 = value_61()
            value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6942", "getCurrentScope", 0.0, "", True, True, value_62, True)
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_65 = _Vector([], 0)
            local_t2p_l501_1fb8749e80_65 = _Cell(value_65)
            value_67 = local_t2p_l501_1fb8749e80_65
            value_68 = value_67
            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_63, value_64, value_68, "getCurrentScope", True, True)
            value_58 = value_69
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_55, "scope_", value_58, True)
        value_71 = local_t2p_l500_93817ce5d7_43
        value_72 = False
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, "modified_", value_73, True)
        value_75 = local_t2p_l500_93817ce5d7_43
        value_76 = False
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
        value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_75, "finalized_", value_77, True)
        value_79 = local_t2p_l500_93817ce5d7_43
        value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l502_99e128b1e4_80 = value_80
        value_82 = local_t2p_l502_99e128b1e4_80
        value_83 = value_82
        value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_79, "assigned_", value_83, True)
        value_85 = local_t2p_l500_93817ce5d7_43
        value_86 = local_t2p_l489_42336b02b8_4
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_85, "parent_", value_86, True)
        value_88 = local_t2p_l500_93817ce5d7_43
        value_89 = local_t2p_l488_78b76163f2_3
        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, "base_", value_89, True)
        value_91 = local_t2p_l500_93817ce5d7_43
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_91, "draft_", value_92, True)
        value_94 = local_t2p_l500_93817ce5d7_43
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_94, "copy_", value_95, True)
        value_97 = local_t2p_l500_93817ce5d7_43
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_97, "revoke_", value_98, True)
        value_100 = local_t2p_l500_93817ce5d7_43
        value_101 = False
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_100, "isManual_", value_102, True)
        value_104 = local_t2p_l500_93817ce5d7_43
        value_105 = value_104
        value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_105, True)
        value_107 = local_t2p_l492_e3178678e3_10
        value_108 = local_t2p_l491_126243e8fb_8
        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
        value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_109, True)
        value_111 = local_t2p_l493_fa8f39ed4f_12
        value_112 = state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe
        value_112 = value_112._value if not value_112._state else value_112.get()
        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_112, "objectTraps", True)
        value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_111, value_113, True)
        value_115 = local_t2p_l490_58e23165ad_6
        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_116, True)
        if value_117:
            value_118 = local_t2p_l491_126243e8fb_8
            value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
            value_120 = _Cell(value_119)
            value_121 = _Vector([value_120], 1)
            local_t2p_l503_ed16e6bea3_121 = _Cell(value_121)
            value_123 = local_t2p_l503_ed16e6bea3_121
            value_124 = value_123
            value_125 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_124, True)
            local_t2p_l504_6040cb87d3_125 = value_125
            value_127 = local_t2p_l492_e3178678e3_10
            value_128 = local_t2p_l504_6040cb87d3_125
            value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_127, value_128, True)
            value_130 = local_t2p_l504_6040cb87d3_125
            value_131 = value_130
            value_132 = value_131
            value_133 = state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d
            value_133 = value_133._value if not value_133._state else value_133.get()
            value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_133, "arrayTraps", True)
            local_t2p_l505_c54c4e8bce_134 = value_134
            value_136 = local_t2p_l493_fa8f39ed4f_12
            value_137 = local_t2p_l505_c54c4e8bce_134
            value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_136, value_137, True)
            value_139 = local_t2p_l505_c54c4e8bce_134
            value_140 = value_139
            value_141 = value_140
        else:
            pass
        value_142 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Proxy", True, True)
        local_t2p_l506_edb8dfdf9f_142 = value_142
        value_144 = local_t2p_l506_edb8dfdf9f_142
        value_145 = "revocable"
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
        value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_144, value_146, True)
        local_t2p_l507_974132fc1e_147 = value_147
        value_149 = local_t2p_l506_edb8dfdf9f_142
        value_150 = local_t2p_l507_974132fc1e_147
        value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_149, value_150, True)
        local_t2p_l508_c00033ee7a_151 = value_151
        value_153 = local_t2p_l508_c00033ee7a_151
        value_154 = local_t2p_l506_edb8dfdf9f_142
        value_155 = local_t2p_l507_974132fc1e_147
        value_156 = local_t2p_l492_e3178678e3_10
        value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156, True)
        value_158 = _Cell(value_157)
        value_159 = local_t2p_l493_fa8f39ed4f_12
        value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
        value_161 = _Cell(value_160)
        value_162 = _Vector([value_158, value_161], 2)
        local_t2p_l509_30ff9f5cf5_162 = _Cell(value_162)
        value_164 = local_t2p_l509_30ff9f5cf5_162
        value_165 = value_164
        value_166 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_153, value_154, value_155, value_165, True)
        value_167 = value_166
        value_168 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_167, True)
        local_t2p_l510_f728cb540b_168 = value_168
        value_170 = local_t2p_l494_ab787e6efb_14
        value_171 = local_t2p_l510_f728cb540b_168
        value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, "revoke", True)
        value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_170, value_172, True)
        value_174 = local_t2p_l495_67f356c5ec_16
        value_175 = local_t2p_l510_f728cb540b_168
        value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_175, "proxy", True)
        value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_174, value_176, True)
        value_178 = local_t2p_l491_126243e8fb_8
        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178, True)
        local_t2p_l511_fda375da5f_179 = value_179
        value_181 = "draft_"
        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
        local_t2p_l512_06d1e42187_182 = value_182
        value_184 = local_t2p_l495_67f356c5ec_16
        value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184, True)
        local_t2p_l513_e75f8ec5d5_185 = value_185
        value_187 = local_t2p_l511_fda375da5f_179
        value_188 = local_t2p_l512_06d1e42187_182
        value_189 = local_t2p_l513_e75f8ec5d5_185
        value_190 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_187, value_188, value_189, True, True)
        value_191 = local_t2p_l513_e75f8ec5d5_185
        value_192 = value_191
        value_193 = value_192
        value_194 = local_t2p_l491_126243e8fb_8
        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194, True)
        local_t2p_l514_a1b60fd3d9_195 = value_195
        value_197 = "revoke_"
        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
        local_t2p_l515_5a7553e71f_198 = value_198
        value_200 = local_t2p_l494_ab787e6efb_14
        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
        local_t2p_l516_ae30b01bc5_201 = value_201
        value_203 = local_t2p_l514_a1b60fd3d9_195
        value_204 = local_t2p_l515_5a7553e71f_198
        value_205 = local_t2p_l516_ae30b01bc5_201
        value_206 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_203, value_204, value_205, True, True)
        value_207 = local_t2p_l516_ae30b01bc5_201
        value_208 = value_207
        value_209 = value_208
        value_210 = local_t2p_l495_67f356c5ec_16
        value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210, True)
        return value_211
        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_212
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0f9a03197b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0f9a03197b(state, local_t2p_l532_691e756ac2_0, local_t2p_l533_ecda6dd5e5_1, local_t2p_l534_4bfc2a95c8_2, local_t2p_l535_ce7ac7303c_3, local_t2p_l536_9efe786c56_4, local_t2p_l537_b6bbef3564_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0f9a03197b"
    if not _by_value:
        local_t2p_l535_ce7ac7303c_3 = local_t2p_l535_ce7ac7303c_3._value if not local_t2p_l535_ce7ac7303c_3._state else local_t2p_l535_ce7ac7303c_3.get()
        local_t2p_l536_9efe786c56_4 = local_t2p_l536_9efe786c56_4._value if not local_t2p_l536_9efe786c56_4._state else local_t2p_l536_9efe786c56_4.get()
        local_t2p_l537_b6bbef3564_5 = local_t2p_l537_b6bbef3564_5._value if not local_t2p_l537_b6bbef3564_5._state else local_t2p_l537_b6bbef3564_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0f9a03197b, unit_29c5323b51b8, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0f9a03197b:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0f9a03197b = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
        local_t2p_l538_5b7157ca52_7 = value_7
        value_9 = local_t2p_l538_5b7157ca52_7
        def value_10():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_10()
            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_87a240c8e6), (state, ))
        value_11 = value_10()
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16465", "getDescriptorFromProto", 2.0, "", True, True, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l536_9efe786c56_4
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l537_b6bbef3564_5
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_15, value_17], 2)
        local_t2p_l539_8d81df9e6d_18 = _Cell(value_18)
        value_20 = local_t2p_l539_8d81df9e6d_18
        value_21 = value_20
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_21, "getDescriptorFromProto", True, True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_22, True)
        value_24 = local_t2p_l538_5b7157ca52_7
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_28 = local_t2p_l538_5b7157ca52_7
            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
            value_30 = "value"
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
            value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_29, value_31, True)
            value_33 = value_32
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
            if value_35:
                value_37 = local_t2p_l538_5b7157ca52_7
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "value", True)
                value_36 = value_39
            else:
                value_40 = local_t2p_l538_5b7157ca52_7
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "get", True)
                local_t2p_l540_bee0969299_42 = value_42
                value_44 = local_t2p_l540_bee0969299_42
                value_45 = value_44.tag
                value_46 = value_45 == 0
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l540_bee0969299_42
                    value_49 = value_48.tag
                    value_50 = value_49 == 1
                    value_47 = value_50
                if value_47:
                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_51 = value_52
                else:
                    value_53 = local_t2p_l540_bee0969299_42
                    local_t2p_l541_21c83f85b0_53 = value_53
                    value_55 = local_t2p_l541_21c83f85b0_53
                    value_56 = "call"
                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                    value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
                    local_t2p_l542_38d677de85_58 = value_58
                    value_60 = local_t2p_l541_21c83f85b0_53
                    value_61 = local_t2p_l542_38d677de85_58
                    value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
                    local_t2p_l543_2f6cc98940_62 = value_62
                    value_64 = local_t2p_l543_2f6cc98940_62
                    value_65 = local_t2p_l541_21c83f85b0_53
                    value_66 = local_t2p_l542_38d677de85_58
                    value_67 = local_t2p_l535_ce7ac7303c_3
                    value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "draft_", True)
                    value_69 = _Cell(value_68)
                    value_70 = _Vector([value_69], 1)
                    local_t2p_l544_4bfd037262_70 = _Cell(value_70)
                    value_72 = local_t2p_l544_4bfd037262_70
                    value_73 = value_72
                    value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_73, True)
                    value_75 = value_74
                    value_51 = value_75
                value_76 = value_51
                value_36 = value_76
            value_27 = value_36
        else:
            value_77 = 0.0
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_80 = value_79
            value_27 = value_80
        return value_27
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_81
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546, unit_014911dcc996, unit_232313f05355, unit_27d69b177c91, unit_3d0c4d3b503e, unit_51fda80c043a, unit_609a8d483fcd, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_92e2750ee2ae, unit_9cf40e83cb9a, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e12c1b0cf352, unit_e2be5241c219, unit_e3b8b841a18a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546 = True
    try:
        value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l674_d1ce2788bf_2 = value_2
        value_4 = local_t2p_l674_d1ce2788bf_2
        value_5 = "for"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_4, value_6, True)
        local_t2p_l675_4094721b58_7 = value_7
        value_9 = local_t2p_l674_d1ce2788bf_2
        value_10 = local_t2p_l675_4094721b58_7
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_9, value_10, True)
        local_t2p_l676_0cbaeab165_11 = value_11
        value_13 = local_t2p_l676_0cbaeab165_11
        value_14 = local_t2p_l674_d1ce2788bf_2
        value_15 = local_t2p_l675_4094721b58_7
        value_16 = "immer-nothing"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l677_94601467aa_19 = _Cell(value_19)
        value_21 = local_t2p_l677_94601467aa_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_22, True)
        value_24 = value_23
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1, value_24, True)
        value_26 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l678_6c87c6a3ff_27 = value_27
        value_29 = local_t2p_l678_6c87c6a3ff_27
        value_30 = "for"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l679_59386d15de_32 = value_32
        value_34 = local_t2p_l678_6c87c6a3ff_27
        value_35 = local_t2p_l679_59386d15de_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l680_60d4bff0cf_36 = value_36
        value_38 = local_t2p_l680_60d4bff0cf_36
        value_39 = local_t2p_l678_6c87c6a3ff_27
        value_40 = local_t2p_l679_59386d15de_32
        value_41 = "immer-draftable"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l681_68a5fc9c41_44 = _Cell(value_44)
        value_46 = local_t2p_l681_68a5fc9c41_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_47, True)
        value_49 = value_48
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_49, True)
        value_51 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l682_ba80ab6d2f_52 = value_52
        value_54 = local_t2p_l682_ba80ab6d2f_52
        value_55 = "for"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_54, value_56, True)
        local_t2p_l683_80b808841d_57 = value_57
        value_59 = local_t2p_l682_ba80ab6d2f_52
        value_60 = local_t2p_l683_80b808841d_57
        value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_59, value_60, True)
        local_t2p_l684_6b13b4dad6_61 = value_61
        value_63 = local_t2p_l684_6b13b4dad6_61
        value_64 = local_t2p_l682_ba80ab6d2f_52
        value_65 = local_t2p_l683_80b808841d_57
        value_66 = "immer-state"
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_68], 1)
        local_t2p_l685_bed57af6b0_69 = _Cell(value_69)
        value_71 = local_t2p_l685_bed57af6b0_69
        value_72 = value_71
        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_63, value_64, value_65, value_72, True)
        value_74 = value_73
        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_51, value_74, True)
        value_76 = state.global____npm_cache_packages_77ff974cddf37ce0f2_a478fc89a0
        value_76 = value_76._value if not value_76._state else value_76.get()
        value_77 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f
        value_77 = value_77._value if not value_77._state else value_77.get()
        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "NODE_ENV", True)
        value_79 = "production"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_78, value_80, True)
        value_82 = not (value_81)
        value_83 = value_82
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            def value_87():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_87()
                return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b), (state, ))
            value_88 = value_87()
            value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", True, True, value_88, True)
            value_90 = _Cell(value_89)
            def value_91():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_91()
                return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090), (state, ))
            value_92 = value_91()
            value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", True, True, value_92, True)
            value_94 = _Cell(value_93)
            value_95 = "This object has been frozen and should not be mutated"
            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
            value_97 = _Cell(value_96)
            def value_98():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_98()
                return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_2ad13b4e30), (state, ))
            value_99 = value_98()
            value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", True, True, value_99, True)
            value_101 = _Cell(value_100)
            value_102 = "An immer producer returned a new value *and* modified its draft. Either return a new value *or* modify the draft."
            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
            value_104 = _Cell(value_103)
            value_105 = "Immer forbids circular references"
            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
            value_107 = _Cell(value_106)
            value_108 = "The first or second argument to `produce` must be a function"
            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
            value_110 = _Cell(value_109)
            value_111 = "The third argument to `produce` must be a function or undefined"
            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
            value_113 = _Cell(value_112)
            value_114 = "First argument to `createDraft` must be a plain object, an array, or an immerable object"
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
            value_116 = _Cell(value_115)
            value_117 = "First argument to `finishDraft` must be a draft returned by `createDraft`"
            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
            value_119 = _Cell(value_118)
            def value_120():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_120()
                return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442), (state, ))
            value_121 = value_120()
            value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", True, True, value_121, True)
            value_123 = _Cell(value_122)
            value_124 = "Object.defineProperty() cannot be used on an Immer draft"
            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
            value_126 = _Cell(value_125)
            value_127 = "Object.setPrototypeOf() cannot be used on an Immer draft"
            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
            value_129 = _Cell(value_128)
            value_130 = "Immer only supports deleting array indices"
            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
            value_132 = _Cell(value_131)
            value_133 = "Immer only supports setting array indices and the 'length' property"
            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
            value_135 = _Cell(value_134)
            def value_136():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_136()
                return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_55b472d70b), (state, ))
            value_137 = value_136()
            value_138 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", True, True, value_137, True)
            value_139 = _Cell(value_138)
            value_140 = _Vector([value_90, value_94, value_97, value_101, value_104, value_107, value_110, value_113, value_116, value_119, value_123, value_126, value_129, value_132, value_135, value_139], 16)
            local_t2p_l686_92366ffb5a_140 = _Cell(value_140)
            value_142 = local_t2p_l686_92366ffb5a_140
            value_143 = value_142
            value_144 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_143, True)
            value_86 = value_144
        else:
            value_145 = _Vector([], 0)
            local_t2p_l687_bc56bf406b_145 = _Cell(value_145)
            value_147 = local_t2p_l687_bc56bf406b_145
            value_148 = value_147
            value_149 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_148, True)
            value_86 = value_149
        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_76, value_86, True)
        value_151 = state.global____npm_cache_packages_77ff974cddf37ce0f2_08252c2175
        value_151 = value_151._value if not value_151._state else value_151.get()
        value_152 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "getPrototypeOf", True)
        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_151, value_153, True)
        value_155 = state.global____npm_cache_packages_77ff974cddf37ce0f2_dad38cebab
        value_155 = value_155._value if not value_155._state else value_155.get()
        value_156 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_156, "prototype", True)
        value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_157, "constructor", True)
        local_t2p_l688_493fa9e565_158 = value_158
        value_160 = local_t2p_l688_493fa9e565_158
        value_161 = "toString"
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_160, value_162, True)
        local_t2p_l689_b1b645e8d3_163 = value_163
        value_165 = local_t2p_l688_493fa9e565_158
        value_166 = local_t2p_l689_b1b645e8d3_163
        value_167 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_165, value_166, True)
        local_t2p_l690_e5fb00f723_167 = value_167
        value_169 = local_t2p_l690_e5fb00f723_167
        value_170 = local_t2p_l688_493fa9e565_158
        value_171 = local_t2p_l689_b1b645e8d3_163
        value_172 = _Vector([], 0)
        local_t2p_l691_23161ab220_172 = _Cell(value_172)
        value_174 = local_t2p_l691_23161ab220_172
        value_175 = value_174
        value_176 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_169, value_170, value_171, value_175, True)
        value_177 = value_176
        value_178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_177, True)
        value_179 = value_178
        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
        value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_155, value_180, True)
        value_182 = state.global____npm_cache_packages_77ff974cddf37ce0f2_baa2ea0370
        value_182 = value_182._value if not value_182._state else value_182.get()
        value_183 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakMap", True, True)
        value_184 = _Vector([], 0)
        local_t2p_l692_134db50d7d_184 = _Cell(value_184)
        value_186 = local_t2p_l692_134db50d7d_184
        value_187 = value_186
        value_188 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_183, value_187, True)
        value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_182, value_188, True)
        value_190 = state.global____npm_cache_packages_77ff974cddf37ce0f2_1d0b73d8d1
        value_190 = value_190._value if not value_190._state else value_190.get()
        value_191 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l693_291882e2f9_191 = value_191
        value_193 = local_t2p_l693_291882e2f9_191
        def value_194():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_194()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_7a24155236), (state, ))
        value_195 = value_194()
        value_196 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6360", "dontMutateFrozenCollections", 0.0, "", True, True, value_195, True)
        value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_193, "value", value_196, True)
        value_198 = local_t2p_l693_291882e2f9_191
        value_199 = value_198
        value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_190, value_199, True)
        value_201 = state.global____npm_cache_packages_77ff974cddf37ce0f2_0ceb060b8a
        value_201 = value_201._value if not value_201._state else value_201.get()
        value_202 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l694_4663863b8a_202 = value_202
        value_204 = local_t2p_l694_4663863b8a_202
        value_205 = value_204
        value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_201, value_205, True)
        value_207 = state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe
        value_207 = value_207._value if not value_207._state else value_207.get()
        value_208 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l695_c036deef79_208 = value_208
        value_210 = local_t2p_l695_c036deef79_208
        def value_211():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_211()
            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_2d2169a39a), (state, ))
        value_212 = value_211()
        value_213 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 2.0, "", False, True, value_212, True)
        value_214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_210, "get", value_213, True)
        value_215 = local_t2p_l695_c036deef79_208
        def value_216():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_216()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ea90c7d5a3), (state, ))
        value_217 = value_216()
        value_218 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "has", 2.0, "", False, True, value_217, True)
        value_219 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_215, "has", value_218, True)
        value_220 = local_t2p_l695_c036deef79_208
        def value_221():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_221()
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d), (state, ))
        value_222 = value_221()
        value_223 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "ownKeys", 1.0, "", False, True, value_222, True)
        value_224 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_220, "ownKeys", value_223, True)
        value_225 = local_t2p_l695_c036deef79_208
        def value_226():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_226()
            return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_e823d7d62f), (state, ))
        value_227 = value_226()
        value_228 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 3.0, "", False, True, value_227, True)
        value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_225, "set", value_228, True)
        value_230 = local_t2p_l695_c036deef79_208
        def value_231():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_231()
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679), (state, ))
        value_232 = value_231()
        value_233 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "deleteProperty", 2.0, "", False, True, value_232, True)
        value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_230, "deleteProperty", value_233, True)
        value_235 = local_t2p_l695_c036deef79_208
        def value_236():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_236()
            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e), (state, ))
        value_237 = value_236()
        value_238 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getOwnPropertyDescriptor", 2.0, "", False, True, value_237, True)
        value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_235, "getOwnPropertyDescriptor", value_238, True)
        value_240 = local_t2p_l695_c036deef79_208
        def value_241():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_241()
            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_d6ee81650f), (state, ))
        value_242 = value_241()
        value_243 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "defineProperty", 0.0, "", False, True, value_242, True)
        value_244 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_240, "defineProperty", value_243, True)
        value_245 = local_t2p_l695_c036deef79_208
        def value_246():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_246()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_2199640767), (state, ))
        value_247 = value_246()
        value_248 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getPrototypeOf", 1.0, "", False, True, value_247, True)
        value_249 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_245, "getPrototypeOf", value_248, True)
        value_250 = local_t2p_l695_c036deef79_208
        def value_251():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_251()
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce), (state, ))
        value_252 = value_251()
        value_253 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "setPrototypeOf", 0.0, "", False, True, value_252, True)
        value_254 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_250, "setPrototypeOf", value_253, True)
        value_255 = local_t2p_l695_c036deef79_208
        value_256 = value_255
        value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_207, value_256, True)
        value_258 = state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d
        value_258 = value_258._value if not value_258._state else value_258.get()
        value_259 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l696_cdc11a75b6_259 = value_259
        value_261 = local_t2p_l696_cdc11a75b6_259
        value_262 = value_261
        value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_258, value_262, True)
        value_264 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169(state)
        local_t2p_l697_7c5a81d2ed_264 = value_264
        value_266 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427(state)
        local_t2p_l698_842daee19c_266 = value_266
        value_268 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245(state)
        local_t2p_l699_7be156771c_268 = value_268
        value_270 = state.global____npm_cache_packages_77ff974cddf37ce0f2_233fc34fa8
        value_270 = value_270._value if not value_270._state else value_270.get()
        value_271 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_7d8d8113c8(state)
        value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_270, value_271, True)
        value_273 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_273 = value_273._value if not value_273._state else value_273.get()
        value_274 = state.global____npm_cache_packages_77ff974cddf37ce0f2_233fc34fa8
        value_274 = value_274._value if not value_274._state else value_274.get()
        value_275 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_274, "Immer2", True)
        value_276 = _Vector([], 0)
        local_t2p_l700_7aaa304b72_276 = _Cell(value_276)
        value_278 = local_t2p_l700_7aaa304b72_276
        value_279 = value_278
        value_280 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_275, value_279, True)
        value_281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_273, value_280, True)
        value_282 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c8d09766e0
        value_282 = value_282._value if not value_282._state else value_282.get()
        value_283 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_283 = value_283._value if not value_283._state else value_283.get()
        value_284 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_283, "immer", True)
        value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_284, "produce", True)
        value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_282, value_285, True)
        value_287 = state.global____npm_cache_packages_77ff974cddf37ce0f2_0e70ab304f
        value_287 = value_287._value if not value_287._state else value_287.get()
        value_288 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_288 = value_288._value if not value_288._state else value_288.get()
        value_289 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_288, "immer", True)
        value_290 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_289, "produceWithPatches", True)
        local_t2p_l701_5f794eb7c4_290 = value_290
        value_292 = local_t2p_l701_5f794eb7c4_290
        value_293 = "bind"
        value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
        value_295 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_292, value_294, True)
        local_t2p_l702_aeca9e656a_295 = value_295
        value_297 = local_t2p_l701_5f794eb7c4_290
        value_298 = local_t2p_l702_aeca9e656a_295
        value_299 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_297, value_298, True)
        local_t2p_l703_80f3c30de0_299 = value_299
        value_301 = local_t2p_l703_80f3c30de0_299
        value_302 = local_t2p_l701_5f794eb7c4_290
        value_303 = local_t2p_l702_aeca9e656a_295
        value_304 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_304 = value_304._value if not value_304._state else value_304.get()
        value_305 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_304, "immer", True)
        value_306 = _Cell(value_305)
        value_307 = _Vector([value_306], 1)
        local_t2p_l704_98633b8250_307 = _Cell(value_307)
        value_309 = local_t2p_l704_98633b8250_307
        value_310 = value_309
        value_311 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_301, value_302, value_303, value_310, True)
        value_312 = value_311
        value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_287, value_312, True)
        value_314 = state.global____npm_cache_packages_77ff974cddf37ce0f2_a9daddf5ea
        value_314 = value_314._value if not value_314._state else value_314.get()
        value_315 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_315 = value_315._value if not value_315._state else value_315.get()
        value_316 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_315, "immer", True)
        value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_316, "setAutoFreeze", True)
        local_t2p_l705_e7f5534963_317 = value_317
        value_319 = local_t2p_l705_e7f5534963_317
        value_320 = "bind"
        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
        value_322 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_319, value_321, True)
        local_t2p_l706_09657225a7_322 = value_322
        value_324 = local_t2p_l705_e7f5534963_317
        value_325 = local_t2p_l706_09657225a7_322
        value_326 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_324, value_325, True)
        local_t2p_l707_808941561b_326 = value_326
        value_328 = local_t2p_l707_808941561b_326
        value_329 = local_t2p_l705_e7f5534963_317
        value_330 = local_t2p_l706_09657225a7_322
        value_331 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_331 = value_331._value if not value_331._state else value_331.get()
        value_332 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_331, "immer", True)
        value_333 = _Cell(value_332)
        value_334 = _Vector([value_333], 1)
        local_t2p_l708_5e30f2c0b4_334 = _Cell(value_334)
        value_336 = local_t2p_l708_5e30f2c0b4_334
        value_337 = value_336
        value_338 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_328, value_329, value_330, value_337, True)
        value_339 = value_338
        value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_314, value_339, True)
        value_341 = state.global____npm_cache_packages_77ff974cddf37ce0f2_eeed3aa5c6
        value_341 = value_341._value if not value_341._state else value_341.get()
        value_342 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_342 = value_342._value if not value_342._state else value_342.get()
        value_343 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_342, "immer", True)
        value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_343, "setUseStrictShallowCopy", True)
        local_t2p_l709_b1faa52625_344 = value_344
        value_346 = local_t2p_l709_b1faa52625_344
        value_347 = "bind"
        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
        value_349 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_346, value_348, True)
        local_t2p_l710_4392852b6a_349 = value_349
        value_351 = local_t2p_l709_b1faa52625_344
        value_352 = local_t2p_l710_4392852b6a_349
        value_353 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_351, value_352, True)
        local_t2p_l711_e6ca9a797e_353 = value_353
        value_355 = local_t2p_l711_e6ca9a797e_353
        value_356 = local_t2p_l709_b1faa52625_344
        value_357 = local_t2p_l710_4392852b6a_349
        value_358 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_358 = value_358._value if not value_358._state else value_358.get()
        value_359 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_358, "immer", True)
        value_360 = _Cell(value_359)
        value_361 = _Vector([value_360], 1)
        local_t2p_l712_bf83713cf2_361 = _Cell(value_361)
        value_363 = local_t2p_l712_bf83713cf2_361
        value_364 = value_363
        value_365 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_355, value_356, value_357, value_364, True)
        value_366 = value_365
        value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_341, value_366, True)
        value_368 = state.global____npm_cache_packages_77ff974cddf37ce0f2_dfa185372c
        value_368 = value_368._value if not value_368._state else value_368.get()
        value_369 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_369 = value_369._value if not value_369._state else value_369.get()
        value_370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_369, "immer", True)
        value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_370, "setUseStrictIteration", True)
        local_t2p_l713_5ca124dbfe_371 = value_371
        value_373 = local_t2p_l713_5ca124dbfe_371
        value_374 = "bind"
        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_374,))
        value_376 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_373, value_375, True)
        local_t2p_l714_8cfc59fefb_376 = value_376
        value_378 = local_t2p_l713_5ca124dbfe_371
        value_379 = local_t2p_l714_8cfc59fefb_376
        value_380 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_378, value_379, True)
        local_t2p_l715_cfe8407563_380 = value_380
        value_382 = local_t2p_l715_cfe8407563_380
        value_383 = local_t2p_l713_5ca124dbfe_371
        value_384 = local_t2p_l714_8cfc59fefb_376
        value_385 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_385 = value_385._value if not value_385._state else value_385.get()
        value_386 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_385, "immer", True)
        value_387 = _Cell(value_386)
        value_388 = _Vector([value_387], 1)
        local_t2p_l716_627dc18c6e_388 = _Cell(value_388)
        value_390 = local_t2p_l716_627dc18c6e_388
        value_391 = value_390
        value_392 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_382, value_383, value_384, value_391, True)
        value_393 = value_392
        value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_368, value_393, True)
        value_395 = state.global____npm_cache_packages_77ff974cddf37ce0f2_325694c031
        value_395 = value_395._value if not value_395._state else value_395.get()
        value_396 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_396 = value_396._value if not value_396._state else value_396.get()
        value_397 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_396, "immer", True)
        value_398 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_397, "applyPatches", True)
        local_t2p_l717_52e2ccf3b4_398 = value_398
        value_400 = local_t2p_l717_52e2ccf3b4_398
        value_401 = "bind"
        value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_401,))
        value_403 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_400, value_402, True)
        local_t2p_l718_7619bdef54_403 = value_403
        value_405 = local_t2p_l717_52e2ccf3b4_398
        value_406 = local_t2p_l718_7619bdef54_403
        value_407 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_405, value_406, True)
        local_t2p_l719_923b901014_407 = value_407
        value_409 = local_t2p_l719_923b901014_407
        value_410 = local_t2p_l717_52e2ccf3b4_398
        value_411 = local_t2p_l718_7619bdef54_403
        value_412 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_412 = value_412._value if not value_412._state else value_412.get()
        value_413 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_412, "immer", True)
        value_414 = _Cell(value_413)
        value_415 = _Vector([value_414], 1)
        local_t2p_l720_5eb1284116_415 = _Cell(value_415)
        value_417 = local_t2p_l720_5eb1284116_415
        value_418 = value_417
        value_419 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_409, value_410, value_411, value_418, True)
        value_420 = value_419
        value_421 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_395, value_420, True)
        value_422 = state.global____npm_cache_packages_77ff974cddf37ce0f2_3361ff0dcc
        value_422 = value_422._value if not value_422._state else value_422.get()
        value_423 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_423 = value_423._value if not value_423._state else value_423.get()
        value_424 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_423, "immer", True)
        value_425 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_424, "createDraft", True)
        local_t2p_l721_7cc20d5e03_425 = value_425
        value_427 = local_t2p_l721_7cc20d5e03_425
        value_428 = "bind"
        value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_428,))
        value_430 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_427, value_429, True)
        local_t2p_l722_eadf510c11_430 = value_430
        value_432 = local_t2p_l721_7cc20d5e03_425
        value_433 = local_t2p_l722_eadf510c11_430
        value_434 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_432, value_433, True)
        local_t2p_l723_b1605f31d7_434 = value_434
        value_436 = local_t2p_l723_b1605f31d7_434
        value_437 = local_t2p_l721_7cc20d5e03_425
        value_438 = local_t2p_l722_eadf510c11_430
        value_439 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_439 = value_439._value if not value_439._state else value_439.get()
        value_440 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_439, "immer", True)
        value_441 = _Cell(value_440)
        value_442 = _Vector([value_441], 1)
        local_t2p_l724_f6c3da6884_442 = _Cell(value_442)
        value_444 = local_t2p_l724_f6c3da6884_442
        value_445 = value_444
        value_446 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_436, value_437, value_438, value_445, True)
        value_447 = value_446
        value_448 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_422, value_447, True)
        value_449 = state.global____npm_cache_packages_77ff974cddf37ce0f2_86321cdbd2
        value_449 = value_449._value if not value_449._state else value_449.get()
        value_450 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_450 = value_450._value if not value_450._state else value_450.get()
        value_451 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_450, "immer", True)
        value_452 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_451, "finishDraft", True)
        local_t2p_l725_4c74794d5e_452 = value_452
        value_454 = local_t2p_l725_4c74794d5e_452
        value_455 = "bind"
        value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_455,))
        value_457 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_454, value_456, True)
        local_t2p_l726_e7c44aaf9c_457 = value_457
        value_459 = local_t2p_l725_4c74794d5e_452
        value_460 = local_t2p_l726_e7c44aaf9c_457
        value_461 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_459, value_460, True)
        local_t2p_l727_e2574c6b2b_461 = value_461
        value_463 = local_t2p_l727_e2574c6b2b_461
        value_464 = local_t2p_l725_4c74794d5e_452
        value_465 = local_t2p_l726_e7c44aaf9c_457
        value_466 = state.global____npm_cache_packages_77ff974cddf37ce0f2_2bca04daa1
        value_466 = value_466._value if not value_466._state else value_466.get()
        value_467 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_466, "immer", True)
        value_468 = _Cell(value_467)
        value_469 = _Vector([value_468], 1)
        local_t2p_l728_caa1846780_469 = _Cell(value_469)
        value_471 = local_t2p_l728_caa1846780_469
        value_472 = value_471
        value_473 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_463, value_464, value_465, value_472, True)
        value_474 = value_473
        value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_449, value_474, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de(state, local_t2p_l822_2e65f76d5d_0, local_t2p_l823_f61a35aebc_1, local_t2p_l824_24222d541b_2, local_t2p_l825_ee2860b1a6_3, local_t2p_l826_eb84f48600_4, local_t2p_l827_cb9fe9de61_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de"
    if not _by_value:
        local_t2p_l822_2e65f76d5d_0 = local_t2p_l822_2e65f76d5d_0._value if not local_t2p_l822_2e65f76d5d_0._state else local_t2p_l822_2e65f76d5d_0.get()
        local_t2p_l823_f61a35aebc_1 = local_t2p_l823_f61a35aebc_1._value if not local_t2p_l823_f61a35aebc_1._state else local_t2p_l823_f61a35aebc_1.get()
        local_t2p_l824_24222d541b_2 = local_t2p_l824_24222d541b_2._value if not local_t2p_l824_24222d541b_2._state else local_t2p_l824_24222d541b_2.get()
        local_t2p_l825_ee2860b1a6_3 = local_t2p_l825_ee2860b1a6_3._value if not local_t2p_l825_ee2860b1a6_3._state else local_t2p_l825_ee2860b1a6_3.get()
        local_t2p_l827_cb9fe9de61_5 = local_t2p_l827_cb9fe9de61_5._value if not local_t2p_l827_cb9fe9de61_5._state else local_t2p_l827_cb9fe9de61_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8e006a90de = True
    try:
        value_7 = local_t2p_l822_2e65f76d5d_0
        value_8 = local_t2p_l823_f61a35aebc_1
        value_9 = local_t2p_l827_cb9fe9de61_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l824_24222d541b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l825_ee2860b1a6_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l827_cb9fe9de61_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l827_cb9fe9de61_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_a4898b36a9(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6(state, local_t2p_l1152_98e9b8f484_0, local_t2p_l1153_6cd3bb7472_1, local_t2p_l1154_e0e91b4285_2, local_t2p_l1155_4e1c5f6b6a_3, local_t2p_l1156_b2736ff5fa_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6"
    if not _by_value:
        local_t2p_l1152_98e9b8f484_0 = local_t2p_l1152_98e9b8f484_0._value if not local_t2p_l1152_98e9b8f484_0._state else local_t2p_l1152_98e9b8f484_0.get()
        local_t2p_l1153_6cd3bb7472_1 = local_t2p_l1153_6cd3bb7472_1._value if not local_t2p_l1153_6cd3bb7472_1._state else local_t2p_l1153_6cd3bb7472_1.get()
        local_t2p_l1154_e0e91b4285_2 = local_t2p_l1154_e0e91b4285_2._value if not local_t2p_l1154_e0e91b4285_2._state else local_t2p_l1154_e0e91b4285_2.get()
        local_t2p_l1155_4e1c5f6b6a_3 = local_t2p_l1155_4e1c5f6b6a_3._value if not local_t2p_l1155_4e1c5f6b6a_3._state else local_t2p_l1155_4e1c5f6b6a_3.get()
        local_t2p_l1156_b2736ff5fa_4 = local_t2p_l1156_b2736ff5fa_4._value if not local_t2p_l1156_b2736ff5fa_4._state else local_t2p_l1156_b2736ff5fa_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6 = True
    try:
        value_6 = local_t2p_l1152_98e9b8f484_0
        value_7 = local_t2p_l1156_b2736ff5fa_4
        value_8 = local_t2p_l1153_6cd3bb7472_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1154_e0e91b4285_2
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1155_4e1c5f6b6a_3
        value_13 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_724375be58(state, value_6, value_7, value_9, value_11, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_874818a40c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_874818a40c(state, local_t2p_l1157_6c11c070c5_0, local_t2p_l1158_8d21511e14_1, local_t2p_l1159_12f04476ea_2, local_t2p_l1160_6c8c034605_3, local_t2p_l1161_eed74e8b28_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_874818a40c"
    if not _by_value:
        local_t2p_l1160_6c8c034605_3 = local_t2p_l1160_6c8c034605_3._value if not local_t2p_l1160_6c8c034605_3._state else local_t2p_l1160_6c8c034605_3.get()
        local_t2p_l1161_eed74e8b28_4 = local_t2p_l1161_eed74e8b28_4._value if not local_t2p_l1161_eed74e8b28_4._state else local_t2p_l1161_eed74e8b28_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_874818a40c, unit_014911dcc996, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_874818a40c:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_874818a40c = True
    try:
        value_6 = state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "arrayTraps", True)
        local_t2p_l1162_e6a8369cc0_7 = value_7
        value_9 = local_t2p_l1160_6c8c034605_3
        local_t2p_l1163_0385e4fdb4_9 = value_9
        value_11 = local_t2p_l1161_eed74e8b28_4
        value_12 = _Cell(value_11)
        def value_13(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_13(value_16)
            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_2893b803c6), (state, capture0,))
        value_17 = value_13(value_12)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", True, True, value_17, True)
        local_t2p_l1164_4b9bf41520_18 = value_18
        value_20 = local_t2p_l1162_e6a8369cc0_7
        value_21 = local_t2p_l1163_0385e4fdb4_9
        value_22 = local_t2p_l1164_4b9bf41520_18
        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_20, value_21, value_22, True, True)
        value_24 = local_t2p_l1164_4b9bf41520_18
        value_25 = value_24
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34(state, local_t2p_l1183_8fe28f77ba_0, local_t2p_l1184_b10d0301a2_1, local_t2p_l1185_7b73861719_2, local_t2p_l1186_950a6d2e5f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34"
    if not _by_value:
        local_t2p_l1183_8fe28f77ba_0 = local_t2p_l1183_8fe28f77ba_0._value if not local_t2p_l1183_8fe28f77ba_0._state else local_t2p_l1183_8fe28f77ba_0.get()
        local_t2p_l1184_b10d0301a2_1 = local_t2p_l1184_b10d0301a2_1._value if not local_t2p_l1184_b10d0301a2_1._state else local_t2p_l1184_b10d0301a2_1.get()
        local_t2p_l1185_7b73861719_2 = local_t2p_l1185_7b73861719_2._value if not local_t2p_l1185_7b73861719_2._state else local_t2p_l1185_7b73861719_2.get()
        local_t2p_l1186_950a6d2e5f_3 = local_t2p_l1186_950a6d2e5f_3._value if not local_t2p_l1186_950a6d2e5f_3._state else local_t2p_l1186_950a6d2e5f_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34 = True
    try:
        value_5 = local_t2p_l1186_950a6d2e5f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1183_8fe28f77ba_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1184_b10d0301a2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1185_7b73861719_2
        value_12 = local_t2p_l1186_950a6d2e5f_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = local_t2p_l1186_950a6d2e5f_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_44ae92973f(state, value_6, value_8, value_10, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5(state, local_t2p_l1458_85e10000f8_0, local_t2p_l1459_5bea5bb229_1, local_t2p_l1460_7bb92ece33_2, local_t2p_l1461_aebc4dd60f_3, local_t2p_l1462_2b7c72c32e_4, local_t2p_l1463_1d138152f1_5, local_t2p_l1464_3128207296_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5"
    if not _by_value:
        local_t2p_l1458_85e10000f8_0 = local_t2p_l1458_85e10000f8_0._value if not local_t2p_l1458_85e10000f8_0._state else local_t2p_l1458_85e10000f8_0.get()
        local_t2p_l1459_5bea5bb229_1 = local_t2p_l1459_5bea5bb229_1._value if not local_t2p_l1459_5bea5bb229_1._state else local_t2p_l1459_5bea5bb229_1.get()
        local_t2p_l1460_7bb92ece33_2 = local_t2p_l1460_7bb92ece33_2._value if not local_t2p_l1460_7bb92ece33_2._state else local_t2p_l1460_7bb92ece33_2.get()
        local_t2p_l1461_aebc4dd60f_3 = local_t2p_l1461_aebc4dd60f_3._value if not local_t2p_l1461_aebc4dd60f_3._state else local_t2p_l1461_aebc4dd60f_3.get()
        local_t2p_l1462_2b7c72c32e_4 = local_t2p_l1462_2b7c72c32e_4._value if not local_t2p_l1462_2b7c72c32e_4._state else local_t2p_l1462_2b7c72c32e_4.get()
        local_t2p_l1464_3128207296_6 = local_t2p_l1464_3128207296_6._value if not local_t2p_l1464_3128207296_6._state else local_t2p_l1464_3128207296_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5, unit_29c5323b51b8, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6342ee54c5 = True
    try:
        value_8 = local_t2p_l1458_85e10000f8_0
        value_9 = local_t2p_l1459_5bea5bb229_1
        value_10 = local_t2p_l1460_7bb92ece33_2
        value_11 = local_t2p_l1464_3128207296_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1461_aebc4dd60f_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1462_2b7c72c32e_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1464_3128207296_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l1464_3128207296_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_19, 1.0, True)
        value_21 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_bacf8f50d5(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7(state, local_t2p_l1537_806582c30e_0, local_t2p_l1538_ad9b9c5e2f_1, local_t2p_l1539_13f4ece946_2, local_t2p_l1540_6320537a83_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7"
    if not _by_value:
        local_t2p_l1537_806582c30e_0 = local_t2p_l1537_806582c30e_0._value if not local_t2p_l1537_806582c30e_0._state else local_t2p_l1537_806582c30e_0.get()
        local_t2p_l1538_ad9b9c5e2f_1 = local_t2p_l1538_ad9b9c5e2f_1._value if not local_t2p_l1538_ad9b9c5e2f_1._state else local_t2p_l1538_ad9b9c5e2f_1.get()
        local_t2p_l1539_13f4ece946_2 = local_t2p_l1539_13f4ece946_2._value if not local_t2p_l1539_13f4ece946_2._state else local_t2p_l1539_13f4ece946_2.get()
        local_t2p_l1540_6320537a83_3 = local_t2p_l1540_6320537a83_3._value if not local_t2p_l1540_6320537a83_3._state else local_t2p_l1540_6320537a83_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7, unit_36bf0d881db7, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19e01e0bf7 = True
    try:
        value_5 = local_t2p_l1537_806582c30e_0
        value_6 = local_t2p_l1538_ad9b9c5e2f_1
        value_7 = local_t2p_l1539_13f4ece946_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l1540_6320537a83_3
        value_10 = _Cell(value_9)
        value_11 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_9ef844054b(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc(state, local_t2p_l1545_5900c977cb_0, local_t2p_l1546_4e29da307b_1, local_t2p_l1547_fc82b9e6d7_2, local_t2p_l1548_6a253081ef_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc"
    if not _by_value:
        local_t2p_l1545_5900c977cb_0 = local_t2p_l1545_5900c977cb_0._value if not local_t2p_l1545_5900c977cb_0._state else local_t2p_l1545_5900c977cb_0.get()
        local_t2p_l1546_4e29da307b_1 = local_t2p_l1546_4e29da307b_1._value if not local_t2p_l1546_4e29da307b_1._state else local_t2p_l1546_4e29da307b_1.get()
        local_t2p_l1548_6a253081ef_3 = local_t2p_l1548_6a253081ef_3._value if not local_t2p_l1548_6a253081ef_3._state else local_t2p_l1548_6a253081ef_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc = True
    try:
        value_5 = local_t2p_l1546_4e29da307b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1548_6a253081ef_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1545_5900c977cb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1548_6a253081ef_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1548_6a253081ef_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_77ff974cddf37ce0f2_857c5e2a81(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd(state, local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1, local_t2p_l1840_519ddbc968_2, local_t2p_l1841_37671b7c6f_3, local_t2p_l1842_ea6b8f385e_4, local_t2p_l1843_a2928fea3d_5, local_t2p_l1844_94b0f3c920_6, local_t2p_l1845_fb27d92f6e_7, local_t2p_l1846_c34a4e86d0_8, local_t2p_l1847_695a0eb042_9, local_t2p_l1848_9e43fe2c72_10, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd"
    if not _by_value:
        local_t2p_l1838_93c4bf17fb_0 = local_t2p_l1838_93c4bf17fb_0._value if not local_t2p_l1838_93c4bf17fb_0._state else local_t2p_l1838_93c4bf17fb_0.get()
        local_t2p_l1839_d5e07013e0_1 = local_t2p_l1839_d5e07013e0_1._value if not local_t2p_l1839_d5e07013e0_1._state else local_t2p_l1839_d5e07013e0_1.get()
        local_t2p_l1840_519ddbc968_2 = local_t2p_l1840_519ddbc968_2._value if not local_t2p_l1840_519ddbc968_2._state else local_t2p_l1840_519ddbc968_2.get()
        local_t2p_l1841_37671b7c6f_3 = local_t2p_l1841_37671b7c6f_3._value if not local_t2p_l1841_37671b7c6f_3._state else local_t2p_l1841_37671b7c6f_3.get()
        local_t2p_l1842_ea6b8f385e_4 = local_t2p_l1842_ea6b8f385e_4._value if not local_t2p_l1842_ea6b8f385e_4._state else local_t2p_l1842_ea6b8f385e_4.get()
        local_t2p_l1843_a2928fea3d_5 = local_t2p_l1843_a2928fea3d_5._value if not local_t2p_l1843_a2928fea3d_5._state else local_t2p_l1843_a2928fea3d_5.get()
        local_t2p_l1844_94b0f3c920_6 = local_t2p_l1844_94b0f3c920_6._value if not local_t2p_l1844_94b0f3c920_6._state else local_t2p_l1844_94b0f3c920_6.get()
        local_t2p_l1845_fb27d92f6e_7 = local_t2p_l1845_fb27d92f6e_7._value if not local_t2p_l1845_fb27d92f6e_7._state else local_t2p_l1845_fb27d92f6e_7.get()
        local_t2p_l1846_c34a4e86d0_8 = local_t2p_l1846_c34a4e86d0_8._value if not local_t2p_l1846_c34a4e86d0_8._state else local_t2p_l1846_c34a4e86d0_8.get()
        local_t2p_l1848_9e43fe2c72_10 = local_t2p_l1848_9e43fe2c72_10._value if not local_t2p_l1848_9e43fe2c72_10._state else local_t2p_l1848_9e43fe2c72_10.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59919453dd = True
    try:
        value_12 = local_t2p_l1838_93c4bf17fb_0
        value_13 = local_t2p_l1839_d5e07013e0_1
        value_14 = local_t2p_l1840_519ddbc968_2
        value_15 = local_t2p_l1841_37671b7c6f_3
        value_16 = local_t2p_l1842_ea6b8f385e_4
        value_17 = local_t2p_l1843_a2928fea3d_5
        value_18 = local_t2p_l1844_94b0f3c920_6
        value_19 = local_t2p_l1848_9e43fe2c72_10
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1845_fb27d92f6e_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1846_c34a4e86d0_8
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l1848_9e43fe2c72_10
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 0.0, True)
        value_27 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_fc9f654f80(state, value_12, value_13, value_14, value_15, value_16, value_17, value_18, value_20, value_22, value_24, value_26, True)
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_75077722c1 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_75077722c1(state, local_t2p_l2249_a7ee77522f_0, local_t2p_l2250_bc78649bad_1, local_t2p_l2251_949fac3eb5_2, local_t2p_l2252_a76c7c5586_3, local_t2p_l2253_3096a5c0b8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_75077722c1"
    if not _by_value:
        local_t2p_l2252_a76c7c5586_3 = local_t2p_l2252_a76c7c5586_3._value if not local_t2p_l2252_a76c7c5586_3._state else local_t2p_l2252_a76c7c5586_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_75077722c1, unit_014911dcc996, unit_3d0c4d3b503e, unit_73e301235121, unit_76991e6ba1af, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_75077722c1:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_75077722c1 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l2252_a76c7c5586_3
        value_11 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "DRAFT_STATE", True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l2254_daef655804_15 = _Cell(value_15)
        value_17 = local_t2p_l2254_daef655804_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_18, "latest", True, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "size", True)
        return value_20
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a9cced1001 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a9cced1001(state, local_t2p_l2261_060daab1a6_0, local_t2p_l2262_1bffba8a5f_1, local_t2p_l2263_2b24e2487d_2, local_t2p_l2264_adfcef743e_3, local_t2p_l2265_6a80d3f0f1_4, local_t2p_l2266_ea174b0837_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a9cced1001"
    if not _by_value:
        local_t2p_l2264_adfcef743e_3 = local_t2p_l2264_adfcef743e_3._value if not local_t2p_l2264_adfcef743e_3._state else local_t2p_l2264_adfcef743e_3.get()
        local_t2p_l2266_ea174b0837_5 = local_t2p_l2266_ea174b0837_5._value if not local_t2p_l2266_ea174b0837_5._state else local_t2p_l2266_ea174b0837_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a9cced1001, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a9cced1001:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a9cced1001 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l2264_adfcef743e_3
        value_12 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_12, "DRAFT_STATE", True)
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l2267_4ea27f0f15_16 = _Cell(value_16)
        value_18 = local_t2p_l2267_4ea27f0f15_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_19, "latest", True, True)
        local_t2p_l2268_b089d2ef09_20 = value_20
        value_22 = local_t2p_l2268_b089d2ef09_20
        value_23 = "has"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l2269_a01c996eda_25 = value_25
        value_27 = local_t2p_l2268_b089d2ef09_20
        value_28 = local_t2p_l2269_a01c996eda_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l2270_5d98dda04f_29 = value_29
        value_31 = local_t2p_l2270_5d98dda04f_29
        value_32 = local_t2p_l2268_b089d2ef09_20
        value_33 = local_t2p_l2269_a01c996eda_25
        value_34 = local_t2p_l2266_ea174b0837_5
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l2271_6e7c434a92_36 = _Cell(value_36)
        value_38 = local_t2p_l2271_6e7c434a92_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
        value_41 = value_40
        return value_41
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda(state, local_t2p_l2521_f60809a409_0, local_t2p_l2522_df9b567791_1, local_t2p_l2523_477ecb10a0_2, local_t2p_l2524_9910aa2a64_3, local_t2p_l2525_1a196fdb1e_4, local_t2p_l2526_f13d5c309f_5, local_t2p_l2527_17ad3f677e_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda"
    if not _by_value:
        local_t2p_l2521_f60809a409_0 = local_t2p_l2521_f60809a409_0._value if not local_t2p_l2521_f60809a409_0._state else local_t2p_l2521_f60809a409_0.get()
        local_t2p_l2522_df9b567791_1 = local_t2p_l2522_df9b567791_1._value if not local_t2p_l2522_df9b567791_1._state else local_t2p_l2522_df9b567791_1.get()
        local_t2p_l2523_477ecb10a0_2 = local_t2p_l2523_477ecb10a0_2._value if not local_t2p_l2523_477ecb10a0_2._state else local_t2p_l2523_477ecb10a0_2.get()
        local_t2p_l2524_9910aa2a64_3 = local_t2p_l2524_9910aa2a64_3._value if not local_t2p_l2524_9910aa2a64_3._state else local_t2p_l2524_9910aa2a64_3.get()
        local_t2p_l2525_1a196fdb1e_4 = local_t2p_l2525_1a196fdb1e_4._value if not local_t2p_l2525_1a196fdb1e_4._state else local_t2p_l2525_1a196fdb1e_4.get()
        local_t2p_l2527_17ad3f677e_6 = local_t2p_l2527_17ad3f677e_6._value if not local_t2p_l2527_17ad3f677e_6._state else local_t2p_l2527_17ad3f677e_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda, unit_27d69b177c91
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a7e79b8fda = True
    try:
        value_8 = local_t2p_l2521_f60809a409_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2522_df9b567791_1
        value_11 = local_t2p_l2523_477ecb10a0_2
        value_12 = local_t2p_l2527_17ad3f677e_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2524_9910aa2a64_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2525_1a196fdb1e_4
        value_17 = _Cell(value_16)
        value_18 = unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9(state, local_t2p_l2650_281953fed8_0, local_t2p_l2651_f2b469e316_1, local_t2p_l2652_4b7793be90_2, local_t2p_l2653_ba879553c1_3, local_t2p_l2654_20bcddf4ad_4, local_t2p_l2655_b827e3bef0_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9"
    if not _by_value:
        local_t2p_l2650_281953fed8_0 = local_t2p_l2650_281953fed8_0._value if not local_t2p_l2650_281953fed8_0._state else local_t2p_l2650_281953fed8_0.get()
        local_t2p_l2651_f2b469e316_1 = local_t2p_l2651_f2b469e316_1._value if not local_t2p_l2651_f2b469e316_1._state else local_t2p_l2651_f2b469e316_1.get()
        local_t2p_l2652_4b7793be90_2 = local_t2p_l2652_4b7793be90_2._value if not local_t2p_l2652_4b7793be90_2._state else local_t2p_l2652_4b7793be90_2.get()
        local_t2p_l2653_ba879553c1_3 = local_t2p_l2653_ba879553c1_3._value if not local_t2p_l2653_ba879553c1_3._state else local_t2p_l2653_ba879553c1_3.get()
        local_t2p_l2654_20bcddf4ad_4 = local_t2p_l2654_20bcddf4ad_4._value if not local_t2p_l2654_20bcddf4ad_4._state else local_t2p_l2654_20bcddf4ad_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1a16effff9 = True
    try:
        value_7 = local_t2p_l2650_281953fed8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2651_f2b469e316_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2652_4b7793be90_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2654_20bcddf4ad_4
        value_14 = local_t2p_l2653_ba879553c1_3
        value_15 = _Cell(value_14)
        value_16 = unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_294f015602(state, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c, unit_73e301235121, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2af17ff183), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:37768", "castImmutable", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b(state, local_t2p_l2910_a4bd44e68c_0, local_t2p_l2911_f55669b6bb_1, local_t2p_l2912_b36d9dfdb2_2, local_t2p_l2913_c9cf728e16_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b"
    if not _by_value:
        local_t2p_l2910_a4bd44e68c_0 = local_t2p_l2910_a4bd44e68c_0._value if not local_t2p_l2910_a4bd44e68c_0._state else local_t2p_l2910_a4bd44e68c_0.get()
        local_t2p_l2911_f55669b6bb_1 = local_t2p_l2911_f55669b6bb_1._value if not local_t2p_l2911_f55669b6bb_1._state else local_t2p_l2911_f55669b6bb_1.get()
        local_t2p_l2913_c9cf728e16_3 = local_t2p_l2913_c9cf728e16_3._value if not local_t2p_l2913_c9cf728e16_3._state else local_t2p_l2913_c9cf728e16_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84455c721b = True
    try:
        value_5 = local_t2p_l2911_f55669b6bb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2913_c9cf728e16_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2910_a4bd44e68c_0
        value_10 = _Cell(value_9)
        value_11 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_62cbd9c10f(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_86321cdbd2
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61, unit_73e301235121, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_dfa185372c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c61c872583 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c61c872583(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c61c872583"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c61c872583, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c61c872583:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c61c872583 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "NOTHING", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_181aee22d5 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_181aee22d5(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_181aee22d5"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_181aee22d5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_181aee22d5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_181aee22d5 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "cachedCtorStrings", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3be233ef1f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3be233ef1f(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3be233ef1f"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3be233ef1f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3be233ef1f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3be233ef1f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "arrayTraps", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84b9641d49 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_84b9641d49(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_84b9641d49"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84b9641d49, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84b9641d49:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_84b9641d49 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "Immer2", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
