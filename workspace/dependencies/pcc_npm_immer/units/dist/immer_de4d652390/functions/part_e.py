# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b763278d2e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b763278d2e(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b763278d2e"
    if not _by_value:
        local_t2p_l98_fb80d8a83a_3 = local_t2p_l98_fb80d8a83a_3._value if not local_t2p_l98_fb80d8a83a_3._state else local_t2p_l98_fb80d8a83a_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b763278d2e, unit_014911dcc996, unit_36bf0d881db7, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b763278d2e:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b763278d2e = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l99_92f082e013_5 = value_5
        value_7 = local_t2p_l99_92f082e013_5
        value_8 = local_t2p_l98_fb80d8a83a_3
        value_9 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "DRAFT_STATE", True)
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_11, True)
        value_13 = local_t2p_l99_92f082e013_5
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = local_t2p_l99_92f082e013_5
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "type_", True)
            value_16 = value_19
        else:
            value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
            local_t2p_l100_b145b592de_20 = value_20
            value_22 = local_t2p_l100_b145b592de_20
            value_23 = "isArray"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
            local_t2p_l101_11840e347f_25 = value_25
            value_27 = local_t2p_l100_b145b592de_20
            value_28 = local_t2p_l101_11840e347f_25
            value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
            local_t2p_l102_cfdbf1cea5_29 = value_29
            value_31 = local_t2p_l102_cfdbf1cea5_29
            value_32 = local_t2p_l100_b145b592de_20
            value_33 = local_t2p_l101_11840e347f_25
            value_34 = local_t2p_l98_fb80d8a83a_3
            value_35 = _Cell(value_34)
            value_36 = _Vector([value_35], 1)
            local_t2p_l103_c6600a5705_36 = _Cell(value_36)
            value_38 = local_t2p_l103_c6600a5705_36
            value_39 = value_38
            value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
            value_41 = value_40
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
            if value_42:
                value_44 = 1.0
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                value_43 = value_45
            else:
                def value_46():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_46()
                    return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
                value_47 = value_46()
                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529", "isMap", 1.0, "", True, True, value_47, True)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_50 = local_t2p_l98_fb80d8a83a_3
                value_51 = _Cell(value_50)
                value_52 = _Vector([value_51], 1)
                local_t2p_l104_7e36effbcb_52 = _Cell(value_52)
                value_54 = local_t2p_l104_7e36effbcb_52
                value_55 = value_54
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_48, value_49, value_55, "isMap", True, True)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
                if value_57:
                    value_59 = 2.0
                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                    value_58 = value_60
                else:
                    def value_61():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_61()
                        return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc), (state, ))
                    value_62 = value_61()
                    value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4588", "isSet", 1.0, "", True, True, value_62, True)
                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_65 = local_t2p_l98_fb80d8a83a_3
                    value_66 = _Cell(value_65)
                    value_67 = _Vector([value_66], 1)
                    local_t2p_l105_94afa48e74_67 = _Cell(value_67)
                    value_69 = local_t2p_l105_94afa48e74_67
                    value_70 = value_69
                    value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_63, value_64, value_70, "isSet", True, True)
                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
                    if value_72:
                        value_74 = 3.0
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
                        value_73 = value_75
                    else:
                        value_76 = 0.0
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_76,))
                        value_73 = value_77
                    value_58 = value_73
                value_43 = value_58
            value_16 = value_43
        return value_16
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_78
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_09a2dfb0ac = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_09a2dfb0ac(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_09a2dfb0ac"
    if not _by_value:
        local_t2p_l123_b768544202_3 = local_t2p_l123_b768544202_3._value if not local_t2p_l123_b768544202_3._state else local_t2p_l123_b768544202_3.get()
        local_t2p_l124_90f030d837_4 = local_t2p_l124_90f030d837_4._value if not local_t2p_l124_90f030d837_4._state else local_t2p_l124_90f030d837_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_09a2dfb0ac, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_09a2dfb0ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_09a2dfb0ac = True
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
        value_10 = local_t2p_l123_b768544202_3
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l125_dfc203f750_12 = _Cell(value_12)
        value_14 = local_t2p_l125_dfc203f750_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "getArchtype", True, True)
        value_17 = 2.0
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_16, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_24 = local_t2p_l123_b768544202_3
            local_t2p_l126_a538c967b7_24 = value_24
            value_26 = local_t2p_l126_a538c967b7_24
            value_27 = "get"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
            local_t2p_l127_ca7e0756c7_29 = value_29
            value_31 = local_t2p_l126_a538c967b7_24
            value_32 = local_t2p_l127_ca7e0756c7_29
            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
            local_t2p_l128_3a025aedb1_33 = value_33
            value_35 = local_t2p_l128_3a025aedb1_33
            value_36 = local_t2p_l126_a538c967b7_24
            value_37 = local_t2p_l127_ca7e0756c7_29
            value_38 = local_t2p_l124_90f030d837_4
            value_39 = _Cell(value_38)
            value_40 = _Vector([value_39], 1)
            local_t2p_l129_56603719a4_40 = _Cell(value_40)
            value_42 = local_t2p_l129_56603719a4_40
            value_43 = value_42
            value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_43, True)
            value_45 = value_44
            value_23 = value_45
        else:
            value_46 = local_t2p_l123_b768544202_3
            value_47 = local_t2p_l124_90f030d837_4
            value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_46, value_47, True)
            value_23 = value_48
        return value_23
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aac2773671 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_aac2773671(state, local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2, local_t2p_l296_e9b6d1fa5b_3, local_t2p_l297_2848b409cc_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_aac2773671"
    if not _by_value:
        local_t2p_l296_e9b6d1fa5b_3 = local_t2p_l296_e9b6d1fa5b_3._value if not local_t2p_l296_e9b6d1fa5b_3._state else local_t2p_l296_e9b6d1fa5b_3.get()
        local_t2p_l297_2848b409cc_4 = local_t2p_l297_2848b409cc_4._value if not local_t2p_l297_2848b409cc_4._state else local_t2p_l297_2848b409cc_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aac2773671, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aac2773671:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_aac2773671 = True
    try:
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l298_485020c907_6 = value_6
        value_8 = local_t2p_l298_485020c907_6
        value_9 = _Vector([], 0)
        local_t2p_l299_75376850f1_9 = _Cell(value_9)
        value_11 = local_t2p_l299_75376850f1_9
        value_12 = value_11
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_12, True)
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "drafts_", value_13, True)
        value_15 = local_t2p_l298_485020c907_6
        value_16 = local_t2p_l296_e9b6d1fa5b_3
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "parent_", value_16, True)
        value_18 = local_t2p_l298_485020c907_6
        value_19 = local_t2p_l297_2848b409cc_4
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "immer_", value_19, True)
        value_21 = local_t2p_l298_485020c907_6
        value_22 = True
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "canAutoFreeze_", value_23, True)
        value_25 = local_t2p_l298_485020c907_6
        value_26 = 0.0
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "unfinalizedDrafts_", value_27, True)
        value_29 = local_t2p_l298_485020c907_6
        value_30 = value_29
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8502deaede = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8502deaede(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8502deaede"
    if not _by_value:
        local_t2p_l332_2e8e5cea2c_3 = local_t2p_l332_2e8e5cea2c_3._value if not local_t2p_l332_2e8e5cea2c_3._state else local_t2p_l332_2e8e5cea2c_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8502deaede, unit_014911dcc996, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8502deaede:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8502deaede = True
    try:
        value_5 = local_t2p_l332_2e8e5cea2c_3
        value_6 = state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "currentScope", True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l332_2e8e5cea2c_3
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "parent_", True)
            local_t2p_l333_c4a0bbdee7_13 = value_13
            value_15 = state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_16 = local_t2p_l333_c4a0bbdee7_13
            value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_15, value_16, False, True)
            value_18 = local_t2p_l333_c4a0bbdee7_13
            value_19 = value_18
            value_20 = value_19
        else:
            pass
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_094ecfaf2f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_094ecfaf2f(state, local_t2p_l567_87123bd059_0, local_t2p_l568_4d938ee070_1, local_t2p_l569_e4066fede4_2, local_t2p_l570_031a6232cd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_094ecfaf2f"
    if not _by_value:
        local_t2p_l570_031a6232cd_3 = local_t2p_l570_031a6232cd_3._value if not local_t2p_l570_031a6232cd_3._state else local_t2p_l570_031a6232cd_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_094ecfaf2f, unit_4d89f1d7a209, unit_73e301235121, unit_76991e6ba1af, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_094ecfaf2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_094ecfaf2f = True
    try:
        value_5 = local_t2p_l570_031a6232cd_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "copy_", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l570_031a6232cd_3
            local_t2p_l571_1d9b267f7c_12 = value_12
            value_14 = "copy_"
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
            local_t2p_l572_9c6a68fa26_15 = value_15
            def value_17():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_17()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_8e30899ba7), (state, ))
            value_18 = value_17()
            value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4711", "shallowCopy", 2.0, "", True, True, value_18, True)
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = local_t2p_l570_031a6232cd_3
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "base_", True)
            value_23 = _Cell(value_22)
            value_24 = local_t2p_l570_031a6232cd_3
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "scope_", True)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "immer_", True)
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "useStrictShallowCopy_", True)
            value_28 = _Cell(value_27)
            value_29 = _Vector([value_23, value_28], 2)
            local_t2p_l573_faea95a5e7_29 = _Cell(value_29)
            value_31 = local_t2p_l573_faea95a5e7_29
            value_32 = value_31
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_32, "shallowCopy", True, True)
            local_t2p_l574_0796ad2be3_33 = value_33
            value_35 = local_t2p_l571_1d9b267f7c_12
            value_36 = local_t2p_l572_9c6a68fa26_15
            value_37 = local_t2p_l574_0796ad2be3_33
            value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_35, value_36, value_37, True, True)
            value_39 = local_t2p_l574_0796ad2be3_33
            value_40 = value_39
            value_41 = value_40
        else:
            pass
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77948202ae = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_77948202ae(state, local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3, local_t2p_l579_5663c96628_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_77948202ae"
    if not _by_value:
        local_t2p_l578_3cf192e1e4_3 = local_t2p_l578_3cf192e1e4_3._value if not local_t2p_l578_3cf192e1e4_3._state else local_t2p_l578_3cf192e1e4_3.get()
        local_t2p_l579_5663c96628_4 = local_t2p_l579_5663c96628_4._value if not local_t2p_l579_5663c96628_4._state else local_t2p_l579_5663c96628_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77948202ae, unit_2bc0b27e3f94, unit_36bf0d881db7, unit_51fda80c043a, unit_609a8d483fcd, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77948202ae:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_77948202ae = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "draft", False, True)
        local_t2p_l580_2e3b90f1e5_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scope", False, True)
        local_t2p_l581_a21ccbd132_8 = value_8
        value_10 = local_t2p_l580_2e3b90f1e5_6
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_621b852293), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4529", "isMap", 1.0, "", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l578_3cf192e1e4_3
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l582_9d7e92cd4c_17 = _Cell(value_17)
        value_19 = local_t2p_l582_9d7e92cd4c_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_20, "isMap", True, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            def value_24():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_24()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
            value_25 = value_24()
            value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651", "getPlugin", 1.0, "", True, True, value_25, True)
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_28 = "MapSet"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l583_86a49d153c_31 = _Cell(value_31)
            value_33 = local_t2p_l583_86a49d153c_31
            value_34 = value_33
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_26, value_27, value_34, "getPlugin", True, True)
            local_t2p_l584_57f02854f9_35 = value_35
            value_37 = local_t2p_l584_57f02854f9_35
            value_38 = "proxyMap_"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
            local_t2p_l585_ac66cdd81c_40 = value_40
            value_42 = local_t2p_l584_57f02854f9_35
            value_43 = local_t2p_l585_ac66cdd81c_40
            value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
            local_t2p_l586_d888c7611e_44 = value_44
            value_46 = local_t2p_l586_d888c7611e_44
            value_47 = local_t2p_l584_57f02854f9_35
            value_48 = local_t2p_l585_ac66cdd81c_40
            value_49 = local_t2p_l578_3cf192e1e4_3
            value_50 = _Cell(value_49)
            value_51 = local_t2p_l579_5663c96628_4
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_50, value_52], 2)
            local_t2p_l587_ef53ba7415_53 = _Cell(value_53)
            value_55 = local_t2p_l587_ef53ba7415_53
            value_56 = value_55
            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_56, True)
            value_58 = value_57
            value_23 = value_58
        else:
            def value_59():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_59()
                return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_1be8e487fc), (state, ))
            value_60 = value_59()
            value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4588", "isSet", 1.0, "", True, True, value_60, True)
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_63 = local_t2p_l578_3cf192e1e4_3
            value_64 = _Cell(value_63)
            value_65 = _Vector([value_64], 1)
            local_t2p_l588_bc059e6636_65 = _Cell(value_65)
            value_67 = local_t2p_l588_bc059e6636_65
            value_68 = value_67
            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_61, value_62, value_68, "isSet", True, True)
            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
            if value_70:
                def value_72():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_72()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
                value_73 = value_72()
                value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651", "getPlugin", 1.0, "", True, True, value_73, True)
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_76 = "MapSet"
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                value_78 = _Cell(value_77)
                value_79 = _Vector([value_78], 1)
                local_t2p_l589_4a5b73129b_79 = _Cell(value_79)
                value_81 = local_t2p_l589_4a5b73129b_79
                value_82 = value_81
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_82, "getPlugin", True, True)
                local_t2p_l590_c8a82b8591_83 = value_83
                value_85 = local_t2p_l590_c8a82b8591_83
                value_86 = "proxySet_"
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_85, value_87, True)
                local_t2p_l591_f4ccb114d8_88 = value_88
                value_90 = local_t2p_l590_c8a82b8591_83
                value_91 = local_t2p_l591_f4ccb114d8_88
                value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_90, value_91, True)
                local_t2p_l592_8741627745_92 = value_92
                value_94 = local_t2p_l592_8741627745_92
                value_95 = local_t2p_l590_c8a82b8591_83
                value_96 = local_t2p_l591_f4ccb114d8_88
                value_97 = local_t2p_l578_3cf192e1e4_3
                value_98 = _Cell(value_97)
                value_99 = local_t2p_l579_5663c96628_4
                value_100 = _Cell(value_99)
                value_101 = _Vector([value_98, value_100], 2)
                local_t2p_l593_49880a0aff_101 = _Cell(value_101)
                value_103 = local_t2p_l593_49880a0aff_101
                value_104 = value_103
                value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_94, value_95, value_96, value_104, True)
                value_106 = value_105
                value_71 = value_106
            else:
                def value_107():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_107()
                    return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_1f38e0d4fc), (state, ))
                value_108 = value_107()
                value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:11848", "createProxyProxy", 2.0, "", True, True, value_108, True)
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_111 = local_t2p_l578_3cf192e1e4_3
                value_112 = _Cell(value_111)
                value_113 = local_t2p_l579_5663c96628_4
                value_114 = _Cell(value_113)
                value_115 = _Vector([value_112, value_114], 2)
                local_t2p_l594_2eb9e74e20_115 = _Cell(value_115)
                value_117 = local_t2p_l594_2eb9e74e20_115
                value_118 = value_117
                value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_109, value_110, value_118, "createProxyProxy", True, True)
                value_71 = value_119
            value_23 = value_71
        value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_23, True)
        value_121 = local_t2p_l581_a21ccbd132_8
        value_122 = local_t2p_l579_5663c96628_4
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
        if value_123:
            value_125 = local_t2p_l579_5663c96628_4
            value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_125, "scope_", True)
            value_124 = value_126
        else:
            def value_127():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_127()
                return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_0b2c2e0cd6), (state, ))
            value_128 = value_127()
            value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6942", "getCurrentScope", 0.0, "", True, True, value_128, True)
            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_131 = _Vector([], 0)
            local_t2p_l595_702cd2a90c_131 = _Cell(value_131)
            value_133 = local_t2p_l595_702cd2a90c_131
            value_134 = value_133
            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_129, value_130, value_134, "getCurrentScope", True, True)
            value_124 = value_135
        value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_124, True)
        value_137 = local_t2p_l581_a21ccbd132_8
        value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137, True)
        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "drafts_", True)
        local_t2p_l596_a29b823e1a_139 = value_139
        value_141 = local_t2p_l596_a29b823e1a_139
        value_142 = "push"
        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
        value_144 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_141, value_143, True)
        local_t2p_l597_1c17ea01e4_144 = value_144
        value_146 = local_t2p_l596_a29b823e1a_139
        value_147 = local_t2p_l597_1c17ea01e4_144
        value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_146, value_147, True)
        local_t2p_l598_9c43c683aa_148 = value_148
        value_150 = local_t2p_l598_9c43c683aa_148
        value_151 = local_t2p_l596_a29b823e1a_139
        value_152 = local_t2p_l597_1c17ea01e4_144
        value_153 = local_t2p_l580_2e3b90f1e5_6
        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
        value_155 = _Cell(value_154)
        value_156 = _Vector([value_155], 1)
        local_t2p_l599_5709d435a3_156 = _Cell(value_156)
        value_158 = local_t2p_l599_5709d435a3_156
        value_159 = value_158
        value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_150, value_151, value_152, value_159, True)
        value_161 = value_160
        value_162 = local_t2p_l580_2e3b90f1e5_6
        value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162, True)
        return value_163
        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_164
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880, unit_014911dcc996, unit_27d69b177c91, unit_2bc0b27e3f94, unit_5f1acd6a945c, unit_609a8d483fcd, unit_76991e6ba1af, unit_92e2750ee2ae, unit_96befe66df6e, unit_9efdf695ef3d, unit_c3722fe670d9, unit_d3902b21be09, unit_de913ad79b15, unit_e12c1b0cf352, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_f as unit_2bc0b27e3f94
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_59a5d16880 = True
    try:
        value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d(state)
            def clone():
                return value_2()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_3bb6e2e41d), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Immer", value_1, "Immer2_17107", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6(state)
            def clone():
                return value_7()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_1d21a06ba6), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "applyPatches", value_6, "applyPatches_37520", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65(state)
            def clone():
                return value_12()
            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_8fe4f65a65), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "castDraft", value_11, "castDraft_37722", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c(state)
            def clone():
                return value_17()
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_b67cbf930c), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "castImmutable", value_16, "castImmutable_37768", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624(state)
            def clone():
                return value_22()
            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_f3132c7624), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "createDraft", value_21, "createDraft_37587", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_26 = value_26._value if not value_26._state else value_26.get()
        def value_27():
            def invoke():
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e(state)
            def clone():
                return value_27()
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e), (state, ))
        value_28 = value_27()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "current", value_26, "current_22791", value_28, True)
        value_30 = _Cell(value_29)
        value_31 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke():
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92(state)
            def clone():
                return value_32()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_417784cd92), (state, ))
        value_33 = value_32()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "enableMapSet", value_31, "enableMapSet_30641", value_33, True)
        value_35 = _Cell(value_34)
        value_36 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_36 = value_36._value if not value_36._state else value_36.get()
        def value_37():
            def invoke():
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7(state)
            def clone():
                return value_37()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_1a4b3299b7), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "enablePatches", value_36, "enablePatches_23545", value_38, True)
        value_40 = _Cell(value_39)
        value_41 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_41 = value_41._value if not value_41._state else value_41.get()
        def value_42():
            def invoke():
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453(state)
            def clone():
                return value_42()
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_9e7ad3c453), (state, ))
        value_43 = value_42()
        value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "finishDraft", value_41, "finishDraft_37652", value_43, True)
        value_45 = _Cell(value_44)
        value_46 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_46 = value_46._value if not value_46._state else value_46.get()
        def value_47():
            def invoke():
                return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4(state)
            def clone():
                return value_47()
            return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4), (state, ))
        value_48 = value_47()
        value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "freeze", value_46, "freeze_5906", value_48, True)
        value_50 = _Cell(value_49)
        value_51 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_51 = value_51._value if not value_51._state else value_51.get()
        def value_52():
            def invoke():
                return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4(state)
            def clone():
                return value_52()
            return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_1cf2f433f4), (state, ))
        value_53 = value_52()
        value_54 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "immerable", value_51, "DRAFTABLE_67", value_53, True)
        value_55 = _Cell(value_54)
        value_56 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_56 = value_56._value if not value_56._state else value_56.get()
        def value_57():
            def invoke():
                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169(state)
            def clone():
                return value_57()
            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_bf25612169), (state, ))
        value_58 = value_57()
        value_59 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isDraft", value_56, "isDraft_2292", value_58, True)
        value_60 = _Cell(value_59)
        value_61 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_61 = value_61._value if not value_61._state else value_61.get()
        def value_62():
            def invoke():
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61(state)
            def clone():
                return value_62()
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_89dff9bd61), (state, ))
        value_63 = value_62()
        value_64 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isDraftable", value_61, "isDraftable_2362", value_63, True)
        value_65 = _Cell(value_64)
        value_66 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_66 = value_66._value if not value_66._state else value_66.get()
        def value_67():
            def invoke():
                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7(state)
            def clone():
                return value_67()
            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_8306637ea7), (state, ))
        value_68 = value_67()
        value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "nothing", value_66, "NOTHING_24", value_68, True)
        value_70 = _Cell(value_69)
        value_71 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_71 = value_71._value if not value_71._state else value_71.get()
        def value_72():
            def invoke():
                return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c(state)
            def clone():
                return value_72()
            return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c), (state, ))
        value_73 = value_72()
        value_74 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "original", value_71, "original_3295", value_73, True)
        value_75 = _Cell(value_74)
        value_76 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_76 = value_76._value if not value_76._state else value_76.get()
        def value_77():
            def invoke():
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386(state)
            def clone():
                return value_77()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_e52c62c386), (state, ))
        value_78 = value_77()
        value_79 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "produce", value_76, "produce_37157", value_78, True)
        value_80 = _Cell(value_79)
        value_81 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_81 = value_81._value if not value_81._state else value_81.get()
        def value_82():
            def invoke():
                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7(state)
            def clone():
                return value_82()
            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_19ab99c3f7), (state, ))
        value_83 = value_82()
        value_84 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "produceWithPatches", value_81, "produceWithPatches_37186", value_83, True)
        value_85 = _Cell(value_84)
        value_86 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_86 = value_86._value if not value_86._state else value_86.get()
        def value_87():
            def invoke():
                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab(state)
            def clone():
                return value_87()
            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_6507b354ab), (state, ))
        value_88 = value_87()
        value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "setAutoFreeze", value_86, "setAutoFreeze_37269", value_88, True)
        value_90 = _Cell(value_89)
        value_91 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_91 = value_91._value if not value_91._state else value_91.get()
        def value_92():
            def invoke():
                return unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a(state)
            def clone():
                return value_92()
            return _Function(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a, invoke, clone, state._function_code(unit_2bc0b27e3f94.fn____npm_cache_packages_77ff974cddf37ce0f2_a39629a42a), (state, ))
        value_93 = value_92()
        value_94 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "setUseStrictIteration", value_91, "setUseStrictIteration_37431", value_93, True)
        value_95 = _Cell(value_94)
        value_96 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_96 = value_96._value if not value_96._state else value_96.get()
        def value_97():
            def invoke():
                return unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93(state)
            def clone():
                return value_97()
            return _Function(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93, invoke, clone, state._function_code(unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_2e7ceb0a93), (state, ))
        value_98 = value_97()
        value_99 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "setUseStrictShallowCopy", value_96, "setUseStrictShallowCopy_37338", value_98, True)
        value_100 = _Cell(value_99)
        value_101 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100], 20)
        local_t2p_l730_a369769739_101 = _Cell(value_101)
        value_103 = local_t2p_l730_a369769739_101
        return value_103
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090(state, local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090"
    if not _by_value:
        local_t2p_l746_59fb67cb5d_0 = local_t2p_l746_59fb67cb5d_0._value if not local_t2p_l746_59fb67cb5d_0._state else local_t2p_l746_59fb67cb5d_0.get()
        local_t2p_l747_6887dac200_1 = local_t2p_l747_6887dac200_1._value if not local_t2p_l747_6887dac200_1._state else local_t2p_l747_6887dac200_1.get()
        local_t2p_l748_c69dc87999_2 = local_t2p_l748_c69dc87999_2._value if not local_t2p_l748_c69dc87999_2._state else local_t2p_l748_c69dc87999_2.get()
        local_t2p_l749_43b5bcfde9_3 = local_t2p_l749_43b5bcfde9_3._value if not local_t2p_l749_43b5bcfde9_3._state else local_t2p_l749_43b5bcfde9_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090, unit_51fda80c043a, unit_609a8d483fcd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0df4413090 = True
    try:
        value_5 = local_t2p_l749_43b5bcfde9_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l746_59fb67cb5d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l747_6887dac200_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l748_c69dc87999_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l749_43b5bcfde9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_7f5d5e8695(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc3e7d983d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_bc3e7d983d(state, local_t2p_l907_a3437a993c_0, local_t2p_l908_7db36b2428_1, local_t2p_l909_909fbe256a_2, local_t2p_l910_a5cac83124_3, local_t2p_l911_219720eed0_4, local_t2p_l912_0f23a44815_5, local_t2p_l913_fad8ad5d81_6, local_t2p_l914_cc39e8f058_7, local_t2p_l915_8f4ac80bf9_8, local_t2p_l916_39a91f0ae6_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_bc3e7d983d"
    if not _by_value:
        local_t2p_l907_a3437a993c_0 = local_t2p_l907_a3437a993c_0._value if not local_t2p_l907_a3437a993c_0._state else local_t2p_l907_a3437a993c_0.get()
        local_t2p_l908_7db36b2428_1 = local_t2p_l908_7db36b2428_1._value if not local_t2p_l908_7db36b2428_1._state else local_t2p_l908_7db36b2428_1.get()
        local_t2p_l909_909fbe256a_2 = local_t2p_l909_909fbe256a_2._value if not local_t2p_l909_909fbe256a_2._state else local_t2p_l909_909fbe256a_2.get()
        local_t2p_l910_a5cac83124_3 = local_t2p_l910_a5cac83124_3._value if not local_t2p_l910_a5cac83124_3._state else local_t2p_l910_a5cac83124_3.get()
        local_t2p_l911_219720eed0_4 = local_t2p_l911_219720eed0_4._value if not local_t2p_l911_219720eed0_4._state else local_t2p_l911_219720eed0_4.get()
        local_t2p_l915_8f4ac80bf9_8 = local_t2p_l915_8f4ac80bf9_8._value if not local_t2p_l915_8f4ac80bf9_8._state else local_t2p_l915_8f4ac80bf9_8.get()
        local_t2p_l916_39a91f0ae6_9 = local_t2p_l916_39a91f0ae6_9._value if not local_t2p_l916_39a91f0ae6_9._state else local_t2p_l916_39a91f0ae6_9.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc3e7d983d, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d3902b21be09, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc3e7d983d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_bc3e7d983d = True
    try:
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:10225", "finalizeProperty", 7.0, "", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l907_a3437a993c_0
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l909_909fbe256a_2
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l910_a5cac83124_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l915_8f4ac80bf9_8
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l916_39a91f0ae6_9
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l908_7db36b2428_1
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l911_219720eed0_4
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_16, value_19, value_22, value_24, value_26, value_28, value_31], 7)
        local_t2p_l917_2f1829726b_32 = _Cell(value_32)
        value_34 = local_t2p_l917_2f1829726b_32
        value_35 = value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_35, "finalizeProperty", True, True)
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b(state, local_t2p_l918_0317907e44_0, local_t2p_l919_656cf0cafa_1, local_t2p_l920_69fd72e8f7_2, local_t2p_l921_7b8cf40a5a_3, local_t2p_l922_ec6882db8b_4, local_t2p_l923_8eaca52f49_5, local_t2p_l924_90476d8159_6, local_t2p_l925_62f5dd8f2e_7, local_t2p_l926_b296909323_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b"
    if not _by_value:
        local_t2p_l918_0317907e44_0 = local_t2p_l918_0317907e44_0._value if not local_t2p_l918_0317907e44_0._state else local_t2p_l918_0317907e44_0.get()
        local_t2p_l919_656cf0cafa_1 = local_t2p_l919_656cf0cafa_1._value if not local_t2p_l919_656cf0cafa_1._state else local_t2p_l919_656cf0cafa_1.get()
        local_t2p_l920_69fd72e8f7_2 = local_t2p_l920_69fd72e8f7_2._value if not local_t2p_l920_69fd72e8f7_2._state else local_t2p_l920_69fd72e8f7_2.get()
        local_t2p_l921_7b8cf40a5a_3 = local_t2p_l921_7b8cf40a5a_3._value if not local_t2p_l921_7b8cf40a5a_3._state else local_t2p_l921_7b8cf40a5a_3.get()
        local_t2p_l922_ec6882db8b_4 = local_t2p_l922_ec6882db8b_4._value if not local_t2p_l922_ec6882db8b_4._state else local_t2p_l922_ec6882db8b_4.get()
        local_t2p_l923_8eaca52f49_5 = local_t2p_l923_8eaca52f49_5._value if not local_t2p_l923_8eaca52f49_5._state else local_t2p_l923_8eaca52f49_5.get()
        local_t2p_l924_90476d8159_6 = local_t2p_l924_90476d8159_6._value if not local_t2p_l924_90476d8159_6._state else local_t2p_l924_90476d8159_6.get()
        local_t2p_l926_b296909323_8 = local_t2p_l926_b296909323_8._value if not local_t2p_l926_b296909323_8._state else local_t2p_l926_b296909323_8.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7f0f15397b = True
    try:
        value_10 = local_t2p_l918_0317907e44_0
        value_11 = local_t2p_l919_656cf0cafa_1
        value_12 = local_t2p_l920_69fd72e8f7_2
        value_13 = local_t2p_l921_7b8cf40a5a_3
        value_14 = local_t2p_l922_ec6882db8b_4
        value_15 = local_t2p_l926_b296909323_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l923_8eaca52f49_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l924_90476d8159_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l926_b296909323_8
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = local_t2p_l926_b296909323_8
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 1.0, True)
        value_25 = fn____npm_cache_packages_77ff974cddf37ce0f2_bc3e7d983d(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7(state, local_t2p_l927_7bd715d3ff_0, local_t2p_l928_9ea648a8e3_1, local_t2p_l929_04d031ed53_2, local_t2p_l930_8fc8a77fd2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7"
    if not _by_value:
        local_t2p_l927_7bd715d3ff_0 = local_t2p_l927_7bd715d3ff_0._value if not local_t2p_l927_7bd715d3ff_0._state else local_t2p_l927_7bd715d3ff_0.get()
        local_t2p_l928_9ea648a8e3_1 = local_t2p_l928_9ea648a8e3_1._value if not local_t2p_l928_9ea648a8e3_1._state else local_t2p_l928_9ea648a8e3_1.get()
        local_t2p_l930_8fc8a77fd2_3 = local_t2p_l930_8fc8a77fd2_3._value if not local_t2p_l930_8fc8a77fd2_3._state else local_t2p_l930_8fc8a77fd2_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7, unit_51fda80c043a, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_31a6b77ea7 = True
    try:
        value_5 = local_t2p_l928_9ea648a8e3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l930_8fc8a77fd2_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l927_7bd715d3ff_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l930_8fc8a77fd2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l930_8fc8a77fd2_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_d1e96b29dc(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d(state, local_t2p_l1003_db9667e87b_0, local_t2p_l1004_c427ada3bf_1, local_t2p_l1005_b9cccd6e93_2, local_t2p_l1006_14395d4aad_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d"
    if not _by_value:
        local_t2p_l1003_db9667e87b_0 = local_t2p_l1003_db9667e87b_0._value if not local_t2p_l1003_db9667e87b_0._state else local_t2p_l1003_db9667e87b_0.get()
        local_t2p_l1004_c427ada3bf_1 = local_t2p_l1004_c427ada3bf_1._value if not local_t2p_l1004_c427ada3bf_1._state else local_t2p_l1004_c427ada3bf_1.get()
        local_t2p_l1005_b9cccd6e93_2 = local_t2p_l1005_b9cccd6e93_2._value if not local_t2p_l1005_b9cccd6e93_2._state else local_t2p_l1005_b9cccd6e93_2.get()
        local_t2p_l1006_14395d4aad_3 = local_t2p_l1006_14395d4aad_3._value if not local_t2p_l1006_14395d4aad_3._state else local_t2p_l1006_14395d4aad_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d, unit_51fda80c043a, unit_c3722fe670d9
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_075e0f760d = True
    try:
        value_5 = local_t2p_l1006_14395d4aad_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1003_db9667e87b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1004_c427ada3bf_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1005_b9cccd6e93_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1006_14395d4aad_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_1a4ecd1424(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679(state, local_t2p_l1087_3316335c97_0, local_t2p_l1088_6ec90a5108_1, local_t2p_l1089_a8052eb324_2, local_t2p_l1090_04032e6ced_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679"
    if not _by_value:
        local_t2p_l1087_3316335c97_0 = local_t2p_l1087_3316335c97_0._value if not local_t2p_l1087_3316335c97_0._state else local_t2p_l1087_3316335c97_0.get()
        local_t2p_l1088_6ec90a5108_1 = local_t2p_l1088_6ec90a5108_1._value if not local_t2p_l1088_6ec90a5108_1._state else local_t2p_l1088_6ec90a5108_1.get()
        local_t2p_l1089_a8052eb324_2 = local_t2p_l1089_a8052eb324_2._value if not local_t2p_l1089_a8052eb324_2._state else local_t2p_l1089_a8052eb324_2.get()
        local_t2p_l1090_04032e6ced_3 = local_t2p_l1090_04032e6ced_3._value if not local_t2p_l1090_04032e6ced_3._state else local_t2p_l1090_04032e6ced_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d2d2ed3679 = True
    try:
        value_5 = local_t2p_l1090_04032e6ced_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1087_3316335c97_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1088_6ec90a5108_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1089_a8052eb324_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1090_04032e6ced_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l1090_04032e6ced_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_02e6593860(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0(state, local_t2p_l1425_1dcc05f7da_0, local_t2p_l1426_ff7fc8d328_1, local_t2p_l1427_6d872f23b1_2, local_t2p_l1428_22cf8ad1d7_3, local_t2p_l1429_2adeb15a29_4, local_t2p_l1430_1111e09a5c_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0"
    if not _by_value:
        local_t2p_l1425_1dcc05f7da_0 = local_t2p_l1425_1dcc05f7da_0._value if not local_t2p_l1425_1dcc05f7da_0._state else local_t2p_l1425_1dcc05f7da_0.get()
        local_t2p_l1426_ff7fc8d328_1 = local_t2p_l1426_ff7fc8d328_1._value if not local_t2p_l1426_ff7fc8d328_1._state else local_t2p_l1426_ff7fc8d328_1.get()
        local_t2p_l1427_6d872f23b1_2 = local_t2p_l1427_6d872f23b1_2._value if not local_t2p_l1427_6d872f23b1_2._state else local_t2p_l1427_6d872f23b1_2.get()
        local_t2p_l1428_22cf8ad1d7_3 = local_t2p_l1428_22cf8ad1d7_3._value if not local_t2p_l1428_22cf8ad1d7_3._state else local_t2p_l1428_22cf8ad1d7_3.get()
        local_t2p_l1430_1111e09a5c_5 = local_t2p_l1430_1111e09a5c_5._value if not local_t2p_l1430_1111e09a5c_5._state else local_t2p_l1430_1111e09a5c_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0, unit_51fda80c043a, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_da653866c0 = True
    try:
        value_7 = local_t2p_l1425_1dcc05f7da_0
        value_8 = local_t2p_l1426_ff7fc8d328_1
        value_9 = local_t2p_l1430_1111e09a5c_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1427_6d872f23b1_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1428_22cf8ad1d7_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1430_1111e09a5c_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1430_1111e09a5c_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1430_1111e09a5c_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 2.0, True)
        value_22 = unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_085b8adef1(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56(state, local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1, local_t2p_l1551_ca47dee3aa_2, local_t2p_l1552_aea2c7e525_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56"
    if not _by_value:
        local_t2p_l1549_3e30524fd5_0 = local_t2p_l1549_3e30524fd5_0._value if not local_t2p_l1549_3e30524fd5_0._state else local_t2p_l1549_3e30524fd5_0.get()
        local_t2p_l1550_3ce6083f5f_1 = local_t2p_l1550_3ce6083f5f_1._value if not local_t2p_l1550_3ce6083f5f_1._state else local_t2p_l1550_3ce6083f5f_1.get()
        local_t2p_l1552_aea2c7e525_3 = local_t2p_l1552_aea2c7e525_3._value if not local_t2p_l1552_aea2c7e525_3._state else local_t2p_l1552_aea2c7e525_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_9cd39b2d56 = True
    try:
        value_5 = local_t2p_l1550_3ce6083f5f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1552_aea2c7e525_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1549_3e30524fd5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1552_aea2c7e525_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_eec6991b98(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36(state, local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1, local_t2p_l2177_1529e6bfb8_2, local_t2p_l2178_38b58ab1e0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36"
    if not _by_value:
        local_t2p_l2175_b072bcca05_0 = local_t2p_l2175_b072bcca05_0._value if not local_t2p_l2175_b072bcca05_0._state else local_t2p_l2175_b072bcca05_0.get()
        local_t2p_l2176_62e1e9d264_1 = local_t2p_l2176_62e1e9d264_1._value if not local_t2p_l2176_62e1e9d264_1._state else local_t2p_l2176_62e1e9d264_1.get()
        local_t2p_l2177_1529e6bfb8_2 = local_t2p_l2177_1529e6bfb8_2._value if not local_t2p_l2177_1529e6bfb8_2._state else local_t2p_l2177_1529e6bfb8_2.get()
        local_t2p_l2178_38b58ab1e0_3 = local_t2p_l2178_38b58ab1e0_3._value if not local_t2p_l2178_38b58ab1e0_3._state else local_t2p_l2178_38b58ab1e0_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36, unit_51fda80c043a, unit_9efdf695ef3d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36 = True
    try:
        value_5 = local_t2p_l2178_38b58ab1e0_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2175_b072bcca05_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2176_62e1e9d264_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2177_1529e6bfb8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2178_38b58ab1e0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_9e8f76d363(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee(state, local_t2p_l2467_37015ba4b4_0, local_t2p_l2468_49bea95f7b_1, local_t2p_l2469_0abe71dbcf_2, local_t2p_l2470_7d04291b05_3, local_t2p_l2471_eb2834472f_4, local_t2p_l2472_1dd63f55ca_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee"
    if not _by_value:
        local_t2p_l2467_37015ba4b4_0 = local_t2p_l2467_37015ba4b4_0._value if not local_t2p_l2467_37015ba4b4_0._state else local_t2p_l2467_37015ba4b4_0.get()
        local_t2p_l2468_49bea95f7b_1 = local_t2p_l2468_49bea95f7b_1._value if not local_t2p_l2468_49bea95f7b_1._state else local_t2p_l2468_49bea95f7b_1.get()
        local_t2p_l2469_0abe71dbcf_2 = local_t2p_l2469_0abe71dbcf_2._value if not local_t2p_l2469_0abe71dbcf_2._state else local_t2p_l2469_0abe71dbcf_2.get()
        local_t2p_l2470_7d04291b05_3 = local_t2p_l2470_7d04291b05_3._value if not local_t2p_l2470_7d04291b05_3._state else local_t2p_l2470_7d04291b05_3.get()
        local_t2p_l2471_eb2834472f_4 = local_t2p_l2471_eb2834472f_4._value if not local_t2p_l2471_eb2834472f_4._state else local_t2p_l2471_eb2834472f_4.get()
        local_t2p_l2472_1dd63f55ca_5 = local_t2p_l2472_1dd63f55ca_5._value if not local_t2p_l2472_1dd63f55ca_5._state else local_t2p_l2472_1dd63f55ca_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee, unit_51fda80c043a, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee = True
    try:
        value_7 = local_t2p_l2467_37015ba4b4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2468_49bea95f7b_1
        value_10 = local_t2p_l2469_0abe71dbcf_2
        value_11 = local_t2p_l2471_eb2834472f_4
        value_12 = local_t2p_l2470_7d04291b05_3
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2472_1dd63f55ca_5
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_640ef60343(state, value_8, value_9, value_10, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10(state, local_t2p_l2498_a9388efdb3_0, local_t2p_l2499_5ceae92f47_1, local_t2p_l2500_fc8fcd43c5_2, local_t2p_l2501_fd99b11bf2_3, local_t2p_l2502_fdcfea9e7c_4, local_t2p_l2503_c261f21df5_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10"
    if not _by_value:
        local_t2p_l2498_a9388efdb3_0 = local_t2p_l2498_a9388efdb3_0._value if not local_t2p_l2498_a9388efdb3_0._state else local_t2p_l2498_a9388efdb3_0.get()
        local_t2p_l2499_5ceae92f47_1 = local_t2p_l2499_5ceae92f47_1._value if not local_t2p_l2499_5ceae92f47_1._state else local_t2p_l2499_5ceae92f47_1.get()
        local_t2p_l2500_fc8fcd43c5_2 = local_t2p_l2500_fc8fcd43c5_2._value if not local_t2p_l2500_fc8fcd43c5_2._state else local_t2p_l2500_fc8fcd43c5_2.get()
        local_t2p_l2501_fd99b11bf2_3 = local_t2p_l2501_fd99b11bf2_3._value if not local_t2p_l2501_fd99b11bf2_3._state else local_t2p_l2501_fd99b11bf2_3.get()
        local_t2p_l2503_c261f21df5_5 = local_t2p_l2503_c261f21df5_5._value if not local_t2p_l2503_c261f21df5_5._state else local_t2p_l2503_c261f21df5_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10, unit_76991e6ba1af
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_03a1e5dd10 = True
    try:
        value_7 = local_t2p_l2498_a9388efdb3_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2499_5ceae92f47_1
        value_10 = local_t2p_l2503_c261f21df5_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2500_fc8fcd43c5_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2501_fd99b11bf2_3
        value_15 = _Cell(value_14)
        value_16 = unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_04c324e232(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_342a4daa08 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_342a4daa08(state, local_t2p_l2545_8807af011f_0, local_t2p_l2546_dce6c42f17_1, local_t2p_l2547_3033cc2a87_2, local_t2p_l2548_f7114f6555_3, local_t2p_l2549_8e839331d5_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_342a4daa08"
    if not _by_value:
        local_t2p_l2546_dce6c42f17_1 = local_t2p_l2546_dce6c42f17_1._value if not local_t2p_l2546_dce6c42f17_1._state else local_t2p_l2546_dce6c42f17_1.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_342a4daa08, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_342a4daa08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_342a4daa08 = True
    try:
        value_6 = local_t2p_l2546_dce6c42f17_1
        local_t2p_l2550_631005aba6_6 = value_6
        value_8 = local_t2p_l2550_631005aba6_6
        value_9 = "entries"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2551_8c75d7a2aa_11 = value_11
        value_13 = local_t2p_l2550_631005aba6_6
        value_14 = local_t2p_l2551_8c75d7a2aa_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2552_532de5ce98_15 = value_15
        value_17 = local_t2p_l2552_532de5ce98_15
        value_18 = local_t2p_l2550_631005aba6_6
        value_19 = local_t2p_l2551_8c75d7a2aa_11
        value_20 = _Vector([], 0)
        local_t2p_l2553_eb9a87f8f5_20 = _Cell(value_20)
        value_22 = local_t2p_l2553_eb9a87f8f5_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b51e8088e3 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_b51e8088e3(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_b51e8088e3"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b51e8088e3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b51e8088e3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_b51e8088e3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "getPrototypeOf", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
