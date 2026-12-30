# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_018dcc4c17 = False
def fn____npm_cache_packages_e149b34141797f1bdf_018dcc4c17(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, local_t2p_l8_73d7c64049_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_018dcc4c17"
    if not _by_value:
        local_t2p_l8_73d7c64049_3 = local_t2p_l8_73d7c64049_3._value if not local_t2p_l8_73d7c64049_3._state else local_t2p_l8_73d7c64049_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_018dcc4c17, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_018dcc4c17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_018dcc4c17 = True
    try:
        value_5 = local_t2p_l8_73d7c64049_3
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd6a0e47d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0cd6a0e47d(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0cd6a0e47d"
    if not _by_value:
        local_t2p_l197_205f8a75d2_3 = local_t2p_l197_205f8a75d2_3._value if not local_t2p_l197_205f8a75d2_3._state else local_t2p_l197_205f8a75d2_3.get()
        local_t2p_l198_da5bf2b888_4 = local_t2p_l198_da5bf2b888_4._value if not local_t2p_l198_da5bf2b888_4._state else local_t2p_l198_da5bf2b888_4.get()
        local_t2p_l199_7c77063e68_5 = local_t2p_l199_7c77063e68_5._value if not local_t2p_l199_7c77063e68_5._state else local_t2p_l199_7c77063e68_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd6a0e47d, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_a87369164ae0, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd6a0e47d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cd6a0e47d = True
    try:
        value_7 = local_t2p_l197_205f8a75d2_3
        value_8 = local_t2p_l198_da5bf2b888_4
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_7, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            def value_13():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_13()
                return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584), (state, ))
            value_14 = value_13()
            value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:3260", "assignProp", 3.0, "function assignProp(target, prop, value) {\n    Object.defineProperty(target, prop, {\n        value,\n        writable: true,\n        enumerable: true,\n        configurable: true,\n    });\n}", True, True, value_14, True)
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_17 = local_t2p_l197_205f8a75d2_3
            value_18 = _Cell(value_17)
            value_19 = local_t2p_l198_da5bf2b888_4
            value_20 = _Cell(value_19)
            value_21 = local_t2p_l199_7c77063e68_5
            value_22 = _Cell(value_21)
            value_23 = _Vector([value_18, value_20, value_22], 3)
            local_t2p_l200_41909c15b8_23 = _Cell(value_23)
            value_25 = local_t2p_l200_41909c15b8_23
            value_26 = value_25
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_26, "assignProp", True, True)
        else:
            value_28 = local_t2p_l197_205f8a75d2_3
            local_t2p_l201_6cec617665_28 = value_28
            value_30 = local_t2p_l198_da5bf2b888_4
            local_t2p_l202_29620d5fd4_30 = value_30
            value_32 = local_t2p_l199_7c77063e68_5
            local_t2p_l203_4e0e49947a_32 = value_32
            value_34 = local_t2p_l201_6cec617665_28
            value_35 = local_t2p_l202_29620d5fd4_30
            value_36 = local_t2p_l203_4e0e49947a_32
            value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_34, value_35, value_36, True, True)
            value_38 = local_t2p_l203_4e0e49947a_32
            value_39 = value_38
            value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2fb56e507f = False
