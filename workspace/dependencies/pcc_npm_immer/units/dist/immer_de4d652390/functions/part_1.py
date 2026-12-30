# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7"
    if not _by_value:
        local_t2p_l22_ac72df1520_3 = local_t2p_l22_ac72df1520_3._value if not local_t2p_l22_ac72df1520_3._state else local_t2p_l22_ac72df1520_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7, unit_014911dcc996, unit_29c5323b51b8, unit_36bf0d881db7, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f62520f0a7 = True
    try:
        value_5 = local_t2p_l22_ac72df1520_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        value_7 = not (value_6)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = False
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
            return value_12
        else:
            pass
        def value_13():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_13()
            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_1079b61f89), (state, ))
        value_14 = value_13()
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2690", "isPlainObject", 1.0, "", True, True, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = local_t2p_l22_ac72df1520_3
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l23_70c7383ef8_19 = _Cell(value_19)
        value_21 = local_t2p_l23_70c7383ef8_19
        value_22 = value_21
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_22, "isPlainObject", True, True)
        local_t2p_l24_80c640f929_23 = _Cell(value_23)
        while True:
            value_25 = True
            if not value_25:
                break
            try:
                value_26 = local_t2p_l24_80c640f929_23._value if not local_t2p_l24_80c640f929_23._state else local_t2p_l24_80c640f929_23.get()
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
                value_28 = not (value_27)
                if value_28:
                    value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                    local_t2p_l25_e68f9c066f_29 = value_29
                    value_31 = local_t2p_l25_e68f9c066f_29
                    value_32 = "isArray"
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                    value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
                    local_t2p_l26_3953cfda15_34 = value_34
                    value_36 = local_t2p_l25_e68f9c066f_29
                    value_37 = local_t2p_l26_3953cfda15_34
                    value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
                    local_t2p_l27_bbe1d21ecf_38 = value_38
                    value_40 = local_t2p_l27_bbe1d21ecf_38
                    value_41 = local_t2p_l25_e68f9c066f_29
                    value_42 = local_t2p_l26_3953cfda15_34
                    value_43 = local_t2p_l22_ac72df1520_3
                    value_44 = _Cell(value_43)
                    value_45 = _Vector([value_44], 1)
                    local_t2p_l28_fa5f01525c_45 = _Cell(value_45)
                    value_47 = local_t2p_l28_fa5f01525c_45
                    value_48 = value_47
                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_48, True)
                    value_50 = value_49
                    local_t2p_l24_80c640f929_23._value = value_50
                    local_t2p_l24_80c640f929_23._state = 0
                else:
                    raise _Break()
                value_51 = local_t2p_l24_80c640f929_23._value if not local_t2p_l24_80c640f929_23._state else local_t2p_l24_80c640f929_23.get()
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
                value_53 = not (value_52)
                if value_53:
                    value_54 = local_t2p_l22_ac72df1520_3
                    value_55 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f
                    value_55 = value_55._value if not value_55._state else value_55.get()
                    value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_55, "DRAFTABLE", True)
                    value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_54, value_56, True)
                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
                    value_59 = not (value_58)
                    value_60 = value_59
                    value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                    value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
                    value_63 = not (value_62)
                    value_64 = value_63
                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                    local_t2p_l24_80c640f929_23._value = value_65
                    local_t2p_l24_80c640f929_23._state = 0
                else:
                    raise _Break()
                value_66 = local_t2p_l24_80c640f929_23._value if not local_t2p_l24_80c640f929_23._state else local_t2p_l24_80c640f929_23.get()
                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66, True)
                value_68 = not (value_67)
                if value_68:
                    value_69 = local_t2p_l22_ac72df1520_3
                    value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, "constructor", True)
                    local_t2p_l29_4c5d1997b2_70 = value_70
                    value_72 = local_t2p_l29_4c5d1997b2_70
                    value_73 = value_72.tag
                    value_74 = value_73 == 0
                    value_75 = value_74
                    if not value_74:
                        value_76 = local_t2p_l29_4c5d1997b2_70
                        value_77 = value_76.tag
                        value_78 = value_77 == 1
                        value_75 = value_78
                    if value_75:
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_79 = value_80
                    else:
                        value_81 = local_t2p_l29_4c5d1997b2_70
                        value_82 = state.global____npm_cache_packages_77ff974cddf37ce0f2_b3e974251f
                        value_82 = value_82._value if not value_82._state else value_82.get()
                        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_82, "DRAFTABLE", True)
                        value_84 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_81, value_83, True)
                        value_79 = value_84
                    value_85 = value_79
                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
                    value_87 = not (value_86)
                    value_88 = value_87
                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
                    value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_89, True)
                    value_91 = not (value_90)
                    value_92 = value_91
                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
                    local_t2p_l24_80c640f929_23._value = value_93
                    local_t2p_l24_80c640f929_23._state = 0
                else:
                    raise _Break()
                value_94 = local_t2p_l24_80c640f929_23._value if not local_t2p_l24_80c640f929_23._state else local_t2p_l24_80c640f929_23.get()
                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_94, True)
                value_96 = not (value_95)
                if value_96:
                    def value_97():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_97()
                        return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
                    value_98 = value_97()
                    value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529", "isMap", 1.0, "", True, True, value_98, True)
                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_101 = local_t2p_l22_ac72df1520_3
                    value_102 = _Cell(value_101)
                    value_103 = _Vector([value_102], 1)
                    local_t2p_l30_f4b3324412_103 = _Cell(value_103)
                    value_105 = local_t2p_l30_f4b3324412_103
                    value_106 = value_105
                    value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_99, value_100, value_106, "isMap", True, True)
                    local_t2p_l24_80c640f929_23._value = value_107
                    local_t2p_l24_80c640f929_23._state = 0
                else:
                    raise _Break()
                value_108 = local_t2p_l24_80c640f929_23._value if not local_t2p_l24_80c640f929_23._state else local_t2p_l24_80c640f929_23.get()
                value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_108, True)
                value_110 = not (value_109)
                if value_110:
                    def value_111():
                        def invoke(argument0, argument1, argument2, argument3):
                            return fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_111()
                        return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc), (state, ))
                    value_112 = value_111()
                    value_113 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4588", "isSet", 1.0, "", True, True, value_112, True)
                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_115 = local_t2p_l22_ac72df1520_3
                    value_116 = _Cell(value_115)
                    value_117 = _Vector([value_116], 1)
                    local_t2p_l31_c45a39a612_117 = _Cell(value_117)
                    value_119 = local_t2p_l31_c45a39a612_117
                    value_120 = value_119
                    value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_113, value_114, value_120, "isSet", True, True)
                    local_t2p_l24_80c640f929_23._value = value_121
                    local_t2p_l24_80c640f929_23._state = 0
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
        value_122 = local_t2p_l24_80c640f929_23._value if not local_t2p_l24_80c640f929_23._state else local_t2p_l24_80c640f929_23.get()
        value_123 = value_122
        return value_123
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_124
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e(state, local_t2p_l156_cfe87aebb9_0, local_t2p_l157_50fb04dc1b_1, local_t2p_l158_d72a5b5a82_2, local_t2p_l159_6525af1b89_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e"
    if not _by_value:
        local_t2p_l159_6525af1b89_3 = local_t2p_l159_6525af1b89_3._value if not local_t2p_l159_6525af1b89_3._state else local_t2p_l159_6525af1b89_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_02130fda3e = True
    try:
        value_5 = local_t2p_l159_6525af1b89_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7(state, local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7"
    if not _by_value:
        local_t2p_l386_24bcf44e94_3 = local_t2p_l386_24bcf44e94_3._value if not local_t2p_l386_24bcf44e94_3._state else local_t2p_l386_24bcf44e94_3.get()
        local_t2p_l387_4172b1a838_4 = local_t2p_l387_4172b1a838_4._value if not local_t2p_l387_4172b1a838_4._state else local_t2p_l387_4172b1a838_4.get()
        local_t2p_l388_6f31287587_5 = local_t2p_l388_6f31287587_5._value if not local_t2p_l388_6f31287587_5._state else local_t2p_l388_6f31287587_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7, unit_014911dcc996, unit_27d69b177c91, unit_36bf0d881db7, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_f240a93cc29d, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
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
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "useStrictIteration", False, True)
        local_t2p_l389_3da7494dc8_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l390_a7b6cdc305_9 = value_9
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6486", "isFrozen", 1.0, "", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l387_4172b1a838_4
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l391_0a6d4143c5_17 = _Cell(value_17)
        value_19 = local_t2p_l391_0a6d4143c5_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_20, "isFrozen", True, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = local_t2p_l387_4172b1a838_4
            return value_23
        else:
            pass
        value_24 = local_t2p_l389_3da7494dc8_7
        value_25 = local_t2p_l386_24bcf44e94_3
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "immer_", True)
        local_t2p_l392_0156687b58_26 = value_26
        value_28 = local_t2p_l392_0156687b58_26
        value_29 = "shouldUseStrictIteration"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l393_684f42a4bb_31 = value_31
        value_33 = local_t2p_l392_0156687b58_26
        value_34 = local_t2p_l393_684f42a4bb_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l394_ee865972b1_35 = value_35
        value_37 = local_t2p_l394_ee865972b1_35
        value_38 = local_t2p_l392_0156687b58_26
        value_39 = local_t2p_l393_684f42a4bb_31
        value_40 = _Vector([], 0)
        local_t2p_l395_a63f6b0a08_40 = _Cell(value_40)
        value_42 = local_t2p_l395_a63f6b0a08_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_43, True)
        value_45 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_45, True)
        value_47 = local_t2p_l390_a7b6cdc305_9
        value_48 = local_t2p_l387_4172b1a838_4
        value_49 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_49, "DRAFT_STATE", True)
        value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_48, value_50, True)
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_51, True)
        value_53 = local_t2p_l390_a7b6cdc305_9
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
        value_56 = not (value_55)
        value_57 = value_56
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
        if value_59:
            def value_60():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_60()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
            value_61 = value_60()
            value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402", "each", 2.0, "", True, True, value_61, True)
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_64 = local_t2p_l387_4172b1a838_4
            value_65 = _Cell(value_64)
            value_66 = local_t2p_l386_24bcf44e94_3
            value_67 = _Cell(value_66)
            value_68 = local_t2p_l387_4172b1a838_4
            value_69 = _Cell(value_68)
            value_70 = local_t2p_l388_6f31287587_5
            value_71 = _Cell(value_70)
            value_72 = local_t2p_l390_a7b6cdc305_9
            value_73 = _Cell(value_72)
            def value_74(capture0, capture1, capture2, capture3):
                def invoke(argument4, argument5, argument6, argument7):
                    return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                def clone():
                    value_75 = capture0._value if not capture0._state else capture0.get()
                    value_76 = _storage._copy_e18b50ad06c684(value_75, True)
                    value_77 = _Cell(value_76)
                    value_78 = capture1._value if not capture1._state else capture1.get()
                    value_79 = _storage._copy_e18b50ad06c684(value_78, True)
                    value_80 = _Cell(value_79)
                    value_81 = capture2._value if not capture2._state else capture2.get()
                    value_82 = _storage._copy_e18b50ad06c684(value_81, True)
                    value_83 = _Cell(value_82)
                    value_84 = capture3._value if not capture3._state else capture3.get()
                    value_85 = _Cell(value_84)
                    return value_74(value_77, value_80, value_83, value_85)
                return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40), (state, capture0, capture1, capture2, capture3,))
            value_86 = value_74(value_67, value_69, value_71, value_73)
            value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_86, True)
            value_88 = _Cell(value_87)
            value_89 = local_t2p_l389_3da7494dc8_7
            value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
            value_91 = _Cell(value_90)
            value_92 = _Vector([value_65, value_88, value_91], 3)
            local_t2p_l396_9ca710b6bd_92 = _Cell(value_92)
            value_94 = local_t2p_l396_9ca710b6bd_92
            value_95 = value_94
            value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_62, value_63, value_95, "each", True, True)
            value_97 = local_t2p_l387_4172b1a838_4
            return value_97
        else:
            pass
        value_98 = local_t2p_l390_a7b6cdc305_9
        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "scope_", True)
        value_101 = local_t2p_l386_24bcf44e94_3
        value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_100, value_101, True)
        value_103 = not (value_102)
        value_104 = value_103
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_104,))
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
        if value_106:
            value_107 = local_t2p_l387_4172b1a838_4
            return value_107
        else:
            pass
        value_108 = local_t2p_l390_a7b6cdc305_9
        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "modified_", True)
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
        value_112 = not (value_111)
        value_113 = value_112
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_113,))
        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_114, True)
        if value_115:
            def value_116():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_116()
                return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0), (state, ))
            value_117 = value_116()
            value_118 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:11668", "maybeFreeze", 2.0, "", True, True, value_117, True)
            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_120 = local_t2p_l386_24bcf44e94_3
            value_121 = _Cell(value_120)
            value_122 = local_t2p_l390_a7b6cdc305_9
            value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122, True)
            value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_123, "base_", True)
            value_125 = _Cell(value_124)
            value_126 = True
            value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
            value_128 = _Cell(value_127)
            value_129 = _Vector([value_121, value_125, value_128], 3)
            local_t2p_l397_42544d1d8d_129 = _Cell(value_129)
            value_131 = local_t2p_l397_42544d1d8d_129
            value_132 = value_131
            value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_118, value_119, value_132, "maybeFreeze", True, True)
            value_134 = local_t2p_l390_a7b6cdc305_9
            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134, True)
            value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, "base_", True)
            return value_136
        else:
            pass
        value_137 = local_t2p_l390_a7b6cdc305_9
        value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137, True)
        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "finalized_", True)
        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_139, True)
        value_141 = not (value_140)
        value_142 = value_141
        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
        value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_143, True)
        if value_144:
            value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
            local_t2p_l398_6356d2a8f4_145 = value_145
            value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "resultEach", True, True)
            local_t2p_l399_3667e9a70a_147 = value_147
            value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isSet2", True, True)
            local_t2p_l400_502dc902b0_149 = value_149
            value_151 = local_t2p_l390_a7b6cdc305_9
            value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
            local_t2p_l401_708029a851_152 = value_152
            value_154 = "finalized_"
            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
            local_t2p_l402_f15f260e94_155 = value_155
            value_157 = True
            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
            local_t2p_l403_6b35d8057f_158 = value_158
            value_160 = local_t2p_l401_708029a851_152
            value_161 = local_t2p_l402_f15f260e94_155
            value_162 = local_t2p_l403_6b35d8057f_158
            value_163 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_160, value_161, value_162, True, True)
            value_164 = local_t2p_l403_6b35d8057f_158
            value_165 = value_164
            value_166 = value_165
            value_167 = local_t2p_l390_a7b6cdc305_9
            value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167, True)
            value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, "scope_", True)
            local_t2p_l404_5f22ac6c13_169 = value_169
            value_171 = "unfinalizedDrafts_"
            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
            local_t2p_l405_1e5446f27f_172 = value_172
            value_174 = local_t2p_l404_5f22ac6c13_169
            value_175 = local_t2p_l405_1e5446f27f_172
            value_176 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_174, value_175, True)
            value_177 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_176, True)
            local_t2p_l406_d8306e591d_177 = value_177
            value_179 = local_t2p_l406_d8306e591d_177
            value_180 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_179, -1.0, True)
            local_t2p_l407_abe4c55afc_180 = value_180
            value_182 = local_t2p_l404_5f22ac6c13_169
            value_183 = local_t2p_l405_1e5446f27f_172
            value_184 = local_t2p_l407_abe4c55afc_180
            value_185 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_182, value_183, value_184, True, True)
            value_186 = local_t2p_l406_d8306e591d_177
            value_187 = value_186
            value_188 = local_t2p_l398_6356d2a8f4_145
            value_189 = local_t2p_l390_a7b6cdc305_9
            value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189, True)
            value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, "copy_", True)
            value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_188, value_191, True)
            value_193 = local_t2p_l399_3667e9a70a_147
            value_194 = local_t2p_l398_6356d2a8f4_145
            value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194, True)
            value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_193, value_195, True)
            value_197 = local_t2p_l400_502dc902b0_149
            value_198 = False
            value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_198,))
            value_200 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_197, value_199, True)
            value_201 = local_t2p_l390_a7b6cdc305_9
            value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201, True)
            value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_202, "type_", True)
            value_204 = 3.0
            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_204,))
            value_206 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_203, value_205, True)
            value_207 = value_206
            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_207,))
            value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_208, True)
            if value_209:
                value_210 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
                value_211 = local_t2p_l398_6356d2a8f4_145
                value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211, True)
                value_213 = _Cell(value_212)
                value_214 = _Vector([value_213], 1)
                local_t2p_l408_0278637f05_214 = _Cell(value_214)
                value_216 = local_t2p_l408_0278637f05_214
                value_217 = value_216
                value_218 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_210, value_217, True)
                local_t2p_l409_9f61996219_218 = value_218
                value_220 = local_t2p_l399_3667e9a70a_147
                value_221 = local_t2p_l409_9f61996219_218
                value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_220, value_221, True)
                value_223 = local_t2p_l409_9f61996219_218
                value_224 = value_223
                value_225 = value_224
                value_226 = local_t2p_l398_6356d2a8f4_145
                value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226, True)
                local_t2p_l410_988862de5b_227 = value_227
                value_229 = local_t2p_l410_988862de5b_227
                value_230 = "clear"
                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_229, value_231, True)
                local_t2p_l411_d1da75cbbd_232 = value_232
                value_234 = local_t2p_l410_988862de5b_227
                value_235 = local_t2p_l411_d1da75cbbd_232
                value_236 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_234, value_235, True)
                local_t2p_l412_d6f2a82f83_236 = value_236
                value_238 = local_t2p_l412_d6f2a82f83_236
                value_239 = local_t2p_l410_988862de5b_227
                value_240 = local_t2p_l411_d1da75cbbd_232
                value_241 = _Vector([], 0)
                local_t2p_l413_db0194291d_241 = _Cell(value_241)
                value_243 = local_t2p_l413_db0194291d_241
                value_244 = value_243
                value_245 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_238, value_239, value_240, value_244, True)
                value_246 = value_245
                value_247 = True
                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                local_t2p_l414_2e85eb511f_248 = value_248
                value_250 = local_t2p_l400_502dc902b0_149
                value_251 = local_t2p_l414_2e85eb511f_248
                value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_250, value_251, True)
                value_253 = local_t2p_l414_2e85eb511f_248
                value_254 = value_253
                value_255 = value_254
            else:
                pass
            def value_256():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_256()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
            value_257 = value_256()
            value_258 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402", "each", 2.0, "", True, True, value_257, True)
            value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_260 = local_t2p_l399_3667e9a70a_147
            value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260, True)
            value_262 = _Cell(value_261)
            value_263 = local_t2p_l386_24bcf44e94_3
            value_264 = _Cell(value_263)
            value_265 = local_t2p_l388_6f31287587_5
            value_266 = _Cell(value_265)
            value_267 = local_t2p_l390_a7b6cdc305_9
            value_268 = _Cell(value_267)
            value_269 = local_t2p_l398_6356d2a8f4_145
            value_270 = _Cell(value_269)
            value_271 = local_t2p_l400_502dc902b0_149
            value_272 = _Cell(value_271)
            def value_273(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5, argument6, argument7, argument8):
                    return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                def clone():
                    value_274 = capture0._value if not capture0._state else capture0.get()
                    value_275 = _storage._copy_e18b50ad06c684(value_274, True)
                    value_276 = _Cell(value_275)
                    value_277 = capture1._value if not capture1._state else capture1.get()
                    value_278 = _storage._copy_e18b50ad06c684(value_277, True)
                    value_279 = _Cell(value_278)
                    value_280 = capture2._value if not capture2._state else capture2.get()
                    value_281 = _Cell(value_280)
                    value_282 = capture3._value if not capture3._state else capture3.get()
                    value_283 = _Cell(value_282)
                    value_284 = capture4._value if not capture4._state else capture4.get()
                    value_285 = _Cell(value_284)
                    return value_273(value_276, value_279, value_281, value_283, value_285)
                return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b), (state, capture0, capture1, capture2, capture3, capture4,))
            value_286 = value_273(value_264, value_266, value_268, value_270, value_272)
            value_287 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_286, True)
            value_288 = _Cell(value_287)
            value_289 = local_t2p_l389_3da7494dc8_7
            value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289, True)
            value_291 = _Cell(value_290)
            value_292 = _Vector([value_262, value_288, value_291], 3)
            local_t2p_l415_301f0c8f2d_292 = _Cell(value_292)
            value_294 = local_t2p_l415_301f0c8f2d_292
            value_295 = value_294
            value_296 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_258, value_259, value_295, "each", True, True)
            def value_297():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_297()
                return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0), (state, ))
            value_298 = value_297()
            value_299 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:11668", "maybeFreeze", 2.0, "", True, True, value_298, True)
            value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_301 = local_t2p_l386_24bcf44e94_3
            value_302 = _Cell(value_301)
            value_303 = local_t2p_l398_6356d2a8f4_145
            value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303, True)
            value_305 = _Cell(value_304)
            value_306 = False
            value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_306,))
            value_308 = _Cell(value_307)
            value_309 = _Vector([value_302, value_305, value_308], 3)
            local_t2p_l416_80449e707c_309 = _Cell(value_309)
            value_311 = local_t2p_l416_80449e707c_309
            value_312 = value_311
            value_313 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_299, value_300, value_312, "maybeFreeze", True, True)
            value_314 = local_t2p_l388_6f31287587_5
            local_t2p_l417_d86c330bbb_314 = value_314
            value_316 = local_t2p_l417_d86c330bbb_314
            value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_316, True)
            if value_317:
                value_319 = local_t2p_l386_24bcf44e94_3
                value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_319, "patches_", True)
                value_318 = value_320
            else:
                value_321 = local_t2p_l417_d86c330bbb_314
                value_318 = value_321
            value_322 = value_318
            value_323 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_322, True)
            if value_323:
                def value_324():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_324()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
                value_325 = value_324()
                value_326 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651", "getPlugin", 1.0, "", True, True, value_325, True)
                value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_328 = "Patches"
                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_328,))
                value_330 = _Cell(value_329)
                value_331 = _Vector([value_330], 1)
                local_t2p_l418_86f5d81ddc_331 = _Cell(value_331)
                value_333 = local_t2p_l418_86f5d81ddc_331
                value_334 = value_333
                value_335 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_326, value_327, value_334, "getPlugin", True, True)
                local_t2p_l419_2e543eb58d_335 = value_335
                value_337 = local_t2p_l419_2e543eb58d_335
                value_338 = "generatePatches_"
                value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_338,))
                value_340 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_337, value_339, True)
                local_t2p_l420_2323411c5e_340 = value_340
                value_342 = local_t2p_l419_2e543eb58d_335
                value_343 = local_t2p_l420_2323411c5e_340
                value_344 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_342, value_343, True)
                local_t2p_l421_8683cd7679_344 = value_344
                value_346 = local_t2p_l421_8683cd7679_344
                value_347 = local_t2p_l419_2e543eb58d_335
                value_348 = local_t2p_l420_2323411c5e_340
                value_349 = local_t2p_l390_a7b6cdc305_9
                value_350 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_349, True)
                value_351 = _Cell(value_350)
                value_352 = local_t2p_l388_6f31287587_5
                value_353 = _Cell(value_352)
                value_354 = local_t2p_l386_24bcf44e94_3
                value_355 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_354, "patches_", True)
                value_356 = _Cell(value_355)
                value_357 = local_t2p_l386_24bcf44e94_3
                value_358 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_357, "inversePatches_", True)
                value_359 = _Cell(value_358)
                value_360 = _Vector([value_351, value_353, value_356, value_359], 4)
                local_t2p_l422_e0d8907585_360 = _Cell(value_360)
                value_362 = local_t2p_l422_e0d8907585_360
                value_363 = value_362
                value_364 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_346, value_347, value_348, value_363, True)
                value_365 = value_364
            else:
                pass
        else:
            pass
        value_366 = local_t2p_l390_a7b6cdc305_9
        value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366, True)
        value_368 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_367, "copy_", True)
        return value_368
        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_369
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245, unit_014911dcc996, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f240a93cc29d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c124031245 = True
    try:
        value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1, "arrayTraps", True)
        local_t2p_l521_fb7dbd9e24_2 = value_2
        value_4 = "set"
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        local_t2p_l522_60f1e343f3_5 = value_5
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_2b34843a8e), (state, ))
        value_8 = value_7()
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", True, True, value_8, True)
        local_t2p_l523_dc52ff6926_9 = value_9
        value_11 = local_t2p_l521_fb7dbd9e24_2
        value_12 = local_t2p_l522_60f1e343f3_5
        value_13 = local_t2p_l523_dc52ff6926_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l523_dc52ff6926_9
        value_16 = value_15
        value_17 = value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7(state, local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7"
    if not _by_value:
        local_t2p_l669_b5eb9cb06d_3 = local_t2p_l669_b5eb9cb06d_3._value if not local_t2p_l669_b5eb9cb06d_3._state else local_t2p_l669_b5eb9cb06d_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_395ee14df7 = True
    try:
        value_5 = local_t2p_l669_b5eb9cb06d_3
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae(state, local_t2p_l732_e28acc78b3_0, local_t2p_l733_6213e045f8_1, local_t2p_l734_5594816b35_2, local_t2p_l735_f2e3b34d93_3, local_t2p_l736_ceda6febf0_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae"
    if not _by_value:
        local_t2p_l736_ceda6febf0_4 = local_t2p_l736_ceda6febf0_4._value if not local_t2p_l736_ceda6febf0_4._state else local_t2p_l736_ceda6febf0_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae = True
    try:
        value_6 = "The plugin for '"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l736_ceda6febf0_4
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_8, True)
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_9, True)
        value_11 = "' has not been loaded into Immer. To enable the plugin, import and call `enable"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = local_t2p_l736_ceda6febf0_4
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_13, True)
        value_15 = "()` when initializing your application."
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_14, value_16, True)
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_12, value_17, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_10, value_18, True)
        return value_19
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, local_t2p_l787_046bc2e8f1_2, local_t2p_l788_cc7389185a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc"
    if not _by_value:
        local_t2p_l785_e1d90031cb_0 = local_t2p_l785_e1d90031cb_0._value if not local_t2p_l785_e1d90031cb_0._state else local_t2p_l785_e1d90031cb_0.get()
        local_t2p_l786_6ad99cade3_1 = local_t2p_l786_6ad99cade3_1._value if not local_t2p_l786_6ad99cade3_1._state else local_t2p_l786_6ad99cade3_1.get()
        local_t2p_l788_cc7389185a_3 = local_t2p_l788_cc7389185a_3._value if not local_t2p_l788_cc7389185a_3._state else local_t2p_l788_cc7389185a_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, unit_51fda80c043a, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc = True
    try:
        value_5 = local_t2p_l786_6ad99cade3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l788_cc7389185a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l785_e1d90031cb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l788_cc7389185a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_f39f6bb0f6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8(state, local_t2p_l951_11288e5c97_0, local_t2p_l952_472874aa9d_1, local_t2p_l953_200146000a_2, local_t2p_l954_f29885f9c6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8"
    if not _by_value:
        local_t2p_l951_11288e5c97_0 = local_t2p_l951_11288e5c97_0._value if not local_t2p_l951_11288e5c97_0._state else local_t2p_l951_11288e5c97_0.get()
        local_t2p_l952_472874aa9d_1 = local_t2p_l952_472874aa9d_1._value if not local_t2p_l952_472874aa9d_1._state else local_t2p_l952_472874aa9d_1.get()
        local_t2p_l954_f29885f9c6_3 = local_t2p_l954_f29885f9c6_3._value if not local_t2p_l954_f29885f9c6_3._state else local_t2p_l954_f29885f9c6_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8, unit_51fda80c043a, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a287e4fd8 = True
    try:
        value_5 = local_t2p_l952_472874aa9d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l954_f29885f9c6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l951_11288e5c97_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l954_f29885f9c6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_094ecfaf2f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e(state, local_t2p_l1106_9c8d00aa3c_0, local_t2p_l1107_9cec19b6df_1, local_t2p_l1108_afe448de57_2, local_t2p_l1109_d7d3661532_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e"
    if not _by_value:
        local_t2p_l1106_9c8d00aa3c_0 = local_t2p_l1106_9c8d00aa3c_0._value if not local_t2p_l1106_9c8d00aa3c_0._state else local_t2p_l1106_9c8d00aa3c_0.get()
        local_t2p_l1107_9cec19b6df_1 = local_t2p_l1107_9cec19b6df_1._value if not local_t2p_l1107_9cec19b6df_1._state else local_t2p_l1107_9cec19b6df_1.get()
        local_t2p_l1108_afe448de57_2 = local_t2p_l1108_afe448de57_2._value if not local_t2p_l1108_afe448de57_2._state else local_t2p_l1108_afe448de57_2.get()
        local_t2p_l1109_d7d3661532_3 = local_t2p_l1109_d7d3661532_3._value if not local_t2p_l1109_d7d3661532_3._state else local_t2p_l1109_d7d3661532_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1777d7253e = True
    try:
        value_5 = local_t2p_l1109_d7d3661532_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1106_9c8d00aa3c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1107_9cec19b6df_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1108_afe448de57_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1109_d7d3661532_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l1109_d7d3661532_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e3a1cb5fb1(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b(state, local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1, local_t2p_l1259_a8d27df13c_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b"
    if not _by_value:
        local_t2p_l1257_e4bec27cc2_0 = local_t2p_l1257_e4bec27cc2_0._value if not local_t2p_l1257_e4bec27cc2_0._state else local_t2p_l1257_e4bec27cc2_0.get()
        local_t2p_l1258_ee2b8dadb8_1 = local_t2p_l1258_ee2b8dadb8_1._value if not local_t2p_l1258_ee2b8dadb8_1._state else local_t2p_l1258_ee2b8dadb8_1.get()
        local_t2p_l1259_a8d27df13c_2 = local_t2p_l1259_a8d27df13c_2._value if not local_t2p_l1259_a8d27df13c_2._state else local_t2p_l1259_a8d27df13c_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_72fb9e340b = True
    try:
        value_4 = local_t2p_l1257_e4bec27cc2_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1258_ee2b8dadb8_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1259_a8d27df13c_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l1259_a8d27df13c_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_162e9b8cd3(state, value_5, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e(state, local_t2p_l1439_1cd52adf1f_0, local_t2p_l1440_c582685831_1, local_t2p_l1441_1104785d51_2, local_t2p_l1442_929abd217e_3, local_t2p_l1443_15e02f24ea_4, local_t2p_l1444_54e75e0d24_5, local_t2p_l1445_e3624a5e63_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e"
    if not _by_value:
        local_t2p_l1439_1cd52adf1f_0 = local_t2p_l1439_1cd52adf1f_0._value if not local_t2p_l1439_1cd52adf1f_0._state else local_t2p_l1439_1cd52adf1f_0.get()
        local_t2p_l1440_c582685831_1 = local_t2p_l1440_c582685831_1._value if not local_t2p_l1440_c582685831_1._state else local_t2p_l1440_c582685831_1.get()
        local_t2p_l1441_1104785d51_2 = local_t2p_l1441_1104785d51_2._value if not local_t2p_l1441_1104785d51_2._state else local_t2p_l1441_1104785d51_2.get()
        local_t2p_l1442_929abd217e_3 = local_t2p_l1442_929abd217e_3._value if not local_t2p_l1442_929abd217e_3._state else local_t2p_l1442_929abd217e_3.get()
        local_t2p_l1443_15e02f24ea_4 = local_t2p_l1443_15e02f24ea_4._value if not local_t2p_l1443_15e02f24ea_4._state else local_t2p_l1443_15e02f24ea_4.get()
        local_t2p_l1445_e3624a5e63_6 = local_t2p_l1445_e3624a5e63_6._value if not local_t2p_l1445_e3624a5e63_6._state else local_t2p_l1445_e3624a5e63_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e, unit_36bf0d881db7, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f7752b96e = True
    try:
        value_8 = local_t2p_l1439_1cd52adf1f_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1440_c582685831_1
        value_11 = local_t2p_l1441_1104785d51_2
        value_12 = local_t2p_l1445_e3624a5e63_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1442_929abd217e_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1443_15e02f24ea_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1445_e3624a5e63_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_1a504c2991(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383(state, local_t2p_l2048_d7dbde51e2_0, local_t2p_l2049_64bdd6372b_1, local_t2p_l2050_4153e5699b_2, local_t2p_l2051_e7ca4a2013_3, local_t2p_l2052_3fc2f58468_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383"
    if not _by_value:
        local_t2p_l2048_d7dbde51e2_0 = local_t2p_l2048_d7dbde51e2_0._value if not local_t2p_l2048_d7dbde51e2_0._state else local_t2p_l2048_d7dbde51e2_0.get()
        local_t2p_l2049_64bdd6372b_1 = local_t2p_l2049_64bdd6372b_1._value if not local_t2p_l2049_64bdd6372b_1._state else local_t2p_l2049_64bdd6372b_1.get()
        local_t2p_l2050_4153e5699b_2 = local_t2p_l2050_4153e5699b_2._value if not local_t2p_l2050_4153e5699b_2._state else local_t2p_l2050_4153e5699b_2.get()
        local_t2p_l2052_3fc2f58468_4 = local_t2p_l2052_3fc2f58468_4._value if not local_t2p_l2052_3fc2f58468_4._state else local_t2p_l2052_3fc2f58468_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383, unit_51fda80c043a, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4bf965a383 = True
    try:
        value_6 = local_t2p_l2048_d7dbde51e2_0
        value_7 = local_t2p_l2052_3fc2f58468_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2049_64bdd6372b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2050_4153e5699b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2052_3fc2f58468_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_a0364d7ebe(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e(state, local_t2p_l2312_39f143f72d_0, local_t2p_l2313_f76e56e56b_1, local_t2p_l2314_7dab02c903_2, local_t2p_l2315_05af16211f_3, local_t2p_l2316_c84f0e425d_4, local_t2p_l2317_ae34ba79f8_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e"
    if not _by_value:
        local_t2p_l2312_39f143f72d_0 = local_t2p_l2312_39f143f72d_0._value if not local_t2p_l2312_39f143f72d_0._state else local_t2p_l2312_39f143f72d_0.get()
        local_t2p_l2313_f76e56e56b_1 = local_t2p_l2313_f76e56e56b_1._value if not local_t2p_l2313_f76e56e56b_1._state else local_t2p_l2313_f76e56e56b_1.get()
        local_t2p_l2314_7dab02c903_2 = local_t2p_l2314_7dab02c903_2._value if not local_t2p_l2314_7dab02c903_2._state else local_t2p_l2314_7dab02c903_2.get()
        local_t2p_l2315_05af16211f_3 = local_t2p_l2315_05af16211f_3._value if not local_t2p_l2315_05af16211f_3._state else local_t2p_l2315_05af16211f_3.get()
        local_t2p_l2316_c84f0e425d_4 = local_t2p_l2316_c84f0e425d_4._value if not local_t2p_l2316_c84f0e425d_4._state else local_t2p_l2316_c84f0e425d_4.get()
        local_t2p_l2317_ae34ba79f8_5 = local_t2p_l2317_ae34ba79f8_5._value if not local_t2p_l2317_ae34ba79f8_5._state else local_t2p_l2317_ae34ba79f8_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e, unit_51fda80c043a, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e = True
    try:
        value_7 = local_t2p_l2312_39f143f72d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2313_f76e56e56b_1
        value_10 = local_t2p_l2314_7dab02c903_2
        value_11 = local_t2p_l2316_c84f0e425d_4
        value_12 = local_t2p_l2315_05af16211f_3
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2317_ae34ba79f8_5
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l2317_ae34ba79f8_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f1d8794a0a(state, value_8, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd(state, local_t2p_l2364_b0aa43fb22_0, local_t2p_l2365_28709fb8c6_1, local_t2p_l2366_fa80a698da_2, local_t2p_l2367_4ccd34bbf2_3, local_t2p_l2368_391cf6e2d5_4, local_t2p_l2369_25b630f2fa_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd"
    if not _by_value:
        local_t2p_l2364_b0aa43fb22_0 = local_t2p_l2364_b0aa43fb22_0._value if not local_t2p_l2364_b0aa43fb22_0._state else local_t2p_l2364_b0aa43fb22_0.get()
        local_t2p_l2365_28709fb8c6_1 = local_t2p_l2365_28709fb8c6_1._value if not local_t2p_l2365_28709fb8c6_1._state else local_t2p_l2365_28709fb8c6_1.get()
        local_t2p_l2366_fa80a698da_2 = local_t2p_l2366_fa80a698da_2._value if not local_t2p_l2366_fa80a698da_2._state else local_t2p_l2366_fa80a698da_2.get()
        local_t2p_l2367_4ccd34bbf2_3 = local_t2p_l2367_4ccd34bbf2_3._value if not local_t2p_l2367_4ccd34bbf2_3._state else local_t2p_l2367_4ccd34bbf2_3.get()
        local_t2p_l2369_25b630f2fa_5 = local_t2p_l2369_25b630f2fa_5._value if not local_t2p_l2369_25b630f2fa_5._state else local_t2p_l2369_25b630f2fa_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd, unit_51fda80c043a, unit_d3902b21be09
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_caff79b6dd = True
    try:
        value_7 = local_t2p_l2364_b0aa43fb22_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2365_28709fb8c6_1
        value_10 = local_t2p_l2369_25b630f2fa_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2366_fa80a698da_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2367_4ccd34bbf2_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2369_25b630f2fa_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_c7945baf52(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696(state, local_t2p_l2914_77a2e458a7_0, local_t2p_l2915_36d60b393e_1, local_t2p_l2916_b1498708fd_2, local_t2p_l2917_e0050da074_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696"
    if not _by_value:
        local_t2p_l2914_77a2e458a7_0 = local_t2p_l2914_77a2e458a7_0._value if not local_t2p_l2914_77a2e458a7_0._state else local_t2p_l2914_77a2e458a7_0.get()
        local_t2p_l2915_36d60b393e_1 = local_t2p_l2915_36d60b393e_1._value if not local_t2p_l2915_36d60b393e_1._state else local_t2p_l2915_36d60b393e_1.get()
        local_t2p_l2917_e0050da074_3 = local_t2p_l2917_e0050da074_3._value if not local_t2p_l2917_e0050da074_3._state else local_t2p_l2917_e0050da074_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696, unit_36bf0d881db7, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696 = True
    try:
        value_5 = local_t2p_l2915_36d60b393e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2917_e0050da074_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2914_77a2e458a7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2917_e0050da074_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_34d47b3a53(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_0e70ab304f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e, unit_014911dcc996, unit_2bc0b27e3f94, unit_5f1acd6a945c, unit_c3722fe670d9, unit_e2be5241c219, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b9e846101e = True
    try:
        value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23(state)
            def clone():
                return value_2()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_dc94c1df23), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546(state)
            def clone():
                return value_4()
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_32fde44546), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880(state)
            def clone():
                return value_8()
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6(state)
            def clone():
                return value_10()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_ff27e9b1a6), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d769b54274 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "currentScope", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e59c0e1a43 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "produce", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_dab4a34949 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "setUseStrictShallowCopy", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6ad4baa926 = True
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
