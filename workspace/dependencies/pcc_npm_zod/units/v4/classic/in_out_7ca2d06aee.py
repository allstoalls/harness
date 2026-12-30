# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c909509200 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c909509200(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c909509200"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c909509200, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c909509200:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c909509200 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l5_b0cb50bf84_4
        local_t2p_l7_cf2c831fd4_8 = value_8
        value_10 = local_t2p_l7_cf2c831fd4_8
        value_11 = value_10.tag
        value_12 = value_11 == 0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l7_cf2c831fd4_8
            value_15 = value_14.tag
            value_16 = value_15 == 1
            value_13 = value_16
        if value_13:
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_17 = value_18
        else:
            value_19 = local_t2p_l7_cf2c831fd4_8
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "length", True)
            value_17 = value_20
        value_21 = value_17
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        value_23 = not (value_22)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_27 = local_t2p_l4_683efe3e44_3
            return value_27
        else:
            pass
        value_28 = local_t2p_l6_67104717c4_6
        value_29 = local_t2p_l4_683efe3e44_3
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "_zod", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "def", True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_31, True)
        value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_33, "clone", "clone", True)
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = local_t2p_l4_683efe3e44_3
        value_37 = _Cell(value_36)
        value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, "mergeDefs", "mergeDefs", True)
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_41 = local_t2p_l6_67104717c4_6
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = _Cell(value_42)
        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l8_73d7c64049_44 = value_44
        value_46 = local_t2p_l8_73d7c64049_44
        value_47 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_47 = _Cell(value_47)
        value_49 = local_t2p_l9_48b1474cb7_47
        value_50 = local_t2p_l6_67104717c4_6
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "checks", True)
        local_t2p_l10_bfb1783f2d_52 = value_52
        value_54 = local_t2p_l10_bfb1783f2d_52
        value_55 = value_54.tag
        value_56 = value_55 == 0
        value_57 = value_56
        if not value_56:
            value_58 = local_t2p_l10_bfb1783f2d_52
            value_59 = value_58.tag
            value_60 = value_59 == 1
            value_57 = value_60
        if value_57:
            value_62 = _Vector([], 0)
            local_t2p_l11_3de17e38ad_62 = _Cell(value_62)
            value_64 = local_t2p_l11_3de17e38ad_62
            value_65 = value_64
            value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_65, True)
            value_61 = value_66
        else:
            value_67 = local_t2p_l10_bfb1783f2d_52
            value_61 = value_67
        value_68 = value_61
        value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_49, value_68, True)
        value_70 = local_t2p_l9_48b1474cb7_47
        value_71 = local_t2p_l5_b0cb50bf84_4
        value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_70, value_71, True)
        value_73 = local_t2p_l9_48b1474cb7_47
        value_74 = value_73
        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_74, True)
        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "checks", value_75, True)
        value_77 = local_t2p_l8_73d7c64049_44
        value_78 = value_77
        value_79 = _Cell(value_78)
        value_80 = _Vector([value_43, value_79], 2)
        local_t2p_l12_ce5cecb714_80 = _Cell(value_80)
        value_82 = local_t2p_l12_ce5cecb714_80
        value_83 = value_82
        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_83, "mergeDefs", True, True)
        value_85 = _Cell(value_84)
        value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l13_7c5e0b83ce_86 = value_86
        value_88 = local_t2p_l13_7c5e0b83ce_86
        value_89 = True
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, "parent", value_90, True)
        value_92 = local_t2p_l13_7c5e0b83ce_86
        value_93 = value_92
        value_94 = _Cell(value_93)
        value_95 = _Vector([value_37, value_85, value_94], 3)
        local_t2p_l14_1e0578a88a_95 = _Cell(value_95)
        value_97 = local_t2p_l14_1e0578a88a_95
        value_98 = value_97
        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_35, value_98, "clone", True, True)
        return value_99
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_100
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2d48167a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2d48167a7(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2d48167a7"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_3 = local_t2p_l18_8601e4b9fd_3._value if not local_t2p_l18_8601e4b9fd_3._state else local_t2p_l18_8601e4b9fd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2d48167a7, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2d48167a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2d48167a7 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_in_out_js:242", "withChecks", 2.0, "function withChecks(side, checks) {\n    if (!checks?.length)\n        return side;\n    const def = side._zod.def;\n    return clone(side, mergeDefs(def, { checks: [...(def.checks ?? []), ...checks] }), { parent: true });\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l18_8601e4b9fd_3
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "out", True)
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l18_8601e4b9fd_3
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "checks", True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_11, value_14], 2)
        local_t2p_l19_4c1a73dcb3_15 = _Cell(value_15)
        value_17 = local_t2p_l19_4c1a73dcb3_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_18, "withChecks", True, True)
        return value_19
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5d49973c = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c5d49973c(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c5d49973c"
    if not _by_value:
        local_t2p_l23_70c7383ef8_3 = local_t2p_l23_70c7383ef8_3._value if not local_t2p_l23_70c7383ef8_3._state else local_t2p_l23_70c7383ef8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5d49973c, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5d49973c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c5d49973c = True
    try:
        value_5 = local_t2p_l23_70c7383ef8_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "in", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "_zod", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "traits", True)
        local_t2p_l24_80c640f929_8 = value_8
        value_10 = local_t2p_l24_80c640f929_8
        value_11 = "has"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l25_e68f9c066f_13 = value_13
        value_15 = local_t2p_l24_80c640f929_8
        value_16 = local_t2p_l25_e68f9c066f_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l26_3953cfda15_17 = value_17
        value_19 = local_t2p_l26_3953cfda15_17
        value_20 = local_t2p_l24_80c640f929_8
        value_21 = local_t2p_l25_e68f9c066f_13
        value_22 = "$ZodTransform"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l27_bbe1d21ecf_25 = _Cell(value_25)
        value_27 = local_t2p_l27_bbe1d21ecf_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            def value_33():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_33()
                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727), (state, ))
            value_34 = value_33()
            value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_in_out_js:583", "outSide", 1.0, "function outSide(def) {\n    return withChecks(def.out, def.checks);\n}", True, True, value_34, True)
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_37 = local_t2p_l23_70c7383ef8_3
            value_38 = _Cell(value_37)
            value_39 = _Vector([value_38], 1)
            local_t2p_l28_fa5f01525c_39 = _Cell(value_39)
            value_41 = local_t2p_l28_fa5f01525c_39
            value_42 = value_41
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_35, value_36, value_42, "outSide", True, True)
            value_32 = value_43
        else:
            value_44 = local_t2p_l23_70c7383ef8_3
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "in", True)
            value_32 = value_45
        return value_32
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97195d0739 = False
def fn____npm_cache_packages_e149b34141797f1bdf_97195d0739(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97195d0739"
    if not _by_value:
        local_t2p_l32_adacdc6612_3 = local_t2p_l32_adacdc6612_3._value if not local_t2p_l32_adacdc6612_3._state else local_t2p_l32_adacdc6612_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97195d0739, unit_232313f05355, unit_5f1acd6a945c, unit_6611531c404d, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97195d0739:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import visit_8d256cd501 as unit_6611531c404d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97195d0739 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, "visit", "visit", True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l32_adacdc6612_3
        value_9 = _Cell(value_8)
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l33_2273933e52_10 = value_10
        value_12 = local_t2p_l33_2273933e52_10
        def value_13():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_12a575940a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_12a575940a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_12a575940a), (state, ))
        value_14 = value_13()
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "pipe", 1.0, "(s) => inSide(s._zod.def)", False, True, value_14, True)
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "pipe", value_15, True)
        value_17 = local_t2p_l33_2273933e52_10
        def value_18():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_8170023aab(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_18()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8170023aab, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8170023aab), (state, ))
        value_19 = value_18()
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "default", 2.0, "(s, rewritten) => (rewritten ? schemas.optional(s._zod.def.innerType) : s)", False, True, value_19, True)
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "default", value_20, True)
        value_22 = local_t2p_l33_2273933e52_10
        def value_23():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_23()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f), (state, ))
        value_24 = value_23()
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "catch", 2.0, "(s, rewritten) => (rewritten ? s._zod.def.innerType : s)", False, True, value_24, True)
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "catch", value_25, True)
        value_27 = local_t2p_l33_2273933e52_10
        value_28 = value_27
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_9, value_29], 2)
        local_t2p_l34_ff37ecc8ca_30 = _Cell(value_30)
        value_32 = local_t2p_l34_ff37ecc8ca_30
        value_33 = value_32
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_33, "visit", True, True)
        return value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c11f8d0d36 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c11f8d0d36(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c11f8d0d36"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_3 = local_t2p_l38_1ba6fabe56_3._value if not local_t2p_l38_1ba6fabe56_3._state else local_t2p_l38_1ba6fabe56_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c11f8d0d36, unit_232313f05355, unit_5f1acd6a945c, unit_6611531c404d, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c11f8d0d36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import visit_8d256cd501 as unit_6611531c404d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c11f8d0d36 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, "visit", "visit", True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l38_1ba6fabe56_3
        value_9 = _Cell(value_8)
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l39_f5e4bdac94_10 = value_10
        value_12 = local_t2p_l39_f5e4bdac94_10
        def value_13():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b), (state, ))
        value_14 = value_13()
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "pipe", 1.0, "(s) => outSide(s._zod.def)", False, True, value_14, True)
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "pipe", value_15, True)
        value_17 = local_t2p_l39_f5e4bdac94_10
        def value_18():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_18()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17), (state, ))
        value_19 = value_18()
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "prefault", 2.0, "(s, rewritten) => (rewritten ? s._zod.def.innerType : s)", False, True, value_19, True)
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "prefault", value_20, True)
        value_22 = local_t2p_l39_f5e4bdac94_10
        value_23 = value_22
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_9, value_24], 2)
        local_t2p_l40_8779ef86a9_25 = _Cell(value_25)
        value_27 = local_t2p_l40_8779ef86a9_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_28, "visit", True, True)
        return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_3311942be6(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3311942be6"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18, unit_00eb3e0eb282, unit_27fa1200fdb8, unit_6611531c404d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import visit_8d256cd501 as unit_6611531c404d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l41_2e65edf862_7 = _Cell(value_7)
        value_9 = local_t2p_l41_2e65edf862_7
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0506a16bf8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0506a16bf8(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0506a16bf8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0506a16bf8, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0506a16bf8:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0506a16bf8 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "input", value_1, "input_1152", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753(state)
            def clone():
                return value_7()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "output", value_6, "output_1890", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l42_cf6373f4d7_11 = _Cell(value_11)
        value_13 = local_t2p_l42_cf6373f4d7_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6 = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "clone", "../core/util.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "mergeDefs", "../core/util.js", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "visit", "../core/visit.js", value_10, True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_4, value_8, value_12], 3)
        local_t2p_l43_afdf41e8b9_13 = _Cell(value_13)
        value_15 = local_t2p_l43_afdf41e8b9_13
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_863d21ef21 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2, unit_6611531c404d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2:
        from pcc_npm_zod.units.v4.core import visit_8d256cd501 as unit_6611531c404d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a78becb2 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c3fe611738 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c3fe611738(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c3fe611738"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3fe611738, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3fe611738:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c3fe611738 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l47_e24738c294_3 = local_t2p_l47_e24738c294_3._value if not local_t2p_l47_e24738c294_3._state else local_t2p_l47_e24738c294_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9810d53d59 = True
    try:
        value_5 = local_t2p_l45_43479e4ff3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l47_e24738c294_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l44_98e87f3811_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l47_e24738c294_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l47_e24738c294_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_c909509200(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, local_t2p_l51_495981ac44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
        local_t2p_l51_495981ac44_3 = local_t2p_l51_495981ac44_3._value if not local_t2p_l51_495981ac44_3._state else local_t2p_l51_495981ac44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727 = True
    try:
        value_5 = local_t2p_l49_dfa465f779_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l51_495981ac44_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l48_6e13c3f6c3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l51_495981ac44_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_e2d48167a7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d34200119 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d34200119(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d34200119"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l55_88de113ff7_3 = local_t2p_l55_88de113ff7_3._value if not local_t2p_l55_88de113ff7_3._state else local_t2p_l55_88de113ff7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d34200119, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d34200119:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d34200119 = True
    try:
        value_5 = local_t2p_l53_5fc9cb59f5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l55_88de113ff7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l52_4223434bf1_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l55_88de113ff7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_5c5d49973c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2b2cd4c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f2b2cd4c6(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f2b2cd4c6"
    if not _by_value:
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2b2cd4c6, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2b2cd4c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2b2cd4c6 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_4d34200119(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4d34200119, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4d34200119), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_in_out_js:870", "inSide", 1.0, "function inSide(def) {\n    return def.in._zod.traits.has(\"$ZodTransform\") ? outSide(def) : def.in;\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l59_1390630493_3
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "_zod", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "def", True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l60_9f8a8b22eb_13 = _Cell(value_13)
        value_15 = local_t2p_l60_9f8a8b22eb_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_16, "inSide", True, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_12a575940a = False
def fn____npm_cache_packages_e149b34141797f1bdf_12a575940a(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_12a575940a"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
        local_t2p_l64_adcd6ff785_3 = local_t2p_l64_adcd6ff785_3._value if not local_t2p_l64_adcd6ff785_3._state else local_t2p_l64_adcd6ff785_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_12a575940a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_12a575940a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_12a575940a = True
    try:
        value_5 = local_t2p_l64_adcd6ff785_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l61_2f58a2b6a6_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l62_b3013a9588_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l64_adcd6ff785_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_1f2b2cd4c6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f6717cf824 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f6717cf824(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f6717cf824"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_3 = local_t2p_l68_7c1e8a52bd_3._value if not local_t2p_l68_7c1e8a52bd_3._state else local_t2p_l68_7c1e8a52bd_3.get()
        local_t2p_l69_b7c6e616fa_4 = local_t2p_l69_b7c6e616fa_4._value if not local_t2p_l69_b7c6e616fa_4._state else local_t2p_l69_b7c6e616fa_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6717cf824, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6717cf824:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6717cf824 = True
    try:
        value_6 = local_t2p_l69_b7c6e616fa_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
            value_9 = value_9._value if not value_9._state else value_9.get()
            value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9, True)
            local_t2p_l70_df915044d4_10 = value_10
            value_12 = local_t2p_l70_df915044d4_10
            value_13 = "optional"
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
            local_t2p_l71_410ee583b3_15 = value_15
            value_17 = local_t2p_l70_df915044d4_10
            value_18 = local_t2p_l71_410ee583b3_15
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
            local_t2p_l72_8a8b358134_19 = value_19
            value_21 = local_t2p_l72_8a8b358134_19
            value_22 = local_t2p_l70_df915044d4_10
            value_23 = local_t2p_l71_410ee583b3_15
            value_24 = local_t2p_l68_7c1e8a52bd_3
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "_zod", True)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "def", True)
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "innerType", True)
            value_28 = _Cell(value_27)
            value_29 = _Vector([value_28], 1)
            local_t2p_l73_0c46b7f83c_29 = _Cell(value_29)
            value_31 = local_t2p_l73_0c46b7f83c_29
            value_32 = value_31
            value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_32, True)
            value_34 = value_33
            value_8 = value_34
        else:
            value_35 = local_t2p_l68_7c1e8a52bd_3
            value_8 = value_35
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8170023aab = False
def fn____npm_cache_packages_e149b34141797f1bdf_8170023aab(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8170023aab"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
        local_t2p_l77_93acd82ba8_3 = local_t2p_l77_93acd82ba8_3._value if not local_t2p_l77_93acd82ba8_3._state else local_t2p_l77_93acd82ba8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8170023aab, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8170023aab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8170023aab = True
    try:
        value_5 = local_t2p_l77_93acd82ba8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l74_dfd2936577_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l75_8904cfc5f1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l77_93acd82ba8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l77_93acd82ba8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_f6717cf824(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d8acdb8753 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d8acdb8753(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, local_t2p_l82_620cd159b2_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d8acdb8753"
    if not _by_value:
        local_t2p_l81_ac80d6242e_3 = local_t2p_l81_ac80d6242e_3._value if not local_t2p_l81_ac80d6242e_3._state else local_t2p_l81_ac80d6242e_3.get()
        local_t2p_l82_620cd159b2_4 = local_t2p_l82_620cd159b2_4._value if not local_t2p_l82_620cd159b2_4._state else local_t2p_l82_620cd159b2_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8acdb8753, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8acdb8753:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8acdb8753 = True
    try:
        value_6 = local_t2p_l82_620cd159b2_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_9 = local_t2p_l81_ac80d6242e_3
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "_zod", True)
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "def", True)
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "innerType", True)
            value_8 = value_12
        else:
            value_13 = local_t2p_l81_ac80d6242e_3
            value_8 = value_13
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f = False
def fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
        local_t2p_l86_e42fdd540d_3 = local_t2p_l86_e42fdd540d_3._value if not local_t2p_l86_e42fdd540d_3._state else local_t2p_l86_e42fdd540d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7fb8f190f = True
    try:
        value_5 = local_t2p_l86_e42fdd540d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l83_8862fa430a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l84_b80febd6a6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l86_e42fdd540d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l86_e42fdd540d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_d8acdb8753(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5251575af2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5251575af2(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5251575af2"
    if not _by_value:
        local_t2p_l90_7eadb0def4_3 = local_t2p_l90_7eadb0def4_3._value if not local_t2p_l90_7eadb0def4_3._state else local_t2p_l90_7eadb0def4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5251575af2, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5251575af2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5251575af2 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ce8d599727), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_in_out_js:583", "outSide", 1.0, "function outSide(def) {\n    return withChecks(def.out, def.checks);\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l90_7eadb0def4_3
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "_zod", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "def", True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l91_73f9084c56_13 = _Cell(value_13)
        value_15 = local_t2p_l91_73f9084c56_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_16, "outSide", True, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b = False
def fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b(state, local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2, local_t2p_l95_83189293b8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b"
    if not _by_value:
        local_t2p_l92_887e886a3b_0 = local_t2p_l92_887e886a3b_0._value if not local_t2p_l92_887e886a3b_0._state else local_t2p_l92_887e886a3b_0.get()
        local_t2p_l93_bae8f70828_1 = local_t2p_l93_bae8f70828_1._value if not local_t2p_l93_bae8f70828_1._state else local_t2p_l93_bae8f70828_1.get()
        local_t2p_l95_83189293b8_3 = local_t2p_l95_83189293b8_3._value if not local_t2p_l95_83189293b8_3._state else local_t2p_l95_83189293b8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cbb317e27b = True
    try:
        value_5 = local_t2p_l95_83189293b8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l92_887e886a3b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l93_bae8f70828_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l95_83189293b8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_5251575af2(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fbb7b31a5e = False
def fn____npm_cache_packages_e149b34141797f1bdf_fbb7b31a5e(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2, local_t2p_l99_92f082e013_3, local_t2p_l100_b145b592de_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fbb7b31a5e"
    if not _by_value:
        local_t2p_l99_92f082e013_3 = local_t2p_l99_92f082e013_3._value if not local_t2p_l99_92f082e013_3._state else local_t2p_l99_92f082e013_3.get()
        local_t2p_l100_b145b592de_4 = local_t2p_l100_b145b592de_4._value if not local_t2p_l100_b145b592de_4._state else local_t2p_l100_b145b592de_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbb7b31a5e, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbb7b31a5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbb7b31a5e = True
    try:
        value_6 = local_t2p_l100_b145b592de_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_9 = local_t2p_l99_92f082e013_3
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "_zod", True)
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "def", True)
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "innerType", True)
            value_8 = value_12
        else:
            value_13 = local_t2p_l99_92f082e013_3
            value_8 = value_13
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l104_7e36effbcb_3 = local_t2p_l104_7e36effbcb_3._value if not local_t2p_l104_7e36effbcb_3._state else local_t2p_l104_7e36effbcb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ea631fe17 = True
    try:
        value_5 = local_t2p_l104_7e36effbcb_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l101_11840e347f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l102_cfdbf1cea5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l104_7e36effbcb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l104_7e36effbcb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_fbb7b31a5e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e = False
def fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
        local_t2p_l108_d9cd7b3475_3 = local_t2p_l108_d9cd7b3475_3._value if not local_t2p_l108_d9cd7b3475_3._state else local_t2p_l108_d9cd7b3475_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e = True
    try:
        value_5 = local_t2p_l106_ce297db04e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l108_d9cd7b3475_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l105_94afa48e74_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l108_d9cd7b3475_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_97195d0739(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1de445f147(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1de445f147"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc00a2f4e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f05efca34e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_in_out_js:1152", "input", 1.0, "function input(schema) {\n    return visit(schema, {\n        pipe: (s) => inSide(s._zod.def),\n        // A default value belongs to the output side, so a rewritten inner type leaves it stranded. `.default()` widens the declared input type with `undefined`, and `optional` is what carries that across.\n        default: (s, rewritten) => (rewritten ? schemas.optional(s._zod.def.innerType) : s),\n        // A catch value is output-side too, but `.catch()` leaves the declared input type alone, so the inner schema stands on its own.\n        catch: (s, rewritten) => (rewritten ? s._zod.def.innerType : s),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94 = False
def fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
        local_t2p_l112_d2555c70f0_3 = local_t2p_l112_d2555c70f0_3._value if not local_t2p_l112_d2555c70f0_3._state else local_t2p_l112_d2555c70f0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94 = True
    try:
        value_5 = local_t2p_l110_ea352cdc7a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l112_d2555c70f0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l109_9cb708f1bd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l112_d2555c70f0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_c11f8d0d36(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30a8aae753 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_797bc25c94), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_in_out_js:1890", "output", 1.0, "function output(schema) {\n    return visit(schema, {\n        pipe: (s) => outSide(s._zod.def),\n        // A prefault value is fed through the schema, which makes it input-side, so a rewritten inner type leaves it stranded.\n        prefault: (s, rewritten) => (rewritten ? s._zod.def.innerType : s),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_62f9ea571a = False
def fn____npm_cache_packages_e149b34141797f1bdf_62f9ea571a(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_62f9ea571a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_62f9ea571a, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_62f9ea571a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_62f9ea571a = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b782a22d18), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_3311942be6(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3311942be6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3311942be6), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_81bcc91b58
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_479f4809c5), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ef1919dec6), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d49cc9eca = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d49cc9eca(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d49cc9eca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d49cc9eca, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d49cc9eca:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d49cc9eca = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_c99e410ab6(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c99e410ab6"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_62f9ea571a(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
