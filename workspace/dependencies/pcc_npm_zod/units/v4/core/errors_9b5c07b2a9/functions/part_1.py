# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_2697da77a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2697da77a7(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4, local_t2p_l27_bbe1d21ecf_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2697da77a7"
    if not _by_value:
        local_t2p_l25_e68f9c066f_3 = local_t2p_l25_e68f9c066f_3._value if not local_t2p_l25_e68f9c066f_3._state else local_t2p_l25_e68f9c066f_3.get()
        local_t2p_l26_3953cfda15_4 = local_t2p_l26_3953cfda15_4._value if not local_t2p_l26_3953cfda15_4._state else local_t2p_l26_3953cfda15_4.get()
        local_t2p_l27_bbe1d21ecf_5 = local_t2p_l27_bbe1d21ecf_5._value if not local_t2p_l27_bbe1d21ecf_5._state else local_t2p_l27_bbe1d21ecf_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2697da77a7, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2697da77a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2697da77a7 = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "prototype", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "hasOwnProperty", True)
        local_t2p_l28_fa5f01525c_9 = value_9
        value_11 = local_t2p_l28_fa5f01525c_9
        value_12 = "call"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l29_4c5d1997b2_14 = value_14
        value_16 = local_t2p_l28_fa5f01525c_9
        value_17 = local_t2p_l29_4c5d1997b2_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l30_f4b3324412_18 = value_18
        value_20 = local_t2p_l30_f4b3324412_18
        value_21 = local_t2p_l28_fa5f01525c_9
        value_22 = local_t2p_l29_4c5d1997b2_14
        value_23 = local_t2p_l25_e68f9c066f_3
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l26_3953cfda15_4
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l31_c45a39a612_27 = _Cell(value_27)
        value_29 = local_t2p_l31_c45a39a612_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_30, True)
        value_32 = value_31
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        value_34 = not (value_33)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = local_t2p_l26_3953cfda15_4
            value_39 = "__proto__"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_38, value_40, True)
            value_42 = value_41
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
            if value_44:
                value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l32_adacdc6612_45 = value_45
                value_47 = local_t2p_l32_adacdc6612_45
                value_48 = "defineProperty"
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
                local_t2p_l33_2273933e52_50 = value_50
                value_52 = local_t2p_l32_adacdc6612_45
                value_53 = local_t2p_l33_2273933e52_50
                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
                local_t2p_l34_ff37ecc8ca_54 = value_54
                value_56 = local_t2p_l34_ff37ecc8ca_54
                value_57 = local_t2p_l32_adacdc6612_45
                value_58 = local_t2p_l33_2273933e52_50
                value_59 = local_t2p_l25_e68f9c066f_3
                value_60 = _Cell(value_59)
                value_61 = local_t2p_l26_3953cfda15_4
                value_62 = _Cell(value_61)
                value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l35_b2aa569bbd_63 = value_63
                value_65 = local_t2p_l35_b2aa569bbd_63
                value_66 = local_t2p_l27_bbe1d21ecf_5
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_68 = _Vector([], 0)
                local_t2p_l36_817f2a98e4_68 = _Cell(value_68)
                value_70 = local_t2p_l36_817f2a98e4_68
                value_71 = value_70
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_66, value_67, value_71, "make", True, True)
                value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_65, "value", value_72, True)
                value_74 = local_t2p_l35_b2aa569bbd_63
                value_75 = True
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_74, "writable", value_76, True)
                value_78 = local_t2p_l35_b2aa569bbd_63
                value_79 = True
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_78, "enumerable", value_80, True)
                value_82 = local_t2p_l35_b2aa569bbd_63
                value_83 = True
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
                value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_82, "configurable", value_84, True)
                value_86 = local_t2p_l35_b2aa569bbd_63
                value_87 = value_86
                value_88 = _Cell(value_87)
                value_89 = _Vector([value_60, value_62, value_88], 3)
                local_t2p_l37_91a9f6584d_89 = _Cell(value_89)
                value_91 = local_t2p_l37_91a9f6584d_89
                value_92 = value_91
                value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_92, True)
                value_94 = value_93
            else:
                value_95 = local_t2p_l25_e68f9c066f_3
                local_t2p_l38_1ba6fabe56_95 = value_95
                value_97 = local_t2p_l26_3953cfda15_4
                local_t2p_l39_f5e4bdac94_97 = value_97
                value_99 = local_t2p_l27_bbe1d21ecf_5
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_101 = _Vector([], 0)
                local_t2p_l40_8779ef86a9_101 = _Cell(value_101)
                value_103 = local_t2p_l40_8779ef86a9_101
                value_104 = value_103
                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_99, value_100, value_104, "make", True, True)
                local_t2p_l41_2e65edf862_105 = value_105
                value_107 = local_t2p_l38_1ba6fabe56_95
                value_108 = local_t2p_l39_f5e4bdac94_97
                value_109 = local_t2p_l41_2e65edf862_105
                value_110 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_107, value_108, value_109, True, True)
                value_111 = local_t2p_l41_2e65edf862_105
                value_112 = value_111
                value_113 = value_112
        else:
            pass
        value_114 = local_t2p_l25_e68f9c066f_3
        value_115 = local_t2p_l26_3953cfda15_4
        value_116 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_114, value_115, True)
        return value_116
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_117
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504(state, local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504"
    if not _by_value:
        local_t2p_l530_ba9203539e_0 = local_t2p_l530_ba9203539e_0._value if not local_t2p_l530_ba9203539e_0._state else local_t2p_l530_ba9203539e_0.get()
        local_t2p_l531_fc838e851f_1 = local_t2p_l531_fc838e851f_1._value if not local_t2p_l531_fc838e851f_1._state else local_t2p_l531_fc838e851f_1.get()
        local_t2p_l533_ecda6dd5e5_3 = local_t2p_l533_ecda6dd5e5_3._value if not local_t2p_l533_ecda6dd5e5_3._state else local_t2p_l533_ecda6dd5e5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504, unit_50c551cad8c1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_f as unit_50c551cad8c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504 = True
    try:
        value_5 = local_t2p_l531_fc838e851f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l533_ecda6dd5e5_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l530_ba9203539e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l533_ecda6dd5e5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l533_ecda6dd5e5_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_885c764578(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b11aa3b13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b11aa3b13(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b11aa3b13"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b11aa3b13, unit_3ba0cc875d5f, unit_50c551cad8c1, unit_5f1acd6a945c, unit_6748c8aed5c7, unit_bc90f594ad67, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b11aa3b13:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_f as unit_50c551cad8c1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_7 as unit_bc90f594ad67
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b11aa3b13 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_bc90f594ad67.fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21(state)
            def clone():
                return value_2()
            return _Function(unit_bc90f594ad67.fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21, invoke, clone, state._function_code(unit_bc90f594ad67.fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d(state)
            def clone():
                return value_4()
            return _Function(unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d, invoke, clone, state._function_code(unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_773052a906(state)
            def clone():
                return value_8()
            return _Function(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_773052a906, invoke, clone, state._function_code(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_773052a906), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_bc90f594ad67.fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115(state)
            def clone():
                return value_10()
            return _Function(unit_bc90f594ad67.fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115, invoke, clone, state._function_code(unit_bc90f594ad67.fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2cf207b784 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2cf207b784(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2cf207b784"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cf207b784, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cf207b784:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2cf207b784 = True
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