def fn____npm_cache_packages_e149b34141797f1bdf_2fb56e507f(state, local_t2p_l286_8dc26dbca8_0, local_t2p_l287_01dde00aec_1, local_t2p_l288_8122bdc4d3_2, local_t2p_l289_4cb4af9464_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2fb56e507f"
    if not _by_value:
        local_t2p_l289_4cb4af9464_3 = local_t2p_l289_4cb4af9464_3._value if not local_t2p_l289_4cb4af9464_3._state else local_t2p_l289_4cb4af9464_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fb56e507f, unit_51fda80c043a, unit_62b9d80a1bba, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d0e6c0871e2b, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fb56e507f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fb56e507f = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keys", False, True)
        local_t2p_l290_3751000242_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "promises", False, True)
        local_t2p_l291_5809a249c8_7 = value_7
        value_9 = local_t2p_l290_3751000242_5
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l292_88a9b18506_10 = value_10
        value_12 = local_t2p_l292_88a9b18506_10
        value_13 = "keys"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l293_f687b2b006_15 = value_15
        value_17 = local_t2p_l292_88a9b18506_10
        value_18 = local_t2p_l293_f687b2b006_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l294_45012bf809_19 = value_19
        value_21 = local_t2p_l294_45012bf809_19
        value_22 = local_t2p_l292_88a9b18506_10
        value_23 = local_t2p_l293_f687b2b006_15
        value_24 = local_t2p_l289_4cb4af9464_3
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l295_2000fa4f39_26 = _Cell(value_26)
        value_28 = local_t2p_l295_2000fa4f39_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_29, True)
        value_31 = value_30
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_31, True)
        value_33 = local_t2p_l291_5809a249c8_7
        value_34 = local_t2p_l290_3751000242_5
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        local_t2p_l296_e9b6d1fa5b_35 = value_35
        value_37 = local_t2p_l296_e9b6d1fa5b_35
        value_38 = "map"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l297_2848b409cc_40 = value_40
        value_42 = local_t2p_l296_e9b6d1fa5b_35
        value_43 = local_t2p_l297_2848b409cc_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l298_485020c907_44 = value_44
        value_46 = local_t2p_l298_485020c907_44
        value_47 = local_t2p_l296_e9b6d1fa5b_35
        value_48 = local_t2p_l297_2848b409cc_40
        value_49 = local_t2p_l289_4cb4af9464_3
        value_50 = _Cell(value_49)
        def value_51(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                value_54 = _Cell(value_53)
                return value_51(value_54)
            return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd), (state, capture0,))
        value_55 = value_51(value_50)
        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(key) => promisesObj[key]", False, True, value_55, True)
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l299_75376850f1_58 = _Cell(value_58)
        value_60 = local_t2p_l299_75376850f1_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_61, True)
        value_63 = value_62
        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_63, True)
        value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l300_5837fcac6d_65 = value_65
        value_67 = local_t2p_l300_5837fcac6d_65
        value_68 = "all"
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
        local_t2p_l301_ffbfeb1fe0_70 = value_70
        value_72 = local_t2p_l300_5837fcac6d_65
        value_73 = local_t2p_l301_ffbfeb1fe0_70
        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
        local_t2p_l302_10e8864d93_74 = value_74
        value_76 = local_t2p_l302_10e8864d93_74
        value_77 = local_t2p_l300_5837fcac6d_65
        value_78 = local_t2p_l301_ffbfeb1fe0_70
        value_79 = local_t2p_l291_5809a249c8_7
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_81], 1)
        local_t2p_l303_3e82642130_82 = _Cell(value_82)
        value_84 = local_t2p_l303_3e82642130_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_85, True)
        value_87 = value_86
        local_t2p_l304_f7bf752b09_87 = value_87
        value_89 = local_t2p_l304_f7bf752b09_87
        value_90 = "then"
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
        value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
        local_t2p_l305_b60955803d_92 = value_92
        value_94 = local_t2p_l304_f7bf752b09_87
        value_95 = local_t2p_l305_b60955803d_92
        value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
        local_t2p_l306_e215249c92_96 = value_96
        value_98 = local_t2p_l306_e215249c92_96
        value_99 = local_t2p_l304_f7bf752b09_87
        value_100 = local_t2p_l305_b60955803d_92
        value_101 = local_t2p_l290_3751000242_5
        value_102 = _Cell(value_101)
        def value_103(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_f83796a360(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_104 = capture0._value if not capture0._state else capture0.get()
                value_105 = _Cell(value_104)
                return value_103(value_105)
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_f83796a360, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_f83796a360), (state, capture0,))
        value_106 = value_103(value_102)
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(results) => {\n        const resolvedObj = {};\n        for (let i = 0; i < keys.length; i++) {\n            resolvedObj[keys[i]] = results[i];\n        }\n        return resolvedObj;\n    }", False, True, value_106, True)
        value_108 = _Cell(value_107)
        value_109 = _Vector([value_108], 1)
        local_t2p_l307_165bfd6498_109 = _Cell(value_109)
        value_111 = local_t2p_l307_165bfd6498_109
        value_112 = value_111
        value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_112, True)
        value_114 = value_113
        return value_114
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_115
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b2f2340d6b = False
def fn____npm_cache_packages_e149b34141797f1bdf_b2f2340d6b(state, local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b2f2340d6b"
    if not _by_value:
        local_t2p_l364_986e6144f4_3 = local_t2p_l364_986e6144f4_3._value if not local_t2p_l364_986e6144f4_3._state else local_t2p_l364_986e6144f4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2f2340d6b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2f2340d6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2f2340d6b = True
    try:
        value_5 = local_t2p_l364_986e6144f4_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "object"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l365_dc11485d25_13 = _Cell(value_13)
        while True:
            value_15 = True
            if not value_15:
                break
            try:
                value_16 = local_t2p_l365_dc11485d25_13._value if not local_t2p_l365_dc11485d25_13._state else local_t2p_l365_dc11485d25_13.get()
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
                if value_17:
                    value_18 = local_t2p_l364_986e6144f4_3
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_19, True)
                    value_21 = not (value_20)
                    value_22 = value_21
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                    local_t2p_l365_dc11485d25_13._value = value_23
                    local_t2p_l365_dc11485d25_13._state = 0
                else:
                    raise _Break()
                value_24 = local_t2p_l365_dc11485d25_13._value if not local_t2p_l365_dc11485d25_13._state else local_t2p_l365_dc11485d25_13.get()
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
                if value_25:
                    value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                    local_t2p_l366_a68c10f84e_26 = value_26
                    value_28 = local_t2p_l366_a68c10f84e_26
                    value_29 = "isArray"
                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                    value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
                    local_t2p_l367_14d9630820_31 = value_31
                    value_33 = local_t2p_l366_a68c10f84e_26
                    value_34 = local_t2p_l367_14d9630820_31
                    value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
                    local_t2p_l368_362cc58a57_35 = value_35
                    value_37 = local_t2p_l368_362cc58a57_35
                    value_38 = local_t2p_l366_a68c10f84e_26
                    value_39 = local_t2p_l367_14d9630820_31
                    value_40 = local_t2p_l364_986e6144f4_3
                    value_41 = _Cell(value_40)
                    value_42 = _Vector([value_41], 1)
                    local_t2p_l369_94f30f14f9_42 = _Cell(value_42)
                    value_44 = local_t2p_l369_94f30f14f9_42
                    value_45 = value_44
                    value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_45, True)
                    value_47 = value_46
                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
                    value_49 = not (value_48)
                    value_50 = value_49
                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                    local_t2p_l365_dc11485d25_13._value = value_51
                    local_t2p_l365_dc11485d25_13._state = 0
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
        value_52 = local_t2p_l365_dc11485d25_13._value if not local_t2p_l365_dc11485d25_13._state else local_t2p_l365_dc11485d25_13.get()
        value_53 = value_52
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0746544806 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0746544806(state, local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, local_t2p_l847_6e7a22aa7c_2, local_t2p_l848_a567c30fd7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0746544806"
    if not _by_value:
        local_t2p_l848_a567c30fd7_3 = local_t2p_l848_a567c30fd7_3._value if not local_t2p_l848_a567c30fd7_3._state else local_t2p_l848_a567c30fd7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0746544806, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0746544806:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0746544806 = True
    try:
        value_5 = local_t2p_l848_a567c30fd7_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = "set"
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            return value_12
        else:
            pass
        value_13 = local_t2p_l848_a567c30fd7_3
        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_13, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = "map"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            return value_20
        else:
            pass
        value_21 = local_t2p_l848_a567c30fd7_3
        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "File", True, True)
        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_21, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_27 = "file"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            return value_28
        else:
            pass
        value_29 = "unknown"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dad7dadb88 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dad7dadb88(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dad7dadb88"
    if not _by_value:
        local_t2p_l1240_56958605a0_3 = local_t2p_l1240_56958605a0_3._value if not local_t2p_l1240_56958605a0_3._state else local_t2p_l1240_56958605a0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dad7dadb88, unit_73e301235121, unit_a3f5c78ce292, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dad7dadb88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dad7dadb88 = True
    try:
        value_5 = local_t2p_l1240_56958605a0_3
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_5, True)
        local_t2p_l1241_07ee27cf61_6 = value_6
        local_t2p_l1242_d079ed5c2a_7 = _Cell(None, False)
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l1241_07ee27cf61_6
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_11, 0.0, True)
                local_t2p_l1242_d079ed5c2a_7._value = value_12
                local_t2p_l1242_d079ed5c2a_7._state = 0
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1243_5b54c06045_12 = _Cell(value_10.value)
                    value_14 = None
                    try:
                        try:
                            def value_16():
                                nonlocal local_t2p_l1240_56958605a0_3
                                value_17 = None
                                try:
                                    try:
                                        value_19 = local_t2p_l1241_07ee27cf61_6
                                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_19, True)
                                    except _Thrown as value_18:
                                        if value_18.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1244_e0127f2446_20 = _Cell(value_18.value)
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
                                local_t2p_l1245_da2743213b_21 = _Cell(value_15.value)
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
                    value_23 = local_t2p_l1243_5b54c06045_12._value if not local_t2p_l1243_5b54c06045_12._state else local_t2p_l1243_5b54c06045_12.get()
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
        value_24 = local_t2p_l1242_d079ed5c2a_7._value if not local_t2p_l1242_d079ed5c2a_7._state else local_t2p_l1242_d079ed5c2a_7.get()
        value_25 = value_24
        local_t2p_l1246_5287da8115_25 = value_25
        local_t2p_l1247_0bd84eebd7_26 = _Cell(None, False)
        value_28 = None
        try:
            try:
                value_30 = local_t2p_l1241_07ee27cf61_6
                value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_30, 1.0, True)
                local_t2p_l1247_0bd84eebd7_26._value = value_31
                local_t2p_l1247_0bd84eebd7_26._state = 0
            except _Thrown as value_29:
                if value_29.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1248_b638bb0326_31 = _Cell(value_29.value)
                    value_33 = None
                    try:
                        try:
                            def value_35():
                                nonlocal local_t2p_l1240_56958605a0_3
                                value_36 = None
                                try:
                                    try:
                                        value_38 = local_t2p_l1241_07ee27cf61_6
                                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_38, True)
                                    except _Thrown as value_37:
                                        if value_37.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1249_20ebb28f4c_39 = _Cell(value_37.value)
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
                                local_t2p_l1250_b33f2a40c3_40 = _Cell(value_34.value)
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
                    value_42 = local_t2p_l1248_b638bb0326_31._value if not local_t2p_l1248_b638bb0326_31._state else local_t2p_l1248_b638bb0326_31.get()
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
        value_43 = local_t2p_l1247_0bd84eebd7_26._value if not local_t2p_l1247_0bd84eebd7_26._state else local_t2p_l1247_0bd84eebd7_26.get()
        value_44 = value_43
        local_t2p_l1251_5e5d7c8318_44 = value_44
        value_46 = local_t2p_l1241_07ee27cf61_6
        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_46, 2.0, True)
        value_48 = local_t2p_l1251_5e5d7c8318_44
        raise _Return(value_48)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3a5e6fbf59 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3a5e6fbf59(state, local_t2p_l1504_5bcf5dec1c_0, local_t2p_l1505_d5ef840ef8_1, local_t2p_l1506_64be332e84_2, local_t2p_l1507_9728d5a870_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3a5e6fbf59"
    if not _by_value:
        local_t2p_l1504_5bcf5dec1c_0 = local_t2p_l1504_5bcf5dec1c_0._value if not local_t2p_l1504_5bcf5dec1c_0._state else local_t2p_l1504_5bcf5dec1c_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a5e6fbf59, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a5e6fbf59:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a5e6fbf59 = True
    try:
        value_5 = local_t2p_l1504_5bcf5dec1c_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "error", True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3c10b837 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa3c10b837(state, local_t2p_l1620_77574b5ffb_0, local_t2p_l1621_5eca5aa561_1, local_t2p_l1622_fa4d1e5576_2, local_t2p_l1623_8aa01d5e3c_3, local_t2p_l1624_6b6b94acf3_4, local_t2p_l1625_475a7b3033_5, local_t2p_l1626_4b7331ba58_6, local_t2p_l1627_840b758a66_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa3c10b837"
    if not _by_value:
        local_t2p_l1620_77574b5ffb_0 = local_t2p_l1620_77574b5ffb_0._value if not local_t2p_l1620_77574b5ffb_0._state else local_t2p_l1620_77574b5ffb_0.get()
        local_t2p_l1621_5eca5aa561_1 = local_t2p_l1621_5eca5aa561_1._value if not local_t2p_l1621_5eca5aa561_1._state else local_t2p_l1621_5eca5aa561_1.get()
        local_t2p_l1627_840b758a66_7 = local_t2p_l1627_840b758a66_7._value if not local_t2p_l1627_840b758a66_7._state else local_t2p_l1627_840b758a66_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3c10b837, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3c10b837:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3c10b837 = True
    try:
        value_9 = local_t2p_l1621_5eca5aa561_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        local_t2p_l1628_92e2eb1007_10 = value_10
        value_12 = local_t2p_l1628_92e2eb1007_10
        value_13 = value_12.tag
        value_14 = value_13 == 0
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l1628_92e2eb1007_10
            value_17 = value_16.tag
            value_18 = value_17 == 1
            value_15 = value_18
        if value_15:
            value_20 = local_t2p_l1620_77574b5ffb_0
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = _Vector([], 0)
            local_t2p_l1629_225115dc4e_22 = _Cell(value_22)
            value_24 = local_t2p_l1629_225115dc4e_22
            value_25 = value_24
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_25, "getter", True, True)
            local_t2p_l1630_53c0918757_26 = value_26
            value_28 = local_t2p_l1621_5eca5aa561_1
            value_29 = local_t2p_l1630_53c0918757_26
            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_28, value_29, True)
            value_31 = local_t2p_l1630_53c0918757_26
            value_32 = value_31
            value_33 = value_32
            value_19 = value_33
        else:
            value_34 = local_t2p_l1628_92e2eb1007_10
            value_19 = value_34
        value_35 = value_19
        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1631_2c12d76c13_36 = value_36
        value_38 = local_t2p_l1631_2c12d76c13_36
        value_39 = "getOwnPropertyDescriptor"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l1632_02766829db_41 = value_41
        value_43 = local_t2p_l1631_2c12d76c13_36
        value_44 = local_t2p_l1632_02766829db_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l1633_6d1d37446e_45 = value_45
        value_47 = local_t2p_l1633_6d1d37446e_45
        value_48 = local_t2p_l1631_2c12d76c13_36
        value_49 = local_t2p_l1632_02766829db_41
        value_50 = local_t2p_l1621_5eca5aa561_1
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l1627_840b758a66_7
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_52, value_54], 2)
        local_t2p_l1634_7cf79ce4ca_55 = _Cell(value_55)
        value_57 = local_t2p_l1634_7cf79ce4ca_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_58, True)
        value_60 = value_59
        return value_60
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65c7852222 = False
def fn____npm_cache_packages_e149b34141797f1bdf_65c7852222(state, local_t2p_l1657_176301b59b_0, local_t2p_l1658_8720df9d88_1, local_t2p_l1659_bbf23fe095_2, local_t2p_l1660_fd26f1426b_3, local_t2p_l1661_52dbb4c987_4, local_t2p_l1662_2eeae88397_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65c7852222"
    if not _by_value:
        local_t2p_l1657_176301b59b_0 = local_t2p_l1657_176301b59b_0._value if not local_t2p_l1657_176301b59b_0._state else local_t2p_l1657_176301b59b_0.get()
        local_t2p_l1658_8720df9d88_1 = local_t2p_l1658_8720df9d88_1._value if not local_t2p_l1658_8720df9d88_1._state else local_t2p_l1658_8720df9d88_1.get()
        local_t2p_l1659_bbf23fe095_2 = local_t2p_l1659_bbf23fe095_2._value if not local_t2p_l1659_bbf23fe095_2._state else local_t2p_l1659_bbf23fe095_2.get()
        local_t2p_l1660_fd26f1426b_3 = local_t2p_l1660_fd26f1426b_3._value if not local_t2p_l1660_fd26f1426b_3._state else local_t2p_l1660_fd26f1426b_3.get()
        local_t2p_l1661_52dbb4c987_4 = local_t2p_l1661_52dbb4c987_4._value if not local_t2p_l1661_52dbb4c987_4._state else local_t2p_l1661_52dbb4c987_4.get()
        local_t2p_l1662_2eeae88397_5 = local_t2p_l1662_2eeae88397_5._value if not local_t2p_l1662_2eeae88397_5._state else local_t2p_l1662_2eeae88397_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65c7852222, unit_51fda80c043a, unit_62b9d80a1bba
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65c7852222:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65c7852222 = True
    try:
        value_7 = local_t2p_l1657_176301b59b_0
        value_8 = local_t2p_l1658_8720df9d88_1
        value_9 = local_t2p_l1662_2eeae88397_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1659_bbf23fe095_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1660_fd26f1426b_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1661_52dbb4c987_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1662_2eeae88397_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1662_2eeae88397_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = local_t2p_l1662_2eeae88397_5
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 2.0, True)
        value_24 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_d6a1193043(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d8e0385aab = False
def fn____npm_cache_packages_e149b34141797f1bdf_d8e0385aab(state, local_t2p_l1721_2091e83c55_0, local_t2p_l1722_6f7e1af8a8_1, local_t2p_l1723_8c3b309948_2, local_t2p_l1724_6f8d172757_3, local_t2p_l1725_8f6917fb6b_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d8e0385aab"
    if not _by_value:
        local_t2p_l1721_2091e83c55_0 = local_t2p_l1721_2091e83c55_0._value if not local_t2p_l1721_2091e83c55_0._state else local_t2p_l1721_2091e83c55_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8e0385aab, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8e0385aab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8e0385aab = True
    try:
        value_6 = local_t2p_l1721_2091e83c55_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "_zod", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "def", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "catchall", True)
        return value_9
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55b6c05d09 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55b6c05d09(state, local_t2p_l1839_d5e07013e0_0, local_t2p_l1840_519ddbc968_1, local_t2p_l1841_37671b7c6f_2, local_t2p_l1842_ea6b8f385e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55b6c05d09"
    if not _by_value:
        local_t2p_l1842_ea6b8f385e_3 = local_t2p_l1842_ea6b8f385e_3._value if not local_t2p_l1842_ea6b8f385e_3._state else local_t2p_l1842_ea6b8f385e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55b6c05d09, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55b6c05d09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55b6c05d09 = True
    try:
        value_5 = local_t2p_l1842_ea6b8f385e_3
        local_t2p_l1843_a2928fea3d_5 = value_5
        value_7 = local_t2p_l1843_a2928fea3d_5
        value_8 = "toString"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l1844_94b0f3c920_10 = value_10
        value_12 = local_t2p_l1843_a2928fea3d_5
        value_13 = local_t2p_l1844_94b0f3c920_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l1845_fb27d92f6e_14 = value_14
        value_16 = local_t2p_l1845_fb27d92f6e_14
        value_17 = local_t2p_l1843_a2928fea3d_5
        value_18 = local_t2p_l1844_94b0f3c920_10
        value_19 = 16.0
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l1846_c34a4e86d0_22 = _Cell(value_22)
        value_24 = local_t2p_l1846_c34a4e86d0_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        local_t2p_l1847_695a0eb042_27 = value_27
        value_29 = local_t2p_l1847_695a0eb042_27
        value_30 = "padStart"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l1848_9e43fe2c72_32 = value_32
        value_34 = local_t2p_l1847_695a0eb042_27
        value_35 = local_t2p_l1848_9e43fe2c72_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l1849_0bfb7e6490_36 = value_36
        value_38 = local_t2p_l1849_0bfb7e6490_36
        value_39 = local_t2p_l1847_695a0eb042_27
        value_40 = local_t2p_l1848_9e43fe2c72_32
        value_41 = 2.0
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
        value_43 = _Cell(value_42)
        value_44 = "0"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_43, value_46], 2)
        local_t2p_l1850_2aec6ece6e_47 = _Cell(value_47)
        value_49 = local_t2p_l1850_2aec6ece6e_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_50, True)
        value_52 = value_51
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368(state, local_t2p_l1851_a3abf82a2e_0, local_t2p_l1852_16a853ecf2_1, local_t2p_l1853_8f5ffdd6e7_2, local_t2p_l1854_9627dafb4c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368"
    if not _by_value:
        local_t2p_l1851_a3abf82a2e_0 = local_t2p_l1851_a3abf82a2e_0._value if not local_t2p_l1851_a3abf82a2e_0._state else local_t2p_l1851_a3abf82a2e_0.get()
        local_t2p_l1852_16a853ecf2_1 = local_t2p_l1852_16a853ecf2_1._value if not local_t2p_l1852_16a853ecf2_1._state else local_t2p_l1852_16a853ecf2_1.get()
        local_t2p_l1854_9627dafb4c_3 = local_t2p_l1854_9627dafb4c_3._value if not local_t2p_l1854_9627dafb4c_3._state else local_t2p_l1854_9627dafb4c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5db49f8368 = True
    try:
        value_5 = local_t2p_l1854_9627dafb4c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1851_a3abf82a2e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1852_16a853ecf2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1854_9627dafb4c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_55b6c05d09(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67fd254177 = False
def fn____npm_cache_packages_e149b34141797f1bdf_67fd254177(state, local_t2p_l1914_35bf4bfbae_0, local_t2p_l1915_3f4f0d543f_1, local_t2p_l1916_6e9684e532_2, local_t2p_l1917_77e9bf6a1a_3, local_t2p_l1918_cd59199580_4, local_t2p_l1919_245eb2d1b6_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67fd254177"
    if not _by_value:
        local_t2p_l1914_35bf4bfbae_0 = local_t2p_l1914_35bf4bfbae_0._value if not local_t2p_l1914_35bf4bfbae_0._state else local_t2p_l1914_35bf4bfbae_0.get()
        local_t2p_l1918_cd59199580_4 = local_t2p_l1918_cd59199580_4._value if not local_t2p_l1918_cd59199580_4._state else local_t2p_l1918_cd59199580_4.get()
        local_t2p_l1919_245eb2d1b6_5 = local_t2p_l1919_245eb2d1b6_5._value if not local_t2p_l1919_245eb2d1b6_5._state else local_t2p_l1919_245eb2d1b6_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67fd254177, unit_72f18560c671, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67fd254177:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67fd254177 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28206", "own", 3.0, "function own(inst, key, value, enumerable = true) {\n    Object.defineProperty(inst, key, { configurable: true, writable: true, enumerable, value });\n    return value;\n}", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1918_cd59199580_4
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1914_35bf4bfbae_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1919_245eb2d1b6_5
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_12, value_14, value_16], 3)
        local_t2p_l1920_54b69cf605_17 = _Cell(value_17)
        value_19 = local_t2p_l1920_54b69cf605_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_20, "own", True, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577(state, local_t2p_l1921_250bb7ad7b_0, local_t2p_l1922_623a4edd21_1, local_t2p_l1923_213ce400fc_2, local_t2p_l1924_9bae484bcf_3, local_t2p_l1925_6dd74d721f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577"
    if not _by_value:
        local_t2p_l1921_250bb7ad7b_0 = local_t2p_l1921_250bb7ad7b_0._value if not local_t2p_l1921_250bb7ad7b_0._state else local_t2p_l1921_250bb7ad7b_0.get()
        local_t2p_l1922_623a4edd21_1 = local_t2p_l1922_623a4edd21_1._value if not local_t2p_l1922_623a4edd21_1._state else local_t2p_l1922_623a4edd21_1.get()
        local_t2p_l1923_213ce400fc_2 = local_t2p_l1923_213ce400fc_2._value if not local_t2p_l1923_213ce400fc_2._state else local_t2p_l1923_213ce400fc_2.get()
        local_t2p_l1924_9bae484bcf_3 = local_t2p_l1924_9bae484bcf_3._value if not local_t2p_l1924_9bae484bcf_3._state else local_t2p_l1924_9bae484bcf_3.get()
        local_t2p_l1925_6dd74d721f_4 = local_t2p_l1925_6dd74d721f_4._value if not local_t2p_l1925_6dd74d721f_4._state else local_t2p_l1925_6dd74d721f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef2d4f0577 = True
    try:
        value_6 = local_t2p_l1921_250bb7ad7b_0
        value_7 = local_t2p_l1925_6dd74d721f_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1922_623a4edd21_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1923_213ce400fc_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1924_9bae484bcf_3
        value_14 = local_t2p_l1925_6dd74d721f_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = fn____npm_cache_packages_e149b34141797f1bdf_67fd254177(state, value_6, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59 = False
def fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59(state, local_t2p_l2006_4eeafad773_0, local_t2p_l2007_8fcd3faea7_1, local_t2p_l2008_5f870fe065_2, local_t2p_l2009_f670b30780_3, local_t2p_l2010_212b194a15_4, local_t2p_l2011_a12269e2a2_5, local_t2p_l2012_bae27620fb_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59"
    if not _by_value:
        local_t2p_l2006_4eeafad773_0 = local_t2p_l2006_4eeafad773_0._value if not local_t2p_l2006_4eeafad773_0._state else local_t2p_l2006_4eeafad773_0.get()
        local_t2p_l2007_8fcd3faea7_1 = local_t2p_l2007_8fcd3faea7_1._value if not local_t2p_l2007_8fcd3faea7_1._state else local_t2p_l2007_8fcd3faea7_1.get()
        local_t2p_l2008_5f870fe065_2 = local_t2p_l2008_5f870fe065_2._value if not local_t2p_l2008_5f870fe065_2._state else local_t2p_l2008_5f870fe065_2.get()
        local_t2p_l2009_f670b30780_3 = local_t2p_l2009_f670b30780_3._value if not local_t2p_l2009_f670b30780_3._state else local_t2p_l2009_f670b30780_3.get()
        local_t2p_l2010_212b194a15_4 = local_t2p_l2010_212b194a15_4._value if not local_t2p_l2010_212b194a15_4._state else local_t2p_l2010_212b194a15_4.get()
        local_t2p_l2011_a12269e2a2_5 = local_t2p_l2011_a12269e2a2_5._value if not local_t2p_l2011_a12269e2a2_5._state else local_t2p_l2011_a12269e2a2_5.get()
        local_t2p_l2012_bae27620fb_6 = local_t2p_l2012_bae27620fb_6._value if not local_t2p_l2012_bae27620fb_6._state else local_t2p_l2012_bae27620fb_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59, unit_62b9d80a1bba
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59 = True
    try:
        value_8 = local_t2p_l2006_4eeafad773_0
        value_9 = local_t2p_l2007_8fcd3faea7_1
        value_10 = local_t2p_l2008_5f870fe065_2
        value_11 = local_t2p_l2012_bae27620fb_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2009_f670b30780_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2010_212b194a15_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l2011_a12269e2a2_5
        value_18 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_0baa2c0f3b(state, value_8, value_9, value_10, value_12, value_14, value_16, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2(state, local_t2p_l2076_9111a9729a_0, local_t2p_l2077_098d73c45b_1, local_t2p_l2078_8b5896a18e_2, local_t2p_l2079_8512047026_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2"
    if not _by_value:
        local_t2p_l2076_9111a9729a_0 = local_t2p_l2076_9111a9729a_0._value if not local_t2p_l2076_9111a9729a_0._state else local_t2p_l2076_9111a9729a_0.get()
        local_t2p_l2077_098d73c45b_1 = local_t2p_l2077_098d73c45b_1._value if not local_t2p_l2077_098d73c45b_1._state else local_t2p_l2077_098d73c45b_1.get()
        local_t2p_l2079_8512047026_3 = local_t2p_l2079_8512047026_3._value if not local_t2p_l2079_8512047026_3._state else local_t2p_l2079_8512047026_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db5efc38f2 = True
    try:
        value_5 = local_t2p_l2077_098d73c45b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2079_8512047026_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2076_9111a9729a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2079_8512047026_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_80b56cf969(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13, unit_73e301235121, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f16c805d13 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:1800", "floatSafeRemainder", 2.0, "function floatSafeRemainder(val, step) {\n    const ratio = val / step;\n    const roundedRatio = Math.round(ratio);\n    // `val` and `step` each round to a double before the division rounds again, so a true decimal multiple's quotient can sit up to 1.5 of these scaled epsilons from the integer. A 1x tolerance therefore rejected 2.03 as a multiple of 0.07; 4x covers the worst case with margin.\n    const tolerance = 4 * Number.EPSILON * Math.max(Math.abs(ratio), 1);\n    if (Math.abs(ratio - roundedRatio) < tolerance)\n        return 0;\n    return ratio - roundedRatio;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5, unit_71a4a3d5067f, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb557c13f5 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:8658", "isPlainObject", 1.0, "function isPlainObject(o) {\n    if (isObject(o) === false)\n        return false;\n    // modified constructor\n    const ctor = o.constructor;\n    if (ctor === undefined)\n        return true;\n    if (typeof ctor !== \"function\")\n        return true;\n    // modified prototype\n    const prot = ctor.prototype;\n    if (isObject(prot) === false)\n        return false;\n    // ctor doesn't have static `isPrototypeOf`\n    if (Object.prototype.hasOwnProperty.call(prot, \"isPrototypeOf\") === false) {\n        return false;\n    }\n    return true;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91, unit_73e301235121, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa4b3ef91 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_e324494b88(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_e324494b88, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_e324494b88), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:14413", "pick", 2.0, "function pick(schema, mask) {\n    const currDef = schema._zod.def;\n    const checks = currDef.checks;\n    const hasChecks = checks && checks.length > 0;\n    if (hasChecks) {\n        throw new Error(\".pick() cannot be used on object schemas containing refinements\");\n    }\n    const newShape = {};\n    mirrorShape(newShape, schema, maskedKeys(schema, mask));\n    return clone(schema, mergeDefs(currDef, { shape: newShape, checks: [] }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_50fe798147 = False
def fn____npm_cache_packages_e149b34141797f1bdf_50fe798147(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_50fe798147"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_50fe798147, unit_73e301235121, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_50fe798147:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_50fe798147 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:18013", "partial", 3.0, "function partial(Class, schema, mask, name = \"partial\") {\n    const currDef = schema._zod.def;\n    const checks = currDef.checks;\n    const hasChecks = checks && checks.length > 0;\n    if (hasChecks) {\n        throw new Error(`.${name}() cannot be used on object schemas containing refinements`);\n    }\n    const selected = mask ? new Set(maskedKeys(schema, mask)) : undefined;\n    const newShape = {};\n    mirrorShape(newShape, schema, Reflect.ownKeys(sourceShape(schema)), Class &&\n        ((value, key) => (selected && !selected.has(key) ? value : new Class({ type: \"optional\", innerType: value }))));\n    return clone(schema, mergeDefs(schema._zod.def, { shape: newShape, checks: [] }));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1, unit_73e301235121, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1aa9227eb1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_10abad603a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_10abad603a, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_10abad603a), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20249", "unwrapMessage", 1.0, "function unwrapMessage(message) {\n    return typeof message === \"string\" ? message : message?.message;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2(state, local_t2p_l2248_74cce6a289_0, local_t2p_l2249_a7ee77522f_1, local_t2p_l2250_bc78649bad_2, local_t2p_l2251_949fac3eb5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2"
    if not _by_value:
        local_t2p_l2248_74cce6a289_0 = local_t2p_l2248_74cce6a289_0._value if not local_t2p_l2248_74cce6a289_0._state else local_t2p_l2248_74cce6a289_0.get()
        local_t2p_l2249_a7ee77522f_1 = local_t2p_l2249_a7ee77522f_1._value if not local_t2p_l2249_a7ee77522f_1._state else local_t2p_l2249_a7ee77522f_1.get()
        local_t2p_l2251_949fac3eb5_3 = local_t2p_l2251_949fac3eb5_3._value if not local_t2p_l2251_949fac3eb5_3._state else local_t2p_l2251_949fac3eb5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2, unit_51fda80c043a, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_519cff0aa2 = True
    try:
        value_5 = local_t2p_l2249_a7ee77522f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2251_949fac3eb5_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2248_74cce6a289_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2251_949fac3eb5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2251_949fac3eb5_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2251_949fac3eb5_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_e876cc21e2(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a37b161c3 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_def400f395
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108 = False
def fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108, unit_46f88973b4bb, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_68eecfc108 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e, invoke, clone, state._function_code(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:34741", "constantCatch", 1.0, "function constantCatch(value) {\n    const fn = () => value;\n    fn[CONSTANT_CATCH] = true;\n    return fn;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e9a32b9878 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e9a32b9878(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e9a32b9878"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9a32b9878, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9a32b9878:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9a32b9878 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Class", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
