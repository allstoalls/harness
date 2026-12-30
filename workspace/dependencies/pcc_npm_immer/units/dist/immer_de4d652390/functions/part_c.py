# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236(state, local_t2p_l423_fc274b76e1_0, local_t2p_l424_7b20a309d4_1, local_t2p_l425_ecf64a3b95_2, local_t2p_l426_7af04a8f4d_3, local_t2p_l427_7597dba74e_4, local_t2p_l428_bb839307d8_5, local_t2p_l429_566fb868c4_6, local_t2p_l430_688a88d892_7, local_t2p_l431_a3c7a6ae7b_8, local_t2p_l432_a407c87dff_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236"
    if not _by_value:
        local_t2p_l426_7af04a8f4d_3 = local_t2p_l426_7af04a8f4d_3._value if not local_t2p_l426_7af04a8f4d_3._state else local_t2p_l426_7af04a8f4d_3.get()
        local_t2p_l427_7597dba74e_4 = local_t2p_l427_7597dba74e_4._value if not local_t2p_l427_7597dba74e_4._state else local_t2p_l427_7597dba74e_4.get()
        local_t2p_l428_bb839307d8_5 = local_t2p_l428_bb839307d8_5._value if not local_t2p_l428_bb839307d8_5._state else local_t2p_l428_bb839307d8_5.get()
        local_t2p_l429_566fb868c4_6 = local_t2p_l429_566fb868c4_6._value if not local_t2p_l429_566fb868c4_6._state else local_t2p_l429_566fb868c4_6.get()
        local_t2p_l430_688a88d892_7 = local_t2p_l430_688a88d892_7._value if not local_t2p_l430_688a88d892_7._state else local_t2p_l430_688a88d892_7.get()
        local_t2p_l431_a3c7a6ae7b_8 = local_t2p_l431_a3c7a6ae7b_8._value if not local_t2p_l431_a3c7a6ae7b_8._state else local_t2p_l431_a3c7a6ae7b_8.get()
        local_t2p_l432_a407c87dff_9 = local_t2p_l432_a407c87dff_9._value if not local_t2p_l432_a407c87dff_9._state else local_t2p_l432_a407c87dff_9.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236, unit_014911dcc996, unit_36bf0d881db7, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e2be5241c219, unit_e3b8b841a18a, unit_eb829ee37b31, unit_f240a93cc29d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236 = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "childIsFrozen", False, True)
        local_t2p_l433_9754cc4ce1_11 = value_11
        value_13 = local_t2p_l430_688a88d892_7
        value_14 = _Cell(value_13)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_16 = _Cell(value_15)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_14, value_16)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_21
        else:
            pass
        value_22 = local_t2p_l430_688a88d892_7
        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = "object"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_27, True)
        value_29 = not (value_28)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        local_t2p_l434_82ee72bd7a_31 = value_31
        value_33 = local_t2p_l434_82ee72bd7a_31
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_36 = local_t2p_l432_a407c87dff_9
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
            value_38 = not (value_37)
            value_39 = value_38
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
            value_35 = value_40
        else:
            value_41 = local_t2p_l434_82ee72bd7a_31
            value_35 = value_41
        value_42 = value_35
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_44
        else:
            pass
        value_45 = local_t2p_l433_9754cc4ce1_11
        def value_46():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_46()
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_98ae698aa8), (state, ))
        value_47 = value_46()
        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6486", "isFrozen", 1.0, "", True, True, value_47, True)
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_50 = local_t2p_l430_688a88d892_7
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l435_db9aa165d2_52 = _Cell(value_52)
        value_54 = local_t2p_l435_db9aa165d2_52
        value_55 = value_54
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_48, value_49, value_55, "isFrozen", True, True)
        value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_56, True)
        value_58 = local_t2p_l433_9754cc4ce1_11
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        local_t2p_l436_f9299e6a57_59 = value_59
        value_61 = local_t2p_l436_f9299e6a57_59
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
        if value_62:
            value_64 = local_t2p_l432_a407c87dff_9
            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
            value_66 = not (value_65)
            value_67 = value_66
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
            value_63 = value_68
        else:
            value_69 = local_t2p_l436_f9299e6a57_59
            value_63 = value_69
        value_70 = value_63
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
        if value_71:
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_72
        else:
            pass
        value_73 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "NODE_ENV", True)
        value_75 = "production"
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
        value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_74, value_76, True)
        value_78 = not (value_77)
        value_79 = value_78
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
        local_t2p_l437_889804e607_80 = value_80
        value_82 = local_t2p_l437_889804e607_80
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
        if value_83:
            value_85 = local_t2p_l430_688a88d892_7
            value_86 = local_t2p_l428_bb839307d8_5
            value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_85, value_86, True)
            value_88 = value_87
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
            value_84 = value_89
        else:
            value_90 = local_t2p_l437_889804e607_80
            value_84 = value_90
        value_91 = value_84
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
        if value_92:
            def value_93():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_93()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_94 = value_93()
            value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_94, True)
            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_97 = 5.0
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
            value_99 = _Cell(value_98)
            value_100 = _Vector([value_99], 1)
            local_t2p_l438_aa2616c465_100 = _Cell(value_100)
            value_102 = local_t2p_l438_aa2616c465_100
            value_103 = value_102
            value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_95, value_96, value_103, "die", True, True)
        else:
            pass
        def value_105():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_105()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
        value_106 = value_105()
        value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_106, True)
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_109 = local_t2p_l430_688a88d892_7
        value_110 = _Cell(value_109)
        value_111 = _Vector([value_110], 1)
        local_t2p_l439_3c123da189_111 = _Cell(value_111)
        value_113 = local_t2p_l439_3c123da189_111
        value_114 = value_113
        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_107, value_108, value_114, "isDraft", True, True)
        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_115, True)
        if value_116:
            value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "path", False, True)
            local_t2p_l440_8d797c0d3a_117 = value_117
            value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "res", False, True)
            local_t2p_l441_8510a59661_119 = value_119
            value_121 = local_t2p_l440_8d797c0d3a_117
            value_122 = local_t2p_l431_a3c7a6ae7b_8
            local_t2p_l442_981916214f_122 = _Cell(value_122)
            while True:
                value_124 = True
                if not value_124:
                    break
                try:
                    value_125 = local_t2p_l442_981916214f_122._value if not local_t2p_l442_981916214f_122._state else local_t2p_l442_981916214f_122.get()
                    value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_125, True)
                    if value_126:
                        value_127 = local_t2p_l427_7597dba74e_4
                        local_t2p_l442_981916214f_122._value = value_127
                        local_t2p_l442_981916214f_122._state = 0
                    else:
                        raise _Break()
                    value_128 = local_t2p_l442_981916214f_122._value if not local_t2p_l442_981916214f_122._state else local_t2p_l442_981916214f_122.get()
                    value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_128, True)
                    if value_129:
                        value_130 = local_t2p_l427_7597dba74e_4
                        value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, "type_", True)
                        value_132 = 3.0
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_132,))
                        value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_131, value_133, True)
                        value_135 = not (value_134)
                        value_136 = value_135
                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
                        local_t2p_l442_981916214f_122._value = value_137
                        local_t2p_l442_981916214f_122._state = 0
                    else:
                        raise _Break()
                    value_138 = local_t2p_l442_981916214f_122._value if not local_t2p_l442_981916214f_122._state else local_t2p_l442_981916214f_122.get()
                    value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138, True)
                    if value_139:
                        def value_140():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_140()
                            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7), (state, ))
                        value_141 = value_140()
                        value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3913", "has", 2.0, "", True, True, value_141, True)
                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_144 = local_t2p_l427_7597dba74e_4
                        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "assigned_", True)
                        value_146 = _Cell(value_145)
                        value_147 = local_t2p_l429_566fb868c4_6
                        value_148 = _Cell(value_147)
                        value_149 = _Vector([value_146, value_148], 2)
                        local_t2p_l443_7cdff1acde_149 = _Cell(value_149)
                        value_151 = local_t2p_l443_7cdff1acde_149
                        value_152 = value_151
                        value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_142, value_143, value_152, "has", True, True)
                        value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_153, True)
                        value_155 = not (value_154)
                        value_156 = value_155
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                        local_t2p_l442_981916214f_122._value = value_157
                        local_t2p_l442_981916214f_122._state = 0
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
            value_158 = local_t2p_l442_981916214f_122._value if not local_t2p_l442_981916214f_122._state else local_t2p_l442_981916214f_122.get()
            value_159 = value_158
            value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_159, True)
            if value_160:
                value_162 = local_t2p_l431_a3c7a6ae7b_8
                local_t2p_l444_0c7325cf67_162 = value_162
                value_164 = local_t2p_l444_0c7325cf67_162
                value_165 = "concat"
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_164, value_166, True)
                local_t2p_l445_8af2c7bced_167 = value_167
                value_169 = local_t2p_l444_0c7325cf67_162
                value_170 = local_t2p_l445_8af2c7bced_167
                value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_170, True)
                local_t2p_l446_a340583acc_171 = value_171
                value_173 = local_t2p_l446_a340583acc_171
                value_174 = local_t2p_l444_0c7325cf67_162
                value_175 = local_t2p_l445_8af2c7bced_167
                value_176 = local_t2p_l429_566fb868c4_6
                value_177 = _Cell(value_176)
                value_178 = _Vector([value_177], 1)
                local_t2p_l447_55e12650b7_178 = _Cell(value_178)
                value_180 = local_t2p_l447_55e12650b7_178
                value_181 = value_180
                value_182 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_173, value_174, value_175, value_181, True)
                value_183 = value_182
                value_161 = value_183
            else:
                value_184 = 0.0
                value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_184,))
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_187 = value_186
                value_161 = value_187
            value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_161, True)
            value_189 = local_t2p_l441_8510a59661_119
            def value_190():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_190()
                return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7), (state, ))
            value_191 = value_190()
            value_192 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8901", "finalize", 3.0, "", True, True, value_191, True)
            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_194 = local_t2p_l426_7af04a8f4d_3
            value_195 = _Cell(value_194)
            value_196 = local_t2p_l430_688a88d892_7
            value_197 = _Cell(value_196)
            value_198 = local_t2p_l440_8d797c0d3a_117
            value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198, True)
            value_200 = _Cell(value_199)
            value_201 = _Vector([value_195, value_197, value_200], 3)
            local_t2p_l448_5962b1b3fa_201 = _Cell(value_201)
            value_203 = local_t2p_l448_5962b1b3fa_201
            value_204 = value_203
            value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_192, value_193, value_204, "finalize", True, True)
            value_206 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_189, value_205, True)
            def value_207():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_207()
                return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_80ead54573), (state, ))
            value_208 = value_207()
            value_209 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4165", "set", 3.0, "", True, True, value_208, True)
            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_211 = local_t2p_l428_bb839307d8_5
            value_212 = _Cell(value_211)
            value_213 = local_t2p_l429_566fb868c4_6
            value_214 = _Cell(value_213)
            value_215 = local_t2p_l441_8510a59661_119
            value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215, True)
            value_217 = _Cell(value_216)
            value_218 = _Vector([value_212, value_214, value_217], 3)
            local_t2p_l449_a4336b834a_218 = _Cell(value_218)
            value_220 = local_t2p_l449_a4336b834a_218
            value_221 = value_220
            value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_209, value_210, value_221, "set", True, True)
            def value_223():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_223()
                return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
            value_224 = value_223()
            value_225 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_224, True)
            value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_227 = local_t2p_l441_8510a59661_119
            value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227, True)
            value_229 = _Cell(value_228)
            value_230 = _Vector([value_229], 1)
            local_t2p_l450_ac16e4845a_230 = _Cell(value_230)
            value_232 = local_t2p_l450_ac16e4845a_230
            value_233 = value_232
            value_234 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_225, value_226, value_233, "isDraft", True, True)
            value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_234, True)
            if value_235:
                value_236 = local_t2p_l426_7af04a8f4d_3
                local_t2p_l451_be64301109_236 = value_236
                value_238 = "canAutoFreeze_"
                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                local_t2p_l452_bb5b1c697e_239 = value_239
                value_241 = False
                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_241,))
                local_t2p_l453_89415d9cf4_242 = value_242
                value_244 = local_t2p_l451_be64301109_236
                value_245 = local_t2p_l452_bb5b1c697e_239
                value_246 = local_t2p_l453_89415d9cf4_242
                value_247 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_244, value_245, value_246, True, True)
                value_248 = local_t2p_l453_89415d9cf4_242
                value_249 = value_248
                value_250 = value_249
            else:
                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_251
        else:
            value_252 = local_t2p_l432_a407c87dff_9
            value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_252, True)
            if value_253:
                value_254 = local_t2p_l428_bb839307d8_5
                local_t2p_l454_5c168e2a85_254 = value_254
                value_256 = local_t2p_l454_5c168e2a85_254
                value_257 = "add"
                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                value_259 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_256, value_258, True)
                local_t2p_l455_0676711305_259 = value_259
                value_261 = local_t2p_l454_5c168e2a85_254
                value_262 = local_t2p_l455_0676711305_259
                value_263 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_261, value_262, True)
                local_t2p_l456_b9221b7e47_263 = value_263
                value_265 = local_t2p_l456_b9221b7e47_263
                value_266 = local_t2p_l454_5c168e2a85_254
                value_267 = local_t2p_l455_0676711305_259
                value_268 = local_t2p_l430_688a88d892_7
                value_269 = _Cell(value_268)
                value_270 = _Vector([value_269], 1)
                local_t2p_l457_5c93c63624_270 = _Cell(value_270)
                value_272 = local_t2p_l457_5c93c63624_270
                value_273 = value_272
                value_274 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_265, value_266, value_267, value_273, True)
                value_275 = value_274
            else:
                pass
        def value_276():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_276()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
        value_277 = value_276()
        value_278 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_277, True)
        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_280 = local_t2p_l430_688a88d892_7
        value_281 = _Cell(value_280)
        value_282 = _Vector([value_281], 1)
        local_t2p_l458_738c2d6f83_282 = _Cell(value_282)
        value_284 = local_t2p_l458_738c2d6f83_282
        value_285 = value_284
        value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_278, value_279, value_285, "isDraftable", True, True)
        local_t2p_l459_f025a8fe43_286 = value_286
        value_288 = local_t2p_l459_f025a8fe43_286
        value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_288, True)
        if value_289:
            value_291 = local_t2p_l433_9754cc4ce1_11
            value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291, True)
            value_293 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_292, True)
            value_294 = not (value_293)
            value_295 = value_294
            value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_295,))
            value_290 = value_296
        else:
            value_297 = local_t2p_l459_f025a8fe43_286
            value_290 = value_297
        value_298 = value_290
        value_299 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_298, True)
        if value_299:
            value_300 = local_t2p_l426_7af04a8f4d_3
            value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_300, "immer_", True)
            value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_301, "autoFreeze_", True)
            value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_302, True)
            value_304 = not (value_303)
            value_305 = value_304
            value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_305,))
            local_t2p_l460_9b507ad7c4_306 = value_306
            value_308 = local_t2p_l460_9b507ad7c4_306
            value_309 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_308, True)
            if value_309:
                value_311 = local_t2p_l426_7af04a8f4d_3
                value_312 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_311, "unfinalizedDrafts_", True)
                value_313 = 1.0
                value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_313,))
                value_315 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_312, value_314, "Lt", True)
                value_316 = value_315
                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
                value_310 = value_317
            else:
                value_318 = local_t2p_l460_9b507ad7c4_306
                value_310 = value_318
            value_319 = value_310
            value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_319, True)
            if value_320:
                value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_321
            else:
                pass
            value_322 = local_t2p_l427_7597dba74e_4
            local_t2p_l461_2459c399db_322 = _Cell(value_322)
            while True:
                value_324 = True
                if not value_324:
                    break
                try:
                    value_325 = local_t2p_l461_2459c399db_322._value if not local_t2p_l461_2459c399db_322._state else local_t2p_l461_2459c399db_322.get()
                    value_326 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_325, True)
                    if value_326:
                        value_327 = local_t2p_l427_7597dba74e_4
                        value_328 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_327, "base_", True)
                        local_t2p_l461_2459c399db_322._value = value_328
                        local_t2p_l461_2459c399db_322._state = 0
                    else:
                        raise _Break()
                    value_329 = local_t2p_l461_2459c399db_322._value if not local_t2p_l461_2459c399db_322._state else local_t2p_l461_2459c399db_322.get()
                    value_330 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_329, True)
                    if value_330:
                        value_331 = local_t2p_l427_7597dba74e_4
                        value_332 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_331, "base_", True)
                        value_333 = local_t2p_l429_566fb868c4_6
                        value_334 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_332, value_333, True)
                        value_335 = local_t2p_l430_688a88d892_7
                        value_336 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_334, value_335, True)
                        value_337 = value_336
                        value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_337,))
                        local_t2p_l461_2459c399db_322._value = value_338
                        local_t2p_l461_2459c399db_322._state = 0
                    else:
                        raise _Break()
                    value_339 = local_t2p_l461_2459c399db_322._value if not local_t2p_l461_2459c399db_322._state else local_t2p_l461_2459c399db_322.get()
                    value_340 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_339, True)
                    if value_340:
                        value_341 = local_t2p_l433_9754cc4ce1_11
                        value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341, True)
                        local_t2p_l461_2459c399db_322._value = value_342
                        local_t2p_l461_2459c399db_322._state = 0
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
            value_343 = local_t2p_l461_2459c399db_322._value if not local_t2p_l461_2459c399db_322._state else local_t2p_l461_2459c399db_322.get()
            value_344 = value_343
            value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_344, True)
            if value_345:
                value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_346
            else:
                pass
            def value_347():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_347()
                return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7), (state, ))
            value_348 = value_347()
            value_349 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8901", "finalize", 3.0, "", True, True, value_348, True)
            value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_351 = local_t2p_l426_7af04a8f4d_3
            value_352 = _Cell(value_351)
            value_353 = local_t2p_l430_688a88d892_7
            value_354 = _Cell(value_353)
            value_355 = _Vector([value_352, value_354], 2)
            local_t2p_l462_8dbc4a143e_355 = _Cell(value_355)
            value_357 = local_t2p_l462_8dbc4a143e_355
            value_358 = value_357
            value_359 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_349, value_350, value_358, "finalize", True, True)
            value_360 = local_t2p_l427_7597dba74e_4
            value_361 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_360, True)
            value_362 = not (value_361)
            value_363 = value_362
            value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_363,))
            local_t2p_l463_04970c883d_364 = value_364
            value_366 = local_t2p_l463_04970c883d_364
            value_367 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_366, True)
            if value_367:
                value_369 = local_t2p_l463_04970c883d_364
                value_368 = value_369
            else:
                value_370 = local_t2p_l427_7597dba74e_4
                value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_370, "scope_", True)
                value_372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_371, "parent_", True)
                value_373 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_372, True)
                value_374 = not (value_373)
                value_375 = value_374
                value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_375,))
                value_368 = value_376
            value_377 = value_368
            local_t2p_l464_06b95a23fa_377 = _Cell(value_377)
            while True:
                value_379 = True
                if not value_379:
                    break
                try:
                    value_380 = local_t2p_l464_06b95a23fa_377._value if not local_t2p_l464_06b95a23fa_377._state else local_t2p_l464_06b95a23fa_377.get()
                    value_381 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_380, True)
                    if value_381:
                        value_382 = local_t2p_l429_566fb868c4_6
                        value_383 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_382, True)
                        value_384 = value_383
                        value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_384,))
                        value_386 = "symbol"
                        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
                        value_388 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_385, value_387, True)
                        value_389 = not (value_388)
                        value_390 = value_389
                        value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_390,))
                        local_t2p_l464_06b95a23fa_377._value = value_391
                        local_t2p_l464_06b95a23fa_377._state = 0
                    else:
                        raise _Break()
                    value_392 = local_t2p_l464_06b95a23fa_377._value if not local_t2p_l464_06b95a23fa_377._state else local_t2p_l464_06b95a23fa_377.get()
                    value_393 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_392, True)
                    if value_393:
                        def value_394():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_394()
                            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
                        value_395 = value_394()
                        value_396 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529", "isMap", 1.0, "", True, True, value_395, True)
                        value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_398 = local_t2p_l428_bb839307d8_5
                        value_399 = _Cell(value_398)
                        value_400 = _Vector([value_399], 1)
                        local_t2p_l465_674f3ec0aa_400 = _Cell(value_400)
                        value_402 = local_t2p_l465_674f3ec0aa_400
                        value_403 = value_402
                        value_404 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_396, value_397, value_403, "isMap", True, True)
                        value_405 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_404, True)
                        if value_405:
                            value_407 = local_t2p_l428_bb839307d8_5
                            local_t2p_l466_b2a921a891_407 = value_407
                            value_409 = local_t2p_l466_b2a921a891_407
                            value_410 = "has"
                            value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                            value_412 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_409, value_411, True)
                            local_t2p_l467_77efe3b9a4_412 = value_412
                            value_414 = local_t2p_l466_b2a921a891_407
                            value_415 = local_t2p_l467_77efe3b9a4_412
                            value_416 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_414, value_415, True)
                            local_t2p_l468_2160f67ed6_416 = value_416
                            value_418 = local_t2p_l468_2160f67ed6_416
                            value_419 = local_t2p_l466_b2a921a891_407
                            value_420 = local_t2p_l467_77efe3b9a4_412
                            value_421 = local_t2p_l429_566fb868c4_6
                            value_422 = _Cell(value_421)
                            value_423 = _Vector([value_422], 1)
                            local_t2p_l469_aa49a37ac2_423 = _Cell(value_423)
                            value_425 = local_t2p_l469_aa49a37ac2_423
                            value_426 = value_425
                            value_427 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_418, value_419, value_420, value_426, True)
                            value_428 = value_427
                            value_406 = value_428
                        else:
                            value_429 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            value_430 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_429, "prototype", True)
                            value_431 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_430, "propertyIsEnumerable", True)
                            local_t2p_l470_0dc2b312c2_431 = value_431
                            value_433 = local_t2p_l470_0dc2b312c2_431
                            value_434 = "call"
                            value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                            value_436 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_433, value_435, True)
                            local_t2p_l471_c83676c4ec_436 = value_436
                            value_438 = local_t2p_l470_0dc2b312c2_431
                            value_439 = local_t2p_l471_c83676c4ec_436
                            value_440 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_438, value_439, True)
                            local_t2p_l472_0e053d156a_440 = value_440
                            value_442 = local_t2p_l472_0e053d156a_440
                            value_443 = local_t2p_l470_0dc2b312c2_431
                            value_444 = local_t2p_l471_c83676c4ec_436
                            value_445 = local_t2p_l428_bb839307d8_5
                            value_446 = _Cell(value_445)
                            value_447 = local_t2p_l429_566fb868c4_6
                            value_448 = _Cell(value_447)
                            value_449 = _Vector([value_446, value_448], 2)
                            local_t2p_l473_c953517ffb_449 = _Cell(value_449)
                            value_451 = local_t2p_l473_c953517ffb_449
                            value_452 = value_451
                            value_453 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_442, value_443, value_444, value_452, True)
                            value_454 = value_453
                            value_406 = value_454
                        local_t2p_l464_06b95a23fa_377._value = value_406
                        local_t2p_l464_06b95a23fa_377._state = 0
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
            value_455 = local_t2p_l464_06b95a23fa_377._value if not local_t2p_l464_06b95a23fa_377._state else local_t2p_l464_06b95a23fa_377.get()
            value_456 = value_455
            value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_456, True)
            if value_457:
                def value_458():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_458()
                    return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0), (state, ))
                value_459 = value_458()
                value_460 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:11668", "maybeFreeze", 2.0, "", True, True, value_459, True)
                value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_462 = local_t2p_l426_7af04a8f4d_3
                value_463 = _Cell(value_462)
                value_464 = local_t2p_l430_688a88d892_7
                value_465 = _Cell(value_464)
                value_466 = _Vector([value_463, value_465], 2)
                local_t2p_l474_1c07885d0b_466 = _Cell(value_466)
                value_468 = local_t2p_l474_1c07885d0b_466
                value_469 = value_468
                value_470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_460, value_461, value_469, "maybeFreeze", True, True)
            else:
                pass
        else:
            pass
        value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_471
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169, unit_014911dcc996, unit_73e301235121, unit_96befe66df6e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bb3a778169 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e925f87c94), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3402", "each", 2.0, "", True, True, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "objectTraps", True)
        value_7 = _Cell(value_6)
        def value_8():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_8()
            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_3f085fc423), (state, ))
        value_9 = value_8()
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_7, value_11], 2)
        local_t2p_l517_0d317d136f_12 = _Cell(value_12)
        value_14 = local_t2p_l517_0d317d136f_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_3, value_4, value_15, "each", True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427(state) -> None:
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427, unit_014911dcc996, unit_2bc0b27e3f94, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aa8f255427 = True
    try:
        value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1, "arrayTraps", True)
        local_t2p_l518_0660c091ee_2 = value_2
        value_4 = "deleteProperty"
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        local_t2p_l519_8cffd8b1b1_5 = value_5
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_58b8bc2c34), (state, ))
        value_8 = value_7()
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", True, True, value_8, True)
        local_t2p_l520_24a0ed1c81_9 = value_9
        value_11 = local_t2p_l518_0660c091ee_2
        value_12 = local_t2p_l519_8cffd8b1b1_5
        value_13 = local_t2p_l520_24a0ed1c81_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l520_24a0ed1c81_9
        value_16 = value_15
        value_17 = value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064(state, local_t2p_l600_fe6a3b0fe8_0, local_t2p_l601_17bd24895f_1, local_t2p_l602_35ad8f350d_2, local_t2p_l603_659002e41b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064"
    if not _by_value:
        local_t2p_l603_659002e41b_3 = local_t2p_l603_659002e41b_3._value if not local_t2p_l603_659002e41b_3._state else local_t2p_l603_659002e41b_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064, unit_73e301235121, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a3f5c78ce292, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e182154064 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1b4c740200), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2292", "isDraft", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l603_659002e41b_3
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l604_5c73495b6a_11 = _Cell(value_11)
        value_13 = local_t2p_l604_5c73495b6a_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "isDraft", True, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        value_17 = not (value_16)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            def value_21():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_21()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_22 = value_21()
            value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_22, True)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = 10.0
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l603_659002e41b_3
            value_29 = _Cell(value_28)
            value_30 = _Vector([value_27, value_29], 2)
            local_t2p_l605_f3210bc4db_30 = _Cell(value_30)
            value_32 = local_t2p_l605_f3210bc4db_30
            value_33 = value_32
            value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_33, "die", True, True)
        else:
            pass
        def value_35():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_35()
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56), (state, ))
        value_36 = value_35()
        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22891", "currentImpl", 1.0, "", True, True, value_36, True)
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_39 = local_t2p_l603_659002e41b_3
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l606_548bfca67e_41 = _Cell(value_41)
        value_43 = local_t2p_l606_548bfca67e_41
        value_44 = value_43
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_37, value_38, value_44, "currentImpl", True, True)
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695(state, local_t2p_l741_e8080ec6eb_0, local_t2p_l742_10aee942ea_1, local_t2p_l743_aba8945b7f_2, local_t2p_l744_2ee26dfba0_3, local_t2p_l745_f8b0d923a9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695"
    if not _by_value:
        local_t2p_l745_f8b0d923a9_4 = local_t2p_l745_f8b0d923a9_4._value if not local_t2p_l745_f8b0d923a9_4._state else local_t2p_l745_f8b0d923a9_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695 = True
    try:
        value_6 = "produce can only be called on things that are draftable: plain objects, arrays, Map, Set or classes that are marked with '[immerable]: true'. Got '"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l745_f8b0d923a9_4
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_8, True)
        value_10 = "'"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_9, value_11, True)
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_12, True)
        return value_13
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38(state, local_t2p_l759_cb36c8a1f3_0, local_t2p_l760_affd952862_1, local_t2p_l761_f1fa3d661f_2, local_t2p_l762_958dc011ef_3, local_t2p_l763_8a8c0ae1d2_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38"
    if not _by_value:
        local_t2p_l763_8a8c0ae1d2_4 = local_t2p_l763_8a8c0ae1d2_4._value if not local_t2p_l763_8a8c0ae1d2_4._state else local_t2p_l763_8a8c0ae1d2_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38 = True
    try:
        value_6 = "'current' expects a draft, got: "
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l763_8a8c0ae1d2_4
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_8, True)
        value_10 = ""
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_9, value_11, True)
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_12, True)
        return value_13
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6(state, local_t2p_l935_a115a2bb49_0, local_t2p_l936_06c9f58fca_1, local_t2p_l937_05a72c8605_2, local_t2p_l938_4acf75f896_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6"
    if not _by_value:
        local_t2p_l935_a115a2bb49_0 = local_t2p_l935_a115a2bb49_0._value if not local_t2p_l935_a115a2bb49_0._state else local_t2p_l935_a115a2bb49_0.get()
        local_t2p_l936_06c9f58fca_1 = local_t2p_l936_06c9f58fca_1._value if not local_t2p_l936_06c9f58fca_1._state else local_t2p_l936_06c9f58fca_1.get()
        local_t2p_l938_4acf75f896_3 = local_t2p_l938_4acf75f896_3._value if not local_t2p_l938_4acf75f896_3._state else local_t2p_l938_4acf75f896_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6, unit_29c5323b51b8
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6 = True
    try:
        value_5 = local_t2p_l936_06c9f58fca_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l938_4acf75f896_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l935_a115a2bb49_0
        value_10 = _Cell(value_9)
        value_11 = unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_96ca443267(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9(state, local_t2p_l1287_6c91ae2312_0, local_t2p_l1288_bb17b16ab2_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9"
    if not _by_value:
        local_t2p_l1288_bb17b16ab2_1 = local_t2p_l1288_bb17b16ab2_1._value if not local_t2p_l1288_bb17b16ab2_1._state else local_t2p_l1288_bb17b16ab2_1.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0c3530cae9 = True
    try:
        value_3 = local_t2p_l1288_bb17b16ab2_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "useStrictIteration_", True)
        return value_4
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30(state, local_t2p_l1354_a2d2b0bb8e_0, local_t2p_l1355_cc238665f7_1, local_t2p_l1356_f950d85c5f_2, local_t2p_l1357_64ca0be185_3, local_t2p_l1358_38189c236d_4, local_t2p_l1359_dba9e304f4_5, local_t2p_l1360_d60e91241d_6, local_t2p_l1361_81e2d0bbaa_7, local_t2p_l1362_19ec6714a5_8, local_t2p_l1363_a1cdd80621_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30"
    if not _by_value:
        local_t2p_l1354_a2d2b0bb8e_0 = local_t2p_l1354_a2d2b0bb8e_0._value if not local_t2p_l1354_a2d2b0bb8e_0._state else local_t2p_l1354_a2d2b0bb8e_0.get()
        local_t2p_l1355_cc238665f7_1 = local_t2p_l1355_cc238665f7_1._value if not local_t2p_l1355_cc238665f7_1._state else local_t2p_l1355_cc238665f7_1.get()
        local_t2p_l1356_f950d85c5f_2 = local_t2p_l1356_f950d85c5f_2._value if not local_t2p_l1356_f950d85c5f_2._state else local_t2p_l1356_f950d85c5f_2.get()
        local_t2p_l1357_64ca0be185_3 = local_t2p_l1357_64ca0be185_3._value if not local_t2p_l1357_64ca0be185_3._state else local_t2p_l1357_64ca0be185_3.get()
        local_t2p_l1359_dba9e304f4_5 = local_t2p_l1359_dba9e304f4_5._value if not local_t2p_l1359_dba9e304f4_5._state else local_t2p_l1359_dba9e304f4_5.get()
        local_t2p_l1361_81e2d0bbaa_7 = local_t2p_l1361_81e2d0bbaa_7._value if not local_t2p_l1361_81e2d0bbaa_7._state else local_t2p_l1361_81e2d0bbaa_7.get()
        local_t2p_l1362_19ec6714a5_8 = local_t2p_l1362_19ec6714a5_8._value if not local_t2p_l1362_19ec6714a5_8._state else local_t2p_l1362_19ec6714a5_8.get()
        local_t2p_l1363_a1cdd80621_9 = local_t2p_l1363_a1cdd80621_9._value if not local_t2p_l1363_a1cdd80621_9._state else local_t2p_l1363_a1cdd80621_9.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30, unit_36bf0d881db7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30 = True
    try:
        value_11 = local_t2p_l1359_dba9e304f4_5
        local_t2p_l1364_02d590daf2_11 = value_11
        value_13 = local_t2p_l1362_19ec6714a5_8
        local_t2p_l1365_b7974e2deb_13 = value_13
        value_15 = local_t2p_l1365_b7974e2deb_13
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = _storage._equal_e18b50ad06c684(value_15, value_16)
        if value_17:
            value_19 = local_t2p_l1356_f950d85c5f_2
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
            value_18 = value_20
        else:
            value_21 = local_t2p_l1365_b7974e2deb_13
            value_18 = value_21
        value_22 = value_18
        local_t2p_l1366_2ccc6e7158_22 = value_22
        value_24 = local_t2p_l1357_64ca0be185_3
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        local_t2p_l1367_ce48224e42_25 = value_25
        value_27 = local_t2p_l1367_ce48224e42_25
        value_28 = "produce"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l1368_9f37d3b063_30 = value_30
        value_32 = local_t2p_l1367_ce48224e42_25
        value_33 = local_t2p_l1368_9f37d3b063_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l1369_e6ab000651_34 = value_34
        value_36 = local_t2p_l1369_e6ab000651_34
        value_37 = local_t2p_l1367_ce48224e42_25
        value_38 = local_t2p_l1368_9f37d3b063_30
        value_39 = local_t2p_l1366_2ccc6e7158_22
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l1354_a2d2b0bb8e_0
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l1361_81e2d0bbaa_7
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l1355_cc238665f7_1
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l1363_a1cdd80621_9
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                value_52 = capture1._value if not capture1._state else capture1.get()
                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                value_54 = _Cell(value_53)
                value_55 = capture2._value if not capture2._state else capture2.get()
                value_56 = _Cell(value_55)
                value_57 = capture3._value if not capture3._state else capture3.get()
                value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                value_59 = _Cell(value_58)
                return value_49(value_51, value_54, value_56, value_59)
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_eb159f10cf), (state, capture0, capture1, capture2, capture3,))
        value_60 = value_49(value_42, value_44, value_46, value_48)
        value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_60, True)
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_40, value_62], 2)
        local_t2p_l1370_e51ccdc48c_63 = _Cell(value_63)
        value_65 = local_t2p_l1370_e51ccdc48c_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_66, True)
        value_68 = value_67
        return value_68
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89(state, local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1, local_t2p_l1373_3dd7f02064_2, local_t2p_l1374_66dc219c2c_3, local_t2p_l1375_ec670c2adc_4, local_t2p_l1376_1843ceeb01_5, local_t2p_l1377_36a11e78b3_6, local_t2p_l1378_074fdf6454_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89"
    if not _by_value:
        local_t2p_l1371_3aa010e72e_0 = local_t2p_l1371_3aa010e72e_0._value if not local_t2p_l1371_3aa010e72e_0._state else local_t2p_l1371_3aa010e72e_0.get()
        local_t2p_l1372_b4130465be_1 = local_t2p_l1372_b4130465be_1._value if not local_t2p_l1372_b4130465be_1._state else local_t2p_l1372_b4130465be_1.get()
        local_t2p_l1373_3dd7f02064_2 = local_t2p_l1373_3dd7f02064_2._value if not local_t2p_l1373_3dd7f02064_2._state else local_t2p_l1373_3dd7f02064_2.get()
        local_t2p_l1374_66dc219c2c_3 = local_t2p_l1374_66dc219c2c_3._value if not local_t2p_l1374_66dc219c2c_3._state else local_t2p_l1374_66dc219c2c_3.get()
        local_t2p_l1375_ec670c2adc_4 = local_t2p_l1375_ec670c2adc_4._value if not local_t2p_l1375_ec670c2adc_4._state else local_t2p_l1375_ec670c2adc_4.get()
        local_t2p_l1376_1843ceeb01_5 = local_t2p_l1376_1843ceeb01_5._value if not local_t2p_l1376_1843ceeb01_5._state else local_t2p_l1376_1843ceeb01_5.get()
        local_t2p_l1377_36a11e78b3_6 = local_t2p_l1377_36a11e78b3_6._value if not local_t2p_l1377_36a11e78b3_6._state else local_t2p_l1377_36a11e78b3_6.get()
        local_t2p_l1378_074fdf6454_7 = local_t2p_l1378_074fdf6454_7._value if not local_t2p_l1378_074fdf6454_7._state else local_t2p_l1378_074fdf6454_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5843fd6b89 = True
    try:
        value_9 = local_t2p_l1371_3aa010e72e_0
        value_10 = local_t2p_l1372_b4130465be_1
        value_11 = local_t2p_l1373_3dd7f02064_2
        value_12 = local_t2p_l1374_66dc219c2c_3
        value_13 = local_t2p_l1378_074fdf6454_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1375_ec670c2adc_4
        value_16 = local_t2p_l1376_1843ceeb01_5
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1377_36a11e78b3_6
        value_19 = local_t2p_l1378_074fdf6454_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l1378_074fdf6454_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_21, 1.0, True)
        value_23 = fn____npm_cache_packages_77ff974cddf37ce0f2_7c84f14b30(state, value_9, value_10, value_11, value_12, value_14, value_15, value_17, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a(state, local_t2p_l2715_8533fecfc4_0, local_t2p_l2716_054f26c0c1_1, local_t2p_l2717_54581630c9_2, local_t2p_l2718_f163cd2b53_3, local_t2p_l2719_2e5d3ec7e6_4, local_t2p_l2720_85a5ab0bdf_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a"
    if not _by_value:
        local_t2p_l2716_054f26c0c1_1 = local_t2p_l2716_054f26c0c1_1._value if not local_t2p_l2716_054f26c0c1_1._state else local_t2p_l2716_054f26c0c1_1.get()
        local_t2p_l2717_54581630c9_2 = local_t2p_l2717_54581630c9_2._value if not local_t2p_l2717_54581630c9_2._state else local_t2p_l2717_54581630c9_2.get()
        local_t2p_l2718_f163cd2b53_3 = local_t2p_l2718_f163cd2b53_3._value if not local_t2p_l2718_f163cd2b53_3._state else local_t2p_l2718_f163cd2b53_3.get()
        local_t2p_l2720_85a5ab0bdf_5 = local_t2p_l2720_85a5ab0bdf_5._value if not local_t2p_l2720_85a5ab0bdf_5._state else local_t2p_l2720_85a5ab0bdf_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a:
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
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l2721_d5b2e90a01_7 = value_7
        value_9 = local_t2p_l2718_f163cd2b53_3
        local_t2p_l2722_c8511b3ffc_9 = value_9
        value_11 = local_t2p_l2722_c8511b3ffc_9
        value_12 = "has"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l2723_335b374f26_14 = value_14
        value_16 = local_t2p_l2722_c8511b3ffc_9
        value_17 = local_t2p_l2723_335b374f26_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l2724_7a41f7a24a_18 = value_18
        value_20 = local_t2p_l2724_7a41f7a24a_18
        value_21 = local_t2p_l2722_c8511b3ffc_9
        value_22 = local_t2p_l2723_335b374f26_14
        value_23 = local_t2p_l2720_85a5ab0bdf_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l2725_184d5c3999_25 = _Cell(value_25)
        value_27 = local_t2p_l2725_184d5c3999_25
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
        value_38 = local_t2p_l2721_d5b2e90a01_7
        value_39 = local_t2p_l2718_f163cd2b53_3
        value_40 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_40, "DRAFT_STATE", True)
        value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_39, value_41, True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_42, True)
        value_44 = local_t2p_l2717_54581630c9_2
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_47 = local_t2p_l2721_d5b2e90a01_7
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l2726_5408b73ac5_50 = _Cell(value_50)
        value_52 = local_t2p_l2726_5408b73ac5_50
        value_53 = value_52
        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_45, value_46, value_53, "assertUnrevoked", True, True)
        value_55 = local_t2p_l2716_054f26c0c1_1
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_58 = local_t2p_l2721_d5b2e90a01_7
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_60], 1)
        local_t2p_l2727_3707101972_61 = _Cell(value_61)
        value_63 = local_t2p_l2727_3707101972_61
        value_64 = value_63
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_56, value_57, value_64, "prepareSetCopy", True, True)
        def value_66():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_66()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_389450766d), (state, ))
        value_67 = value_66()
        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:16767", "markChanged", 1.0, "", True, True, value_67, True)
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_70 = local_t2p_l2721_d5b2e90a01_7
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_72], 1)
        local_t2p_l2728_20eb83c28a_73 = _Cell(value_73)
        value_75 = local_t2p_l2728_20eb83c28a_73
        value_76 = value_75
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_68, value_69, value_76, "markChanged", True, True)
        value_78 = local_t2p_l2721_d5b2e90a01_7
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "copy_", True)
        local_t2p_l2729_4acbf1fbfd_80 = value_80
        value_82 = local_t2p_l2729_4acbf1fbfd_80
        value_83 = "delete"
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_82, value_84, True)
        local_t2p_l2730_ab07790db6_85 = value_85
        value_87 = local_t2p_l2729_4acbf1fbfd_80
        value_88 = local_t2p_l2730_ab07790db6_85
        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_87, value_88, True)
        local_t2p_l2731_31cfe86c7f_89 = value_89
        value_91 = local_t2p_l2731_31cfe86c7f_89
        value_92 = local_t2p_l2729_4acbf1fbfd_80
        value_93 = local_t2p_l2730_ab07790db6_85
        value_94 = local_t2p_l2720_85a5ab0bdf_5
        value_95 = _Cell(value_94)
        value_96 = _Vector([value_95], 1)
        local_t2p_l2732_79cec42f0e_96 = _Cell(value_96)
        value_98 = local_t2p_l2732_79cec42f0e_96
        value_99 = value_98
        value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_91, value_92, value_93, value_99, True)
        value_101 = value_100
        local_t2p_l2733_78d7a10d67_101 = value_101
        value_103 = local_t2p_l2733_78d7a10d67_101
        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
        if value_104:
            value_106 = local_t2p_l2733_78d7a10d67_101
            value_105 = value_106
        else:
            value_107 = local_t2p_l2721_d5b2e90a01_7
            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "drafts_", True)
            local_t2p_l2734_635ad4ada6_109 = value_109
            value_111 = local_t2p_l2734_635ad4ada6_109
            value_112 = "has"
            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_113, True)
            local_t2p_l2735_c034ba3038_114 = value_114
            value_116 = local_t2p_l2734_635ad4ada6_109
            value_117 = local_t2p_l2735_c034ba3038_114
            value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_116, value_117, True)
            local_t2p_l2736_cb9a03fa13_118 = value_118
            value_120 = local_t2p_l2736_cb9a03fa13_118
            value_121 = local_t2p_l2734_635ad4ada6_109
            value_122 = local_t2p_l2735_c034ba3038_114
            value_123 = local_t2p_l2720_85a5ab0bdf_5
            value_124 = _Cell(value_123)
            value_125 = _Vector([value_124], 1)
            local_t2p_l2737_844783ef6a_125 = _Cell(value_125)
            value_127 = local_t2p_l2737_844783ef6a_125
            value_128 = value_127
            value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_120, value_121, value_122, value_128, True)
            value_130 = value_129
            value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_130, True)
            if value_131:
                value_133 = local_t2p_l2721_d5b2e90a01_7
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
                value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_134, "copy_", True)
                local_t2p_l2738_8852c151a6_135 = value_135
                value_137 = local_t2p_l2738_8852c151a6_135
                value_138 = "delete"
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_137, value_139, True)
                local_t2p_l2739_4a749b00f8_140 = value_140
                value_142 = local_t2p_l2738_8852c151a6_135
                value_143 = local_t2p_l2739_4a749b00f8_140
                value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_142, value_143, True)
                local_t2p_l2740_876a097b68_144 = value_144
                value_146 = local_t2p_l2740_876a097b68_144
                value_147 = local_t2p_l2738_8852c151a6_135
                value_148 = local_t2p_l2739_4a749b00f8_140
                value_149 = local_t2p_l2721_d5b2e90a01_7
                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
                value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "drafts_", True)
                local_t2p_l2741_3ccf936f28_151 = value_151
                value_153 = local_t2p_l2741_3ccf936f28_151
                value_154 = "get"
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_153, value_155, True)
                local_t2p_l2742_38df97f94f_156 = value_156
                value_158 = local_t2p_l2741_3ccf936f28_151
                value_159 = local_t2p_l2742_38df97f94f_156
                value_160 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_158, value_159, True)
                local_t2p_l2743_d8c6c99868_160 = value_160
                value_162 = local_t2p_l2743_d8c6c99868_160
                value_163 = local_t2p_l2741_3ccf936f28_151
                value_164 = local_t2p_l2742_38df97f94f_156
                value_165 = local_t2p_l2720_85a5ab0bdf_5
                value_166 = _Cell(value_165)
                value_167 = _Vector([value_166], 1)
                local_t2p_l2744_9172d369a0_167 = _Cell(value_167)
                value_169 = local_t2p_l2744_9172d369a0_167
                value_170 = value_169
                value_171 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_162, value_163, value_164, value_170, True)
                value_172 = value_171
                value_173 = _Cell(value_172)
                value_174 = _Vector([value_173], 1)
                local_t2p_l2745_c3a590ed24_174 = _Cell(value_174)
                value_176 = local_t2p_l2745_c3a590ed24_174
                value_177 = value_176
                value_178 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_146, value_147, value_148, value_177, True)
                value_179 = value_178
                value_132 = value_179
            else:
                value_180 = False
                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_180,))
                value_132 = value_181
            value_105 = value_132
        value_182 = value_105
        return value_182
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_183
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62(state, local_t2p_l2864_eb82e885b4_0, local_t2p_l2865_2f44a2d4a9_1, local_t2p_l2866_fc3f3a72d8_2, local_t2p_l2867_8f9bdcf0d5_3, local_t2p_l2868_b317765c19_4, local_t2p_l2869_ddd0305f97_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62"
    if not _by_value:
        local_t2p_l2864_eb82e885b4_0 = local_t2p_l2864_eb82e885b4_0._value if not local_t2p_l2864_eb82e885b4_0._state else local_t2p_l2864_eb82e885b4_0.get()
        local_t2p_l2865_2f44a2d4a9_1 = local_t2p_l2865_2f44a2d4a9_1._value if not local_t2p_l2865_2f44a2d4a9_1._state else local_t2p_l2865_2f44a2d4a9_1.get()
        local_t2p_l2866_fc3f3a72d8_2 = local_t2p_l2866_fc3f3a72d8_2._value if not local_t2p_l2866_fc3f3a72d8_2._state else local_t2p_l2866_fc3f3a72d8_2.get()
        local_t2p_l2867_8f9bdcf0d5_3 = local_t2p_l2867_8f9bdcf0d5_3._value if not local_t2p_l2867_8f9bdcf0d5_3._state else local_t2p_l2867_8f9bdcf0d5_3.get()
        local_t2p_l2868_b317765c19_4 = local_t2p_l2868_b317765c19_4._value if not local_t2p_l2868_b317765c19_4._state else local_t2p_l2868_b317765c19_4.get()
        local_t2p_l2869_ddd0305f97_5 = local_t2p_l2869_ddd0305f97_5._value if not local_t2p_l2869_ddd0305f97_5._state else local_t2p_l2869_ddd0305f97_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8b67a56e62 = True
    try:
        value_7 = local_t2p_l2864_eb82e885b4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2865_2f44a2d4a9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2866_fc3f3a72d8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2868_b317765c19_4
        value_14 = local_t2p_l2867_8f9bdcf0d5_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2869_ddd0305f97_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l2869_ddd0305f97_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_8e5992a6d8(state, value_8, value_10, value_12, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93, unit_014911dcc996
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_eeed3aa5c6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_5f159a65c8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "DRAFTABLE", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d45a0d44c3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "finishDraft", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
