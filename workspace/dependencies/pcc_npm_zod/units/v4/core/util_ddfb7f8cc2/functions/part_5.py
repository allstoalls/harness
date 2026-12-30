# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f = False
def fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f"
    if not _by_value:
        local_t2p_l142_7614050236_3 = local_t2p_l142_7614050236_3._value if not local_t2p_l142_7614050236_3._state else local_t2p_l142_7614050236_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l143_6d81c35155_5 = value_5
        value_7 = local_t2p_l143_6d81c35155_5
        value_8 = "create"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l144_afba9a0f90_10 = value_10
        value_12 = local_t2p_l143_6d81c35155_5
        value_13 = local_t2p_l144_afba9a0f90_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l145_0cd52f4c23_14 = value_14
        value_16 = local_t2p_l145_0cd52f4c23_14
        value_17 = local_t2p_l143_6d81c35155_5
        value_18 = local_t2p_l144_afba9a0f90_10
        value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l146_e0c98ecf34_19 = value_19
        value_21 = local_t2p_l146_e0c98ecf34_19
        value_22 = "getPrototypeOf"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l147_f90dc91665_24 = value_24
        value_26 = local_t2p_l146_e0c98ecf34_19
        value_27 = local_t2p_l147_f90dc91665_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l148_6d4368a803_28 = value_28
        value_30 = local_t2p_l148_6d4368a803_28
        value_31 = local_t2p_l146_e0c98ecf34_19
        value_32 = local_t2p_l147_f90dc91665_24
        value_33 = local_t2p_l142_7614050236_3
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l149_a3697c3e83_35 = _Cell(value_35)
        value_37 = local_t2p_l149_a3697c3e83_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = _Cell(value_40)
        value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l150_e87f8ce08f_42 = value_42
        value_44 = local_t2p_l150_e87f8ce08f_42
        value_45 = "getOwnPropertyDescriptors"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
        local_t2p_l151_9fc4f6207a_47 = value_47
        value_49 = local_t2p_l150_e87f8ce08f_42
        value_50 = local_t2p_l151_9fc4f6207a_47
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
        local_t2p_l152_3241db987f_51 = value_51
        value_53 = local_t2p_l152_3241db987f_51
        value_54 = local_t2p_l150_e87f8ce08f_42
        value_55 = local_t2p_l151_9fc4f6207a_47
        value_56 = local_t2p_l142_7614050236_3
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l153_32630c5be0_58 = _Cell(value_58)
        value_60 = local_t2p_l153_32630c5be0_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_61, True)
        value_63 = value_62
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_41, value_64], 2)
        local_t2p_l154_d6377fcd0c_65 = _Cell(value_65)
        value_67 = local_t2p_l154_d6377fcd0c_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_68, True)
        value_70 = value_69
        return value_70
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_71
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5(state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, local_t2p_l229_5aaa784563_3, local_t2p_l230_8e22a7c75d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5"
    if not _by_value:
        local_t2p_l229_5aaa784563_3 = local_t2p_l229_5aaa784563_3._value if not local_t2p_l229_5aaa784563_3._state else local_t2p_l229_5aaa784563_3.get()
        local_t2p_l230_8e22a7c75d_4 = local_t2p_l230_8e22a7c75d_4._value if not local_t2p_l230_8e22a7c75d_4._state else local_t2p_l230_8e22a7c75d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5, unit_377699ecef4b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_71a4a3d5067f, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l231_a364d5672e_6 = value_6
        value_8 = local_t2p_l231_a364d5672e_6
        value_9 = "ownKeys"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l232_30d45adcf1_11 = value_11
        value_13 = local_t2p_l231_a364d5672e_6
        value_14 = local_t2p_l232_30d45adcf1_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l233_e0ea624ee3_15 = value_15
        value_17 = local_t2p_l233_e0ea624ee3_15
        value_18 = local_t2p_l231_a364d5672e_6
        value_19 = local_t2p_l232_30d45adcf1_11
        value_20 = local_t2p_l230_8e22a7c75d_4
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l234_99f8724dff_22 = _Cell(value_22)
        value_24 = local_t2p_l234_99f8724dff_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_27, True)
        local_t2p_l235_26c22d455c_28 = value_28
        value_30 = local_t2p_l235_26c22d455c_28
        value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_30, 0.0, True)
        local_t2p_l236_fe30b3e5b5_31 = value_31
        value_33 = None
        try:
            try:
                while True:
                    value_35 = local_t2p_l236_fe30b3e5b5_31
                    value_36 = value_35 >= 0.0
                    value_37 = value_36
                    if not value_37:
                        break
                    try:
                        def value_38():
                            nonlocal local_t2p_l229_5aaa784563_3, local_t2p_l230_8e22a7c75d_4, local_t2p_l236_fe30b3e5b5_31
                            value_39 = local_t2p_l235_26c22d455c_28
                            value_40 = local_t2p_l236_fe30b3e5b5_31
                            value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_39, value_40, True)
                            local_t2p_l237_c486ecb3d7_41 = value_41
                            value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
                            local_t2p_l238_82cc8a8f4f_43 = value_43
                            value_45 = local_t2p_l238_82cc8a8f4f_43
                            value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l239_4a1fc9c484_46 = value_46
                            value_48 = local_t2p_l239_4a1fc9c484_46
                            value_49 = "getOwnPropertyDescriptor"
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                            value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_50, True)
                            local_t2p_l240_b2de68daa3_51 = value_51
                            value_53 = local_t2p_l239_4a1fc9c484_46
                            value_54 = local_t2p_l240_b2de68daa3_51
                            value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_54, True)
                            local_t2p_l241_ea025e53d8_55 = value_55
                            value_57 = local_t2p_l241_ea025e53d8_55
                            value_58 = local_t2p_l239_4a1fc9c484_46
                            value_59 = local_t2p_l240_b2de68daa3_51
                            value_60 = local_t2p_l230_8e22a7c75d_4
                            value_61 = _Cell(value_60)
                            value_62 = local_t2p_l237_c486ecb3d7_41
                            value_63 = _Cell(value_62)
                            value_64 = _Vector([value_61, value_63], 2)
                            local_t2p_l242_b6edf2537f_64 = _Cell(value_64)
                            value_66 = local_t2p_l242_b6edf2537f_64
                            value_67 = value_66
                            value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_57, value_58, value_59, value_67, True)
                            value_69 = value_68
                            value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_69, True)
                            value_71 = local_t2p_l238_82cc8a8f4f_43
                            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
                            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "enumerable", True)
                            value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_73, True)
                            value_75 = not (value_74)
                            value_76 = value_75
                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
                            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_77, True)
                            if value_78:
                                raise _Continue()
                            else:
                                pass
                            value_79 = local_t2p_l238_82cc8a8f4f_43
                            value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
                            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "get", True)
                            value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
                            if value_82:
                                def value_83():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_83()
                                    return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403), (state, ))
                                value_84 = value_83()
                                value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4430", "deferProp", 3.0, "function deferProp(target, key, getter) {\n    Object.defineProperty(target, key, {\n        get() {\n            const value = getter();\n            assignProp(this, key, value);\n            return value;\n        },\n        enumerable: true,\n        configurable: true,\n    });\n}", True, True, value_84, True)
                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_87 = local_t2p_l229_5aaa784563_3
                                value_88 = _Cell(value_87)
                                value_89 = local_t2p_l237_c486ecb3d7_41
                                value_90 = _Cell(value_89)
                                value_91 = local_t2p_l230_8e22a7c75d_4
                                value_92 = _Cell(value_91)
                                value_93 = local_t2p_l237_c486ecb3d7_41
                                value_94 = _Cell(value_93)
                                def value_95(capture0, capture1):
                                    def invoke(argument2, argument3, argument4, argument5):
                                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_cf8e7bcf1e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_96 = capture0._value if not capture0._state else capture0.get()
                                        value_97 = _storage._copy_e18b50ad06c684(value_96, True)
                                        value_98 = _Cell(value_97)
                                        value_99 = capture1._value if not capture1._state else capture1.get()
                                        value_100 = _storage._copy_e18b50ad06c684(value_99, True)
                                        value_101 = _Cell(value_100)
                                        return value_95(value_98, value_101)
                                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_cf8e7bcf1e, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_cf8e7bcf1e), (state, capture0, capture1,))
                                value_102 = value_95(value_92, value_94)
                                value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => source[key]", False, True, value_102, True)
                                value_104 = _Cell(value_103)
                                value_105 = _Vector([value_88, value_90, value_104], 3)
                                local_t2p_l243_ca8ea9adc4_105 = _Cell(value_105)
                                value_107 = local_t2p_l243_ca8ea9adc4_105
                                value_108 = value_107
                                value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_85, value_86, value_108, "deferProp", True, True)
                            else:
                                def value_110():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_110()
                                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8), (state, ))
                                value_111 = value_110()
                                value_112 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5021", "putProp", 3.0, "function putProp(target, key, value) {\n    if (key in target)\n        assignProp(target, key, value);\n    else\n        target[key] = value;\n}", True, True, value_111, True)
                                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_114 = local_t2p_l229_5aaa784563_3
                                value_115 = _Cell(value_114)
                                value_116 = local_t2p_l237_c486ecb3d7_41
                                value_117 = _Cell(value_116)
                                value_118 = local_t2p_l238_82cc8a8f4f_43
                                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
                                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_119, "value", True)
                                value_121 = _Cell(value_120)
                                value_122 = _Vector([value_115, value_117, value_121], 3)
                                local_t2p_l244_a1c0e986e2_122 = _Cell(value_122)
                                value_124 = local_t2p_l244_a1c0e986e2_122
                                value_125 = value_124
                                value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_112, value_113, value_125, "putProp", True, True)
                        value_38()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_127():
                            nonlocal local_t2p_l229_5aaa784563_3, local_t2p_l230_8e22a7c75d_4, local_t2p_l236_fe30b3e5b5_31
                            value_128 = local_t2p_l235_26c22d455c_28
                            value_129 = local_t2p_l236_fe30b3e5b5_31
                            value_130 = value_129 + 1.0
                            value_131 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_128, value_130, True)
                            local_t2p_l236_fe30b3e5b5_31 = value_131
                        value_127()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_34:
                if value_34.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l245_2dbae27358_131 = _Cell(value_34.value)
                    value_133 = None
                    try:
                        try:
                            def value_135():
                                nonlocal local_t2p_l229_5aaa784563_3, local_t2p_l230_8e22a7c75d_4, local_t2p_l236_fe30b3e5b5_31
                                value_136 = local_t2p_l235_26c22d455c_28
                                value_137 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_136, True)
                            value_135()
                        except _Thrown as value_134:
                            if value_134.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l246_0cb76d6b74_137 = _Cell(value_134.value)
                            else:
                                raise
                    except BaseException as value_134:
                        value_133 = value_134
                    if not isinstance(value_133, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_133):
                                pass
                        except BaseException as value_134:
                            value_133 = value_134
                    if value_133 is not None:
                        raise value_133
                    value_139 = local_t2p_l245_2dbae27358_131._value if not local_t2p_l245_2dbae27358_131._state else local_t2p_l245_2dbae27358_131.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_139, True)
                else:
                    raise
        except BaseException as value_34:
            value_33 = value_34
        if not isinstance(value_33, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_33):
                    value_140 = local_t2p_l235_26c22d455c_28
                    value_141 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_140, True)
            except BaseException as value_34:
                value_33 = value_34
        if value_33 is not None:
            raise value_33
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_142)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_baee30a663 = False
def fn____npm_cache_packages_e149b34141797f1bdf_baee30a663(state, local_t2p_l715_cfe8407563_0, local_t2p_l716_627dc18c6e_1, local_t2p_l717_52e2ccf3b4_2, local_t2p_l718_7619bdef54_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_baee30a663"
    if not _by_value:
        local_t2p_l718_7619bdef54_3 = local_t2p_l718_7619bdef54_3._value if not local_t2p_l718_7619bdef54_3._state else local_t2p_l718_7619bdef54_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_baee30a663, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_baee30a663:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_baee30a663 = True
    try:
        value_5 = local_t2p_l718_7619bdef54_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "string"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = local_t2p_l718_7619bdef54_3
            value_15 = value_16
        else:
            value_17 = local_t2p_l718_7619bdef54_3
            local_t2p_l719_923b901014_17 = value_17
            value_19 = local_t2p_l719_923b901014_17
            value_20 = value_19.tag
            value_21 = value_20 == 0
            value_22 = value_21
            if not value_21:
                value_23 = local_t2p_l719_923b901014_17
                value_24 = value_23.tag
                value_25 = value_24 == 1
                value_22 = value_25
            if value_22:
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_26 = value_27
            else:
                value_28 = local_t2p_l719_923b901014_17
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "message", True)
                value_26 = value_29
            value_30 = value_26
            value_15 = value_30
        return value_15
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77 = False
def fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77(state, local_t2p_l1148_47a2de92d5_0, local_t2p_l1149_9821e3a5c3_1, local_t2p_l1150_5c304d2740_2, local_t2p_l1151_df4acaaa09_3, local_t2p_l1152_98e9b8f484_4, local_t2p_l1153_6cd3bb7472_5, local_t2p_l1154_e0e91b4285_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77"
    if not _by_value:
        local_t2p_l1151_df4acaaa09_3 = local_t2p_l1151_df4acaaa09_3._value if not local_t2p_l1151_df4acaaa09_3._state else local_t2p_l1151_df4acaaa09_3.get()
        local_t2p_l1152_98e9b8f484_4 = local_t2p_l1152_98e9b8f484_4._value if not local_t2p_l1152_98e9b8f484_4._state else local_t2p_l1152_98e9b8f484_4.get()
        local_t2p_l1153_6cd3bb7472_5 = local_t2p_l1153_6cd3bb7472_5._value if not local_t2p_l1153_6cd3bb7472_5._state else local_t2p_l1153_6cd3bb7472_5.get()
        local_t2p_l1154_e0e91b4285_6 = local_t2p_l1154_e0e91b4285_6._value if not local_t2p_l1154_e0e91b4285_6._state else local_t2p_l1154_e0e91b4285_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77, unit_232313f05355, unit_4412a4f85fff, unit_51fda80c043a, unit_71a4a3d5067f, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a6ebd21cccb4, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proto", False, True)
        local_t2p_l1155_4e1c5f6b6a_8 = value_8
        value_10 = local_t2p_l1155_4e1c5f6b6a_8
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:29839", "claim", 2.0, "function claim(inst, sentinel) {\n    const proto = Object.getPrototypeOf(inst);\n    // Runs on every construction, so `in` rather than the costlier `hasOwnProperty.call`. Sentinels are keys the group itself defines.\n    return sentinel in proto ? undefined : proto;\n}", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l1151_df4acaaa09_3
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1152_98e9b8f484_4
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_16, value_18], 2)
        local_t2p_l1156_b2736ff5fa_19 = _Cell(value_19)
        value_21 = local_t2p_l1156_b2736ff5fa_19
        value_22 = value_21
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_22, "claim", True, True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_23, True)
        value_25 = local_t2p_l1155_4e1c5f6b6a_8
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        value_28 = not (value_27)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_32
        else:
            pass
        value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1157_6c11c070c5_33 = value_33
        value_35 = local_t2p_l1157_6c11c070c5_33
        value_36 = "defineProperty"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l1158_8d21511e14_38 = value_38
        value_40 = local_t2p_l1157_6c11c070c5_33
        value_41 = local_t2p_l1158_8d21511e14_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l1159_12f04476ea_42 = value_42
        value_44 = local_t2p_l1159_12f04476ea_42
        value_45 = local_t2p_l1157_6c11c070c5_33
        value_46 = local_t2p_l1158_8d21511e14_38
        value_47 = local_t2p_l1155_4e1c5f6b6a_8
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l1152_98e9b8f484_4
        value_51 = _Cell(value_50)
        value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1160_6c8c034605_52 = value_52
        value_54 = local_t2p_l1160_6c8c034605_52
        value_55 = True
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_54, "configurable", value_56, True)
        value_58 = local_t2p_l1160_6c8c034605_52
        value_59 = local_t2p_l1152_98e9b8f484_4
        value_60 = _Cell(value_59)
        value_61 = local_t2p_l1153_6cd3bb7472_5
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l1154_e0e91b4285_6
        value_64 = _Cell(value_63)
        def value_65(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_66 = capture0._value if not capture0._state else capture0.get()
                value_67 = _storage._copy_e18b50ad06c684(value_66, True)
                value_68 = _Cell(value_67)
                value_69 = capture1._value if not capture1._state else capture1.get()
                value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                value_71 = _Cell(value_70)
                value_72 = capture2._value if not capture2._state else capture2.get()
                value_73 = _storage._copy_e18b50ad06c684(value_72, True)
                value_74 = _Cell(value_73)
                return value_65(value_68, value_71, value_74)
            return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59), (state, capture0, capture1, capture2,))
        value_75 = value_65(value_60, value_62, value_64)
        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n            // Shadowed before computing, so a re-entrant read from a self-referential shape resolves to undefined instead of running the getter again. A data property rather than an accessor: an own accessor is the dictionary-mode transition this exists to avoid.\n            const desc = { configurable: true, writable: true, enumerable, value: undefined };\n            Object.defineProperty(this, key, desc);\n            // a compute that throws leaves the shadow behind, so later reads answer undefined instead of re-throwing; `defineLazy` did the same, and `defineLazyInternal`'s delete-on-catch would cost bytes in every bundle for a case only a throwing user getter reaches\n            desc.value = make(this);\n            Object.defineProperty(this, key, desc);\n            return desc.value;\n        }", False, True, value_75, True)
        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_58, "get", value_76, True)
        value_78 = local_t2p_l1160_6c8c034605_52
        value_79 = local_t2p_l1152_98e9b8f484_4
        value_80 = _Cell(value_79)
        value_81 = local_t2p_l1154_e0e91b4285_6
        value_82 = _Cell(value_81)
        def value_83(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_84 = capture0._value if not capture0._state else capture0.get()
                value_85 = _storage._copy_e18b50ad06c684(value_84, True)
                value_86 = _Cell(value_85)
                value_87 = capture1._value if not capture1._state else capture1.get()
                value_88 = _storage._copy_e18b50ad06c684(value_87, True)
                value_89 = _Cell(value_88)
                return value_83(value_86, value_89)
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4), (state, capture0, capture1,))
        value_90 = value_83(value_80, value_82)
        value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 1.0, "set(value) {\n            Object.defineProperty(this, key, { configurable: true, writable: true, enumerable, value });\n        }", False, True, value_90, True)
        value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_78, "set", value_91, True)
        value_93 = local_t2p_l1160_6c8c034605_52
        value_94 = value_93
        value_95 = _Cell(value_94)
        value_96 = _Vector([value_49, value_51, value_95], 3)
        local_t2p_l1161_eed74e8b28_96 = _Cell(value_96)
        value_98 = local_t2p_l1161_eed74e8b28_96
        value_99 = value_98
        value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_99, True)
        value_101 = value_100
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_102
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb(state, local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1, local_t2p_l1164_4b9bf41520_2, local_t2p_l1165_8bd52573a1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb"
    if not _by_value:
        local_t2p_l1165_8bd52573a1_3 = local_t2p_l1165_8bd52573a1_3._value if not local_t2p_l1165_8bd52573a1_3._state else local_t2p_l1165_8bd52573a1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_a28d0c353178, unit_a4969f2b5aad, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fn", False, True)
        local_t2p_l1166_b1b476dc6f_5 = value_5
        value_7 = local_t2p_l1166_b1b476dc6f_5
        value_8 = local_t2p_l1165_8bd52573a1_3
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fn", 0.0, "() => value", False, True, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_15, True)
        value_17 = local_t2p_l1166_b1b476dc6f_5
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        local_t2p_l1167_fd2efa5cf4_18 = value_18
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_def400f395
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_20, "CONSTANT_CATCH", True)
        local_t2p_l1168_3f78e27409_21 = value_21
        value_23 = True
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        local_t2p_l1169_09211bbcc4_24 = value_24
        value_26 = local_t2p_l1167_fd2efa5cf4_18
        value_27 = local_t2p_l1168_3f78e27409_21
        value_28 = local_t2p_l1169_09211bbcc4_24
        value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
        value_30 = local_t2p_l1169_09211bbcc4_24
        value_31 = value_30
        value_32 = value_31
        value_33 = local_t2p_l1166_b1b476dc6f_5
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        return value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3(state, local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1, local_t2p_l1234_31d2410eb2_2, local_t2p_l1235_32a929953e_3, local_t2p_l1236_b2972e2f1a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3"
    if not _by_value:
        local_t2p_l1232_a20fc405fc_0 = local_t2p_l1232_a20fc405fc_0._value if not local_t2p_l1232_a20fc405fc_0._state else local_t2p_l1232_a20fc405fc_0.get()
        local_t2p_l1233_02930c609c_1 = local_t2p_l1233_02930c609c_1._value if not local_t2p_l1233_02930c609c_1._state else local_t2p_l1233_02930c609c_1.get()
        local_t2p_l1234_31d2410eb2_2 = local_t2p_l1234_31d2410eb2_2._value if not local_t2p_l1234_31d2410eb2_2._state else local_t2p_l1234_31d2410eb2_2.get()
        local_t2p_l1236_b2972e2f1a_4 = local_t2p_l1236_b2972e2f1a_4._value if not local_t2p_l1236_b2972e2f1a_4._state else local_t2p_l1236_b2972e2f1a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3 = True
    try:
        value_6 = local_t2p_l1232_a20fc405fc_0
        value_7 = local_t2p_l1236_b2972e2f1a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1233_02930c609c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1234_31d2410eb2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1236_b2972e2f1a_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_c107755e69(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142(state, local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1, local_t2p_l1267_d33e6ac9cb_2, local_t2p_l1268_099379b84d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142"
    if not _by_value:
        local_t2p_l1265_ed8f8ec145_0 = local_t2p_l1265_ed8f8ec145_0._value if not local_t2p_l1265_ed8f8ec145_0._state else local_t2p_l1265_ed8f8ec145_0.get()
        local_t2p_l1266_4b898b4f34_1 = local_t2p_l1266_4b898b4f34_1._value if not local_t2p_l1266_4b898b4f34_1._state else local_t2p_l1266_4b898b4f34_1.get()
        local_t2p_l1268_099379b84d_3 = local_t2p_l1268_099379b84d_3._value if not local_t2p_l1268_099379b84d_3._state else local_t2p_l1268_099379b84d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142, unit_51fda80c043a, unit_72f18560c671
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142 = True
    try:
        value_5 = local_t2p_l1268_099379b84d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1265_ed8f8ec145_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1266_4b898b4f34_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1268_099379b84d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_b723e2e628(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1(state, local_t2p_l1457_fed9838c88_0, local_t2p_l1458_85e10000f8_1, local_t2p_l1459_5bea5bb229_2, local_t2p_l1460_7bb92ece33_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1"
    if not _by_value:
        local_t2p_l1457_fed9838c88_0 = local_t2p_l1457_fed9838c88_0._value if not local_t2p_l1457_fed9838c88_0._state else local_t2p_l1457_fed9838c88_0.get()
        local_t2p_l1458_85e10000f8_1 = local_t2p_l1458_85e10000f8_1._value if not local_t2p_l1458_85e10000f8_1._state else local_t2p_l1458_85e10000f8_1.get()
        local_t2p_l1460_7bb92ece33_3 = local_t2p_l1460_7bb92ece33_3._value if not local_t2p_l1460_7bb92ece33_3._state else local_t2p_l1460_7bb92ece33_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1 = True
    try:
        value_5 = local_t2p_l1460_7bb92ece33_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1457_fed9838c88_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1458_85e10000f8_1
        value_10 = _Cell(value_9)
        value_11 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_0107277efa(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b = False
def fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b(state, local_t2p_l1674_9f13339adc_0, local_t2p_l1675_fb8b5f4f14_1, local_t2p_l1676_cd24b91367_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b = True
    try:
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1677_ab66f141b7_4 = value_4
        value_6 = local_t2p_l1677_ab66f141b7_4
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "MIN_SAFE_INTEGER", True)
        value_9 = _Cell(value_8)
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "MAX_SAFE_INTEGER", True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_9, value_12], 2)
        local_t2p_l1678_c6eacc41ab_13 = _Cell(value_13)
        value_15 = local_t2p_l1678_c6eacc41ab_13
        value_16 = value_15
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_16, True)
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_6, "safeint", value_17, True)
        value_19 = local_t2p_l1677_ab66f141b7_4
        value_20 = 2147483648.0
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
        value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = 2147483647.0
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_23, value_26], 2)
        local_t2p_l1679_46fe852cfd_27 = _Cell(value_27)
        value_29 = local_t2p_l1679_46fe852cfd_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_30, True)
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "int32", value_31, True)
        value_33 = local_t2p_l1677_ab66f141b7_4
        value_34 = 0.0
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
        value_36 = _Cell(value_35)
        value_37 = 4294967295.0
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_36, value_39], 2)
        local_t2p_l1680_abe991f14e_40 = _Cell(value_40)
        value_42 = local_t2p_l1680_abe991f14e_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_43, True)
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_33, "uint32", value_44, True)
        value_46 = local_t2p_l1677_ab66f141b7_4
        value_47 = 3.4028234663852886e38
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
        value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_48, True)
        value_50 = _Cell(value_49)
        value_51 = 3.4028234663852886e38
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_50, value_53], 2)
        local_t2p_l1681_d4ba3146b3_54 = _Cell(value_54)
        value_56 = local_t2p_l1681_d4ba3146b3_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_57, True)
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "float32", value_58, True)
        value_60 = local_t2p_l1677_ab66f141b7_4
        value_61 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "MAX_VALUE", True)
        value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_62, True)
        value_64 = _Cell(value_63)
        value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "MAX_VALUE", True)
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_64, value_67], 2)
        local_t2p_l1682_9317f877b3_68 = _Cell(value_68)
        value_70 = local_t2p_l1682_9317f877b3_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_71, True)
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_60, "float64", value_72, True)
        value_74 = local_t2p_l1677_ab66f141b7_4
        value_75 = value_74
        return value_75
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98(state, local_t2p_l1796_098da13589_0, local_t2p_l1797_583abe6cce_1, local_t2p_l1798_f92d3c0738_2, local_t2p_l1799_9a9d270da1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98"
    if not _by_value:
        local_t2p_l1799_9a9d270da1_3 = local_t2p_l1799_9a9d270da1_3._value if not local_t2p_l1799_9a9d270da1_3._state else local_t2p_l1799_9a9d270da1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98 = True
    try:
        value_5 = local_t2p_l1799_9a9d270da1_3
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_5, True)
        local_t2p_l1800_9f6d11f8b0_6 = value_6
        local_t2p_l1801_9eb8df6596_7 = _Cell(None, False)
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l1800_9f6d11f8b0_6
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_11, 0.0, True)
                local_t2p_l1801_9eb8df6596_7._value = value_12
                local_t2p_l1801_9eb8df6596_7._state = 0
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1802_17c11b5b6a_12 = _Cell(value_10.value)
                    value_14 = None
                    try:
                        try:
                            def value_16():
                                nonlocal local_t2p_l1799_9a9d270da1_3
                                value_17 = None
                                try:
                                    try:
                                        value_19 = local_t2p_l1800_9f6d11f8b0_6
                                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_19, True)
                                    except _Thrown as value_18:
                                        if value_18.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1803_f4c2f3757b_20 = _Cell(value_18.value)
                                        else:
                                            raise
                                except BaseException as value_18:
                                    value_17 = value_18
                                if not isinstance(value_17, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_17):
                                            pass
                                    except BaseException as value_18:
                                        value_17 = value_18
                                if value_17 is not None:
                                    raise value_17
                            value_16()
                        except _Thrown as value_15:
                            if value_15.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1804_e97a3c71a2_21 = _Cell(value_15.value)
                            else:
                                raise
                    except BaseException as value_15:
                        value_14 = value_15
                    if not isinstance(value_14, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_14):
                                pass
                        except BaseException as value_15:
                            value_14 = value_15
                    if value_14 is not None:
                        raise value_14
                    value_23 = local_t2p_l1802_17c11b5b6a_12._value if not local_t2p_l1802_17c11b5b6a_12._state else local_t2p_l1802_17c11b5b6a_12.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_23, True)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        value_24 = local_t2p_l1801_9eb8df6596_7._value if not local_t2p_l1801_9eb8df6596_7._state else local_t2p_l1801_9eb8df6596_7.get()
        value_25 = value_24
        local_t2p_l1805_e6b1443515_25 = value_25
        local_t2p_l1806_b3808705ac_26 = _Cell(None, False)
        value_28 = None
        try:
            try:
                value_30 = local_t2p_l1800_9f6d11f8b0_6
                value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_30, 1.0, True)
                local_t2p_l1806_b3808705ac_26._value = value_31
                local_t2p_l1806_b3808705ac_26._state = 0
            except _Thrown as value_29:
                if value_29.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1807_3763327257_31 = _Cell(value_29.value)
                    value_33 = None
                    try:
                        try:
                            def value_35():
                                nonlocal local_t2p_l1799_9a9d270da1_3
                                value_36 = None
                                try:
                                    try:
                                        value_38 = local_t2p_l1800_9f6d11f8b0_6
                                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_38, True)
                                    except _Thrown as value_37:
                                        if value_37.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1808_8d3b704df6_39 = _Cell(value_37.value)
                                        else:
                                            raise
                                except BaseException as value_37:
                                    value_36 = value_37
                                if not isinstance(value_36, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_36):
                                            pass
                                    except BaseException as value_37:
                                        value_36 = value_37
                                if value_36 is not None:
                                    raise value_36
                            value_35()
                        except _Thrown as value_34:
                            if value_34.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1809_c7c1522d57_40 = _Cell(value_34.value)
                            else:
                                raise
                    except BaseException as value_34:
                        value_33 = value_34
                    if not isinstance(value_33, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_33):
                                pass
                        except BaseException as value_34:
                            value_33 = value_34
                    if value_33 is not None:
                        raise value_33
                    value_42 = local_t2p_l1807_3763327257_31._value if not local_t2p_l1807_3763327257_31._state else local_t2p_l1807_3763327257_31.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_42, True)
                else:
                    raise
        except BaseException as value_29:
            value_28 = value_29
        if not isinstance(value_28, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_28):
                    pass
            except BaseException as value_29:
                value_28 = value_29
        if value_28 is not None:
            raise value_28
        value_43 = local_t2p_l1806_b3808705ac_26._value if not local_t2p_l1806_b3808705ac_26._state else local_t2p_l1806_b3808705ac_26.get()
        value_44 = value_43
        local_t2p_l1810_149d83d473_44 = value_44
        value_46 = local_t2p_l1800_9f6d11f8b0_6
        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_46, 2.0, True)
        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        local_t2p_l1811_fc8bc43709_48 = value_48
        value_50 = local_t2p_l1811_fc8bc43709_48
        value_51 = "isNaN"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l1812_08ddfd15f3_53 = value_53
        value_55 = local_t2p_l1811_fc8bc43709_48
        value_56 = local_t2p_l1812_08ddfd15f3_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l1813_869e7240c7_57 = value_57
        value_59 = local_t2p_l1813_869e7240c7_57
        value_60 = local_t2p_l1811_fc8bc43709_48
        value_61 = local_t2p_l1812_08ddfd15f3_53
        value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        local_t2p_l1814_a6b4e07565_62 = value_62
        value_64 = local_t2p_l1814_a6b4e07565_62
        value_65 = "parseInt"
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
        local_t2p_l1815_54b1aa7ace_67 = value_67
        value_69 = local_t2p_l1814_a6b4e07565_62
        value_70 = local_t2p_l1815_54b1aa7ace_67
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
        local_t2p_l1816_4de8ee08d1_71 = value_71
        value_73 = local_t2p_l1816_4de8ee08d1_71
        value_74 = local_t2p_l1814_a6b4e07565_62
        value_75 = local_t2p_l1815_54b1aa7ace_67
        value_76 = local_t2p_l1805_e6b1443515_25
        value_77 = _Cell(value_76)
        value_78 = 10.0
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_78,))
        value_80 = _Cell(value_79)
        value_81 = _Vector([value_77, value_80], 2)
        local_t2p_l1817_f1d8fe27b6_81 = _Cell(value_81)
        value_83 = local_t2p_l1817_f1d8fe27b6_81
        value_84 = value_83
        value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_84, True)
        value_86 = value_85
        value_87 = _Cell(value_86)
        value_88 = _Vector([value_87], 1)
        local_t2p_l1818_e739cb0fcb_88 = _Cell(value_88)
        value_90 = local_t2p_l1818_e739cb0fcb_88
        value_91 = value_90
        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_91, True)
        value_93 = value_92
        raise _Return(value_93)
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_94)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb = False
def fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb(state, local_t2p_l1827_f7662526a7_0, local_t2p_l1828_cf725f22ef_1, local_t2p_l1829_2c9532b21a_2, local_t2p_l1830_6c6df83558_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb"
    if not _by_value:
        local_t2p_l1827_f7662526a7_0 = local_t2p_l1827_f7662526a7_0._value if not local_t2p_l1827_f7662526a7_0._state else local_t2p_l1827_f7662526a7_0.get()
        local_t2p_l1828_cf725f22ef_1 = local_t2p_l1828_cf725f22ef_1._value if not local_t2p_l1828_cf725f22ef_1._state else local_t2p_l1828_cf725f22ef_1.get()
        local_t2p_l1830_6c6df83558_3 = local_t2p_l1830_6c6df83558_3._value if not local_t2p_l1830_6c6df83558_3._state else local_t2p_l1830_6c6df83558_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb = True
    try:
        value_5 = local_t2p_l1830_6c6df83558_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1827_f7662526a7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1828_cf725f22ef_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1830_6c6df83558_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_83a026f2af(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712(state, local_t2p_l1926_14e96e0839_0, local_t2p_l1927_99582d3672_1, local_t2p_l1928_f233828936_2, local_t2p_l1929_4085aa7148_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712, unit_27fa1200fdb8, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712 = True
    try:
        value_5 = True
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_5,))
        local_t2p_l1930_d101fcf8e2_6 = value_6
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = local_t2p_l1930_d101fcf8e2_6
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_8, value_9, False, True)
        value_11 = local_t2p_l1930_d101fcf8e2_6
        value_12 = value_11
        value_13 = value_12
        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        return value_14
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc = False
def fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc, unit_73e301235121, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:401", "getEnumValues", 1.0, "function getEnumValues(entries) {\n    const numericValues = Object.values(entries).filter((v) => typeof v === \"number\");\n    const values = Object.entries(entries)\n        .filter(([k, _]) => numericValues.indexOf(+k) === -1)\n        .map(([_, v]) => v);\n    return values;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19, unit_73e301235121, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:1449", "cached", 1.0, "function cached(getter) {\n    return new Cached(getter);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01, unit_73e301235121, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:8008", "isObject", 1.0, "function isObject(data) {\n    return typeof data === \"object\" && data !== null && !Array.isArray(data);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8dd50283d5
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821(state, local_t2p_l2164_d42d538b08_0, local_t2p_l2165_2db45e4e8b_1, local_t2p_l2166_d0676de4a1_2, local_t2p_l2167_87c3888e67_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821"
    if not _by_value:
        local_t2p_l2164_d42d538b08_0 = local_t2p_l2164_d42d538b08_0._value if not local_t2p_l2164_d42d538b08_0._state else local_t2p_l2164_d42d538b08_0.get()
        local_t2p_l2165_2db45e4e8b_1 = local_t2p_l2165_2db45e4e8b_1._value if not local_t2p_l2165_2db45e4e8b_1._state else local_t2p_l2165_2db45e4e8b_1.get()
        local_t2p_l2167_87c3888e67_3 = local_t2p_l2167_87c3888e67_3._value if not local_t2p_l2167_87c3888e67_3._state else local_t2p_l2167_87c3888e67_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821, unit_51fda80c043a, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821 = True
    try:
        value_5 = local_t2p_l2165_2db45e4e8b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2167_87c3888e67_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2164_d42d538b08_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2167_87c3888e67_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2167_87c3888e67_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2167_87c3888e67_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2167_87c3888e67_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_385700f4e6(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e60219a637 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e60219a637(state, local_t2p_l2172_eb77ed1e84_0, local_t2p_l2173_c718be7f16_1, local_t2p_l2174_e12d54565e_2, local_t2p_l2175_b072bcca05_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e60219a637"
    if not _by_value:
        local_t2p_l2172_eb77ed1e84_0 = local_t2p_l2172_eb77ed1e84_0._value if not local_t2p_l2172_eb77ed1e84_0._state else local_t2p_l2172_eb77ed1e84_0.get()
        local_t2p_l2173_c718be7f16_1 = local_t2p_l2173_c718be7f16_1._value if not local_t2p_l2173_c718be7f16_1._state else local_t2p_l2173_c718be7f16_1.get()
        local_t2p_l2175_b072bcca05_3 = local_t2p_l2175_b072bcca05_3._value if not local_t2p_l2175_b072bcca05_3._state else local_t2p_l2175_b072bcca05_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e60219a637, unit_178ba6e42234, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e60219a637:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e60219a637 = True
    try:
        value_5 = local_t2p_l2173_c718be7f16_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2175_b072bcca05_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2172_eb77ed1e84_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2175_b072bcca05_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2175_b072bcca05_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_46c312678b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf, unit_178ba6e42234, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e771134143(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e771134143, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e771134143), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:24212", "parsedType", 1.0, "function parsedType(data) {\n    const t = typeof data;\n    switch (t) {\n        case \"number\": {\n            return Number.isNaN(data) ? \"nan\" : \"number\";\n        }\n        case \"object\": {\n            if (data === null) {\n                return \"null\";\n            }\n            if (Array.isArray(data)) {\n                return \"array\";\n            }\n            const obj = data;\n            if (obj && Object.getPrototypeOf(obj) !== Object.prototype && \"constructor\" in obj && obj.constructor) {\n                return obj.constructor.name;\n            }\n        }\n    }\n    return t;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad, unit_73e301235121, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:26060", "uint8ArrayToBase64url", 1.0, "function uint8ArrayToBase64url(bytes) {\n    return uint8ArrayToBase64(bytes).replace(/\\+/g, \"-\").replace(/\\//g, \"_\").replace(/=/g, \"\");\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461, unit_73e301235121, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:27461", "members", 2.0, "function members(proto, table) {\n    for (const key in table) {\n        const desc = Object.getOwnPropertyDescriptor(table, key);\n        // a getter installs as written, so it stays live: `description` reads through to the registry on every access. not enumerable: an object literal's is, and a prototype member never was\n        if (desc.get)\n            Object.defineProperty(proto, key, { ...desc, enumerable: false });\n        // a method materializes bound on first read, which is what keeps a detached member working: `const opt = schema.optional; opt()`\n        else\n            defineBound(proto, key, desc.value);\n    }\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "propertyKeyTypes", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
